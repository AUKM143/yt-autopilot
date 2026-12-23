"""One topic in, one finished upload-ready folder out."""
import datetime
import json
import re
import shutil
from pathlib import Path

from . import footage, render, scriptgen, tts
from .config import S, dims

def _credit_line():
    sources = []
    if S.PEXELS_API_KEY:
        sources.append("Pexels")
    if S.PIXABAY_API_KEY:
        sources.append("Pixabay")
    stock = f" Stock footage from {' and '.join(sources)} (free commercial use)." if sources else ""
    return f"\n\nCredits: narration is AI-generated.{stock}"


def _slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:50] or "video"


def make_video(topic, angle="", fmt="long"):
    W, H = dims(fmt)
    out = S.OUT_DIR / f"{datetime.date.today():%Y-%m-%d}_{_slug(topic)}_{fmt}"
    work = out / "work"
    work.mkdir(parents=True, exist_ok=True)
    print(f"\n=== {fmt.upper()}: {topic}")

    print("1/5 script")
    script = scriptgen.generate_script(topic, angle, fmt)
    (out / "script.json").write_text(json.dumps(script, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {script['title']}\n"] + [f"**{i + 1}. [{s['type']}]** {s['narration']}\n"
                                      for i, s in enumerate(script["scenes"])]
    (out / "script.md").write_text("\n".join(md), encoding="utf-8")

    print("2/5 voice")
    timeline, clips, used, warnings = [], [], set(), []
    t0 = 0.0
    voices = []
    for i, sc in enumerate(script["scenes"]):
        wav = tts.synth(sc["narration"], work / f"voice_{i:02d}.wav")
        voices.append((wav, tts.duration(wav) + S.PAD))

    print("3/5 visuals")
    for i, (sc, (wav, dur)) in enumerate(zip(script["scenes"], voices)):
        source = None
        if sc["type"] == "broll":
            clip = footage.get_clip(sc["visual_query"], fmt, dur, used)
            if clip:
                source = ("video", clip)
        if source is None:  # card scenes, or no footage found: render a text card
            c = sc.get("card") or {"heading": sc.get("on_screen_text") or " ".join(sc["narration"].split()[:6]),
                                   "lines": []}
            source = ("image", render.card_png(c["heading"], c["lines"], W, H, work / f"card_{i:02d}.png", i))
        clips.append(render.scene_clip(i, source, dur, wav, W, H, work))
        timeline.append({"start": t0, "dur": dur, "narration": sc["narration"],
                         "on_screen_text": sc.get("on_screen_text", "")})
        t0 += dur
    total = t0
    lo_d, hi_d = S.LONG_DURATION_RANGE
    if fmt == "long" and not (lo_d <= total <= hi_d):
        warnings.append(f"Length is {total:.0f}s; target is {lo_d}-{hi_d}s for {S.CHANNEL_NAME} long videos.")
    if fmt == "short" and total > 58:
        warnings.append(f"Length is {total:.0f}s; Shorts should stay under 60s.")

    print("4/5 captions + final render")
    render.write_ass(timeline, work / "cap.ass", W, H, fmt)
    video = out / "video.mp4"
    music = render.assemble(clips, "cap.ass", video, work)

    print("5/5 thumbnail + metadata")
    if fmt == "long":
        render.thumbnail(clips[0], script["thumbnail_text"] or script["title"], out / "thumbnail.jpg", work)
    desc = script["description"] + _credit_line()
    if music:
        desc += f"\nMusic: {music.stem} (check this track's license/credit requirement and edit this line)."
    tags = " ".join("#" + re.sub(r"\W+", "", t) for t in script["tags"][:3])
    meta = {
        "channel": S.CHANNEL,
        "channel_name": S.CHANNEL_NAME,
        "channel_handle": S.CHANNEL_HANDLE,
        "title": script["title"],
        "description": desc + ("\n\n" + tags if tags else ""),
        "tags": script["tags"],
        "duration_seconds": round(total, 1),
        "format": fmt,
        "warnings": warnings,
    }
    (out / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    handle = f" ({S.CHANNEL_HANDLE})" if S.CHANNEL_HANDLE else ""
    checklist = (f"CHANNEL: {S.CHANNEL_NAME}{handle}\n"
                 f"UPLOAD CHECKLIST ({fmt})\n\nTitle:\n{meta['title']}\n\nDescription:\n{meta['description']}\n\n"
                 f"Tags: {', '.join(script['tags'])}\n\nFiles: video.mp4"
                 f"{', thumbnail.jpg' if fmt == 'long' else ''}\n\n"
                 "Before publishing:\n"
                 "- Skim script.md (30 seconds). Delete or re-run the video if anything is factually wrong.\n"
                 "- In YouTube Studio, answer the 'altered or synthetic content' question honestly.\n"
                 "- Check the music credit line if background music was used.\n"
                 + ("".join(f"- WARNING: {w}\n" for w in warnings)))
    (out / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(work, ignore_errors=True) if not S.MOCK else None
    print(f"done -> {out}  ({total:.0f}s)")
    return out
