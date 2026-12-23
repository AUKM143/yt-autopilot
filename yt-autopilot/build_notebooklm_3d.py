"""Build CINEMATIC 3D Video #5: 'Build a FREE Second Brain in NotebookLM (10 Min)'

Uses all 7 custom 16:9 3D glassmorphic renders with:
- Smooth Ken Burns slow zoom/pan camera motion on every shot (1920x1080, 30 fps)
- Silky 0.7s xfade cross-dissolve transitions between every scene
- Minimal translucent dark-glass badge & lower-third typography (artwork shines full-screen!)
- Andrew's warm creator voice (en-US-AndrewMultilingualNeural, +4%, -17 LUFS)
- Saves as NEW video_3d.mp4 alongside the existing version
"""
import asyncio
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

WINGET_FFMPEG_BIN = Path(
    r"C:\Users\UshaKiranAlluri\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
)
if WINGET_FFMPEG_BIN.exists() and str(WINGET_FFMPEG_BIN) not in os.environ.get("PATH", ""):
    os.environ["PATH"] = str(WINGET_FFMPEG_BIN) + os.pathsep + os.environ.get("PATH", "")

from autopilot import tts
from autopilot.config import S

W, H = 1920, 1080
FPS = 30
XFADE = 0.70

ART = Path(r"C:\Users\UshaKiranAlluri\.gemini\antigravity\brain\7f43dfc9-0501-40c2-8b55-caaa381616bb")
OUT = S.OUT_DIR / "2026-12-23_notebooklm-second-brain_long"
WORK = OUT / "work_3d"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+4%"
PAD = 0.30

WHITE = (255, 255, 255)
SLATE = (210, 222, 240)
CYAN = (34, 211, 238)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
VIOLET = (167, 139, 250)
RED = (248, 113, 113)
DARK = (10, 14, 26)


def fnt(size, bold=True):
    paths = (
        ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf", "DejaVuSans-Bold.ttf"]
        if bold
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf", "DejaVuSans.ttf"]
    )
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def fmt_ts(secs):
    s = max(0, int(secs))
    return f"{s // 60:02d}:{s % 60:02d}"


def make_overlay_png(path, badge, title, subtitle, accent=CYAN, align="bottom_left"):
    """Transparent RGBA glass lower-third / top-left overlay so 3D art shines full-screen."""
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)

    # Subtle bottom gradient vignette so text is effortlessly readable
    for i in range(280):
        alpha = int(175 * (i / 280.0) ** 1.6)
        d.line([(0, H - 280 + i), (W, H - 280 + i)], fill=(6, 9, 20, alpha))

    # Top-left tiny AutoFlow AI watermark badge
    d.rounded_rectangle([54, 40, 264, 82], radius=21, fill=(10, 16, 32, 185), outline=(*CYAN, 170), width=2)
    d.text((78, 46), "AUTOFLOW ", font=fnt(21), fill=(*WHITE, 255))
    waf = d.textlength("AUTOFLOW ", font=fnt(21))
    d.text((78 + waf, 46), "AI", font=fnt(21), fill=(*GOLD, 255))

    # Lower-third glass card
    if align == "center_bottom":
        cw, ch = 1120, 152
        bx, by = (W - cw) // 2, H - 210
    else:
        cw, ch = 1040, 168
        bx, by = 64, H - 232

    d.rounded_rectangle([bx, by, bx + cw, by + ch], radius=24, fill=(8, 12, 26, 198), outline=(*accent, 210), width=3)
    # Accent bar on left edge
    d.rounded_rectangle([bx + 18, by + 24, bx + 28, by + ch - 24], radius=5, fill=(*accent, 255))

    # Badge pill
    f_b = fnt(20)
    bw = d.textlength(badge, font=f_b)
    d.rounded_rectangle([bx + 52, by + 20, bx + 52 + bw + 28, by + 56], radius=18, fill=(*accent, 255))
    d.text((bx + 66, by + 24), badge, font=f_b, fill=(*DARK, 255) if accent in (CYAN, GOLD, GREEN) else (*WHITE, 255))

    # Title + Subtitle
    d.text((bx + 52, by + 66), title, font=fnt(44), fill=(*WHITE, 255))
    d.text((bx + 52, by + 118), subtitle, font=fnt(26, bold=False), fill=(*SLATE, 240))
    ov.save(path, "PNG")


SCENES = [
    {
        "chapter": "Intro: Scattered Files Chaos",
        "img": ART / "scattered_files_chaos_1798013476238.jpg",
        "motion": "zoom_in",
        "badge": "THE PROBLEM",
        "title": "Stop Digging Through 50 Files",
        "subtitle": "PDFs, Docs, YouTube links & meeting notes scattered everywhere",
        "accent": RED,
        "narration": (
            "PDFs buried in Downloads, meeting notes spread across Google Docs, saved YouTube links you never revisit—"
            "finding one exact detail can eat half an hour. What if you could connect all fifty of those files into one "
            "free personal AI brain that answers only from your own notes, with clickable proof?"
        ),
    },
    {
        "chapter": None,
        "img": ART / "notebooklm_second_brain_hub_1798013487230.jpg",
        "motion": "zoom_out",
        "badge": "100% FREE",
        "title": "Your NotebookLM Second Brain",
        "subtitle": "Source-grounded AI • Clickable citations • Zero subscriptions",
        "accent": CYAN,
        "narration": (
            "That is exactly what Google NotebookLM lets you build in under ten minutes for zero rupees. "
            "Unlike regular AI chat that guesses from the open web, NotebookLM stays strictly grounded in your uploaded sources "
            "and cites the exact passage for every answer—holding up to fifty sources per notebook on the free plan."
        ),
    },
    {
        "chapter": "Step 1: Create One Focused Notebook Per Topic",
        "img": ART / "three_focused_notebooks_3d_1798013675303.jpg",
        "motion": "pan_right",
        "badge": "STEP 1 OF 5",
        "title": "One Focused Notebook Per Topic",
        "subtitle": "Client Research  •  Exam / Study Vault  •  Career & Projects",
        "accent": VIOLET,
        "narration": (
            "Step one is creating one focused notebook for each topic—like Client Research, Exam Prep, or Career Vault. "
            "Here is the biggest beginner mistake to avoid: do not dump unrelated personal, work, and study files into one giant notebook. "
            "Tighter topics give you dramatically cleaner, more accurate answers."
        ),
    },
    {
        "chapter": "Step 2: Add Up to 50 Mixed Sources (Free)",
        "img": ART / "uploading_mixed_sources_glassmorphic_1798013686716.jpg",
        "motion": "zoom_in",
        "badge": "STEP 2 OF 5",
        "title": "Drop In Up to 50 Mixed Sources",
        "subtitle": "PDFs, Google Docs, Slides, YouTube URLs & pasted notes — free",
        "accent": GOLD,
        "narration": (
            "Step two is loading up your sources. Inside one notebook, you can freely mix PDFs and text files, "
            "Google Docs and Slides pulled straight from Drive, YouTube video links whose transcripts are indexed automatically, "
            "and copied notes or web articles—up to fifty sources completely free."
        ),
    },
    {
        "chapter": "Step 3: Ask Cross-Document Questions with Citations",
        "img": ART / "cross_document_cited_answers_1798013677202.jpg",
        "motion": "pan_left",
        "badge": "STEP 3 OF 5",
        "title": "Cross-Document Cited Answers",
        "subtitle": "Click any [1] [2] [3] badge to jump to the exact source quote",
        "accent": CYAN,
        "narration": (
            "Step three is asking questions that connect across all your files at once. For example: "
            "compare deadlines and pricing across every uploaded PDF and meeting note. "
            "NotebookLM replies with small clickable number badges—click any badge to jump directly to the exact highlighted line "
            "in the original source file."
        ),
    },
    {
        "chapter": "Step 4: One-Click Studio Outputs & AI Podcast",
        "img": ART / "ai_audio_study_studio_1798013481142.jpg",
        "motion": "zoom_out",
        "badge": "STEP 4 OF 5",
        "title": "Studio Outputs & 2-Host AI Podcast",
        "subtitle": "Audio Overview • Study Guide • FAQ • 1-Page Briefing Doc",
        "accent": GOLD,
        "narration": (
            "Step four is opening the Studio panel to generate finished assets in one click. "
            "Turn all your sources into a structured Study Guide, FAQ, or one-page Briefing Doc—or generate an Audio Overview, "
            "which turns your dry notes into a realistic two-host podcast you can listen to while commuting. "
            "Use Customize to focus the hosts on one specific topic."
        ),
    },
    {
        "chapter": "Step 5: Keep It Clean & Grow Weekly",
        "img": ART / "second_brain_habits_growth_1798013678198.jpg",
        "motion": "zoom_in",
        "badge": "STEP 5 OF 5",
        "title": "Weekly 5-Minute Upkeep Habits",
        "subtitle": "Name files YYYY-MM  •  Pin top answers  •  Sync fresh Drive PDFs",
        "accent": GREEN,
        "narration": (
            "Step five keeps your second brain sharp long term. First, name files clearly with a date prefix so citations stay obvious. "
            "Second, pin your best answers as saved notes inside NotebookLM so you never lose great insights. "
            "And third, drop fresh PDFs in once a week—especially if you set up Part Two to auto-save Gmail attachments straight to Drive."
        ),
    },
    {
        "chapter": "Wrap-Up & Next Video",
        "img": ART / "notebooklm_second_brain_hub_1798013487230.jpg",
        "motion": "zoom_in",
        "badge": "AUTOFLOW AI",
        "title": "Watch Video #4 Next  •  Subscribe!",
        "subtitle": "Summarize 84-Page PDFs FREE with AI + 30-second fact-check",
        "accent": GOLD,
        "align": "center_bottom",
        "narration": (
            "In ten minutes, you turned fifty scattered files into one fast, cited second brain for zero rupees a month. "
            "Avoid uploading passwords or confidential IDs, and always click citations for critical decisions. "
            "Click Video Four for our PDF fact-check guide, and subscribe to AutoFlow AI for Video Six next!"
        ),
    },
]


async def _synth_edge(text, mp3):
    import edge_tts
    await edge_tts.Communicate(text, VOICE, rate=VOICE_RATE).save(str(mp3))


def synth_voice(text, out_wav):
    mp3 = out_wav.with_suffix(".mp3")
    last = None
    for _ in range(3):
        try:
            asyncio.run(_synth_edge(text, mp3))
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp3), "-ar", "44100", "-ac", "1", str(out_wav)],
                check=True,
            )
            return out_wav
        except Exception as e:
            last = e
    raise RuntimeError(f"TTS failed: {last}")


def render_motion_clip(img_path, ov_png, out_mkv, dur, motion):
    """Smooth Ken Burns motion on 3D render + crisp static glass lower-third overlay."""
    frames = max(2, int(round(dur * FPS)))
    # Pre-upscale to 2304x1296 so slow zoom/pan stays razor sharp with zero jitter
    if motion == "zoom_in":
        zp = f"zoompan=z='1.0+0.08*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"
    elif motion == "zoom_out":
        zp = f"zoompan=z='1.09-0.08*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"
    elif motion == "pan_right":
        zp = f"zoompan=z='1.07':x='(iw-iw/zoom)*on/{frames}':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"
    else:  # pan_left
        zp = f"zoompan=z='1.07':x='(iw-iw/zoom)*(1-on/{frames})':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS}"

    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", str(img_path),
        "-loop", "1", "-t", f"{dur:.3f}", "-i", str(ov_png),
        "-filter_complex",
        f"[0:v]scale=2304:1296:force_original_aspect_ratio=increase,crop=2304:1296,{zp},format=yuv420p[bg];"
        f"[bg][1:v]overlay=0:0:shortest=1,format=yuv420p[v]",
        "-map", "[v]",
        "-t", f"{dur:.3f}", "-r", str(FPS),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        str(out_mkv),
    ]
    subprocess.run(cmd, check=True)


def main():
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    print("1/4 synthesizing Andrew voiceover (+4%)...")
    voices = []
    for i, sc in enumerate(SCENES):
        wav = synth_voice(sc["narration"], WORK / f"voice_{i:02d}.wav")
        d_s = tts.duration(wav) + PAD
        voices.append((wav, d_s))
        print(f"  scene {i+1}: {d_s:.2f}s")

    print("2/4 rendering 8 cinematic 3D Ken Burns clips with glass lower-thirds...")
    vclips = []
    durs = []
    chapters = []
    t_acc = 0.0
    for i, (sc, (wav, dur)) in enumerate(zip(SCENES, voices)):
        # Give each clip extra XFADE tail so cross-dissolves don't clip voiceover
        clip_dur = dur + (XFADE if i < len(SCENES) - 1 else 0.0)
        if sc["chapter"]:
            chapters.append((t_acc, sc["chapter"]))
        ov_png = WORK / f"ov_{i:02d}.png"
        make_overlay_png(ov_png, sc["badge"], sc["title"], sc["subtitle"], sc["accent"], sc.get("align", "bottom_left"))
        mkv = WORK / f"v_{i:02d}.mkv"
        render_motion_clip(sc["img"], ov_png, mkv, clip_dur, sc["motion"])
        vclips.append(mkv)
        durs.append(dur)
        t_acc += dur

    print("3/4 chaining silky 0.7s xfade cross-dissolves + mastering audio (-17 LUFS)...")
    # Build video xfade filter graph
    inputs = []
    for vc in vclips:
        inputs += ["-i", str(vc)]
    aud_offset = len(vclips)
    for wav, dur in voices:
        inputs += ["-i", str(wav)]

    vf_parts = []
    prev = "[0:v]"
    offset = 0.0
    for i in range(1, len(vclips)):
        offset += durs[i - 1]
        out_lbl = f"[vx{i}]" if i < len(vclips) - 1 else "[vout]"
        vf_parts.append(f"{prev}[{i}:v]xfade=transition=fade:duration={XFADE}:offset={offset:.3f}{out_lbl}")
        prev = out_lbl

    # Build padded audio concat matching exact scene durations
    af_parts = []
    a_lbls = []
    for i, (_, dur) in enumerate(voices):
        af_parts.append(f"[{aud_offset + i}:a]apad=whole_dur={dur:.3f},atrim=0:{dur:.3f},asetpts=PTS-STARTPTS[a{i}]")
        a_lbls.append(f"[a{i}]")
    af_parts.append(f"{''.join(a_lbls)}concat=n={len(voices)}:v=0:a=1,loudnorm=I=-17:TP=-1:LRA=11[aout]")

    fc = ";".join(vf_parts + af_parts)
    out_mp4 = OUT / "video_3d.mp4"
    cmd = (
        ["ffmpeg", "-y", "-loglevel", "error"]
        + inputs
        + [
            "-filter_complex", fc,
            "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(out_mp4.resolve()),
        ]
    )
    subprocess.run(cmd, check=True)

    print("4/4 saving upload_checklist_3d.txt...")
    chap_lines = "\n".join(f"{fmt_ts(t)} {name}" for t, name in chapters)
    checklist = (
        f"UPLOAD CHECKLIST (Video #5 — CINEMATIC 3D EDITION)\n\n"
        f"Title:\nBuild a FREE Second Brain in NotebookLM (10 Min)\n\n"
        f"Chapters:\n{chap_lines}\n\n"
        f"Files:\n- video_3d.mp4 (3D glassmorphic + Ken Burns + xfade)\n- thumbnail.jpg (matching 3D thumbnail)\n"
    )
    (OUT / "upload_checklist_3d.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} ({t_acc:.1f}s / {t_acc/60:.2f} min)")


if __name__ == "__main__":
    main()
