"""Build Video #4's data-backed companion Short:
'84 Pages -> 5 Verified Bullets with FREE AI!'

Rules from channel analytics:
- Frame 0 (0.0s - ~3.0s): INSTANT bold '84 PAGES -> 5 BULLETS' visual + fast punchy hook (NO slow question!)
- Straight into Step 1 by ~second 3!
- Unique non-repetitive scene backgrounds tailored to the PDF -> Verified Summary story
- Voice: en-US-AndrewMultilingualNeural (+18%, PAD=0.05s, loudnorm -16 LUFS)
- Word-by-word bright yellow (#FFE600) karaoke captions
- Exports BOTH video.mp4 (clean) and video_with_pip.mp4 (audio-reactive glowing presenter bubble)
- Zero missing emoji glyphs (100% crisp geometric shapes & text)
"""
import asyncio
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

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
from autopilot.pip_bubble import apply_pip_bubble

W, H = 1080, 1920
OUT = S.OUT_DIR / "2026-12-22_pdf-84-to-5-bullets_short"
WORK = OUT / "work_pdf_short"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+18%"
PAD = 0.05

WHITE = (255, 255, 255)
SLATE = (196, 206, 228)
MUTED = (146, 158, 184)
YELLOW = (255, 230, 0)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
PDF_RED = (232, 68, 84)
BLUE = (59, 130, 246)
VIOLET = (139, 92, 246)
AMBER = (245, 158, 11)
DARK = (14, 18, 32)
LIGHT = (248, 247, 252)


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


def mono(size):
    for p in ["C:/Windows/Fonts/consolab.ttf", "C:/Windows/Fonts/consola.ttf", "DejaVuSansMono.ttf"]:
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return fnt(size, bold=False)


def v_grad(c1, c2):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(0, H, 4):
        t = y / H
        d.rectangle([0, y, W, y + 4], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return img


def glow(img, cx, cy, r, col, alpha=105):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*col, alpha))
    ov = ov.filter(ImageFilter.GaussianBlur(r // 2))
    out = img.convert("RGBA")
    out.alpha_composite(ov)
    return out.convert("RGB")


def pill(d, x, y, text, bg, fg=WHITE, size=28, px=24, py=10):
    f = fnt(size)
    tw = d.textlength(text, font=f)
    h = size + py * 2
    d.rounded_rectangle([x, y, x + tw + px * 2, y + h], radius=h // 2, fill=bg)
    d.text((x + px, y + py - 2), text, font=f, fill=fg)
    return x + tw + px * 2


def draw_chk(d, cx, cy, r=18, bg=GREEN, fg=DARK):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    d.line([(cx - r // 2 + 1, cy), (cx - 2, cy + r // 2 - 2), (cx + r // 2 + 1, cy - r // 2 + 2)], fill=fg, width=4)


# ---------- 6 UNIQUE HIGH-RETENTION SCENES ----------

def s1_frame0_hook(path, state):
    """FRAME 0 SCROLL-STOPPER: Dramatic 84 PAGES -> 5 BULLETS transformation!"""
    img = v_grad((26, 8, 16), (8, 14, 24))
    img = glow(img, 240, 560, 320, PDF_RED, 95)
    img = glow(img, 840, 960, 340, GREEN, 90)
    d = ImageDraw.Draw(img)

    # Subtle micro-grid
    for x in range(0, W, 64):
        d.line([(x, 0), (x, H)], fill=(34, 20, 30), width=1)
    for y in range(0, H, 64):
        d.line([(0, y), (W, y)], fill=(34, 20, 30), width=1)

    nx = pill(d, 76, 160, "100% FREE", GREEN, DARK, size=28)
    pill(d, nx + 20, 160, "FACT-CHECKED", GOLD, DARK, size=28)

    # Bold instant number shock hero
    d.text((76, 268), "84 PAGES", font=fnt(104), fill=WHITE)
    d.text((76, 386), "-> 5 BULLETS", font=fnt(100), fill=GOLD)

    # Top transformation card: Thick red PDF
    d.rounded_rectangle([76, 545, W - 76, 770], radius=28, fill=(50, 16, 26), outline=PDF_RED, width=5)
    pill(d, 114, 578, "PDF  •  84 PAGES  (~2.5 HRS)", PDF_RED, WHITE, size=22, px=18, py=8)
    for i in range(3):
        lw = 780 if i % 2 == 0 else 560
        d.rounded_rectangle([114, 646 + i * 32, 114 + lw, 664 + i * 32], radius=8, fill=(142, 86, 100))

    # Glowing golden arrow
    d.line([(W // 2, 774), (W // 2, 842)], fill=GOLD, width=14)
    d.polygon([(W // 2 - 28, 822), (W // 2, 858), (W // 2 + 28, 822)], fill=GOLD)

    # Bottom transformation card: Crisp white verified summary
    d.rounded_rectangle([76, 862, W - 76, 1185], radius=28, fill=LIGHT, outline=GREEN, width=6)
    pill(d, 114, 894, "VERIFIED IN SECONDS", GREEN, DARK, size=22, px=18, py=8)
    items = [("1. Annual fee fixed", "[p.12]"), ("2. 30-day notice rule", "[p.41]"), ("3. Free data export", "[p.78]")]
    ry = 964
    for lbl, cite in items:
        d.rounded_rectangle([114, ry, W - 114, ry + 58], radius=12, fill=WHITE, outline=(208, 224, 214), width=2)
        draw_chk(d, 150, ry + 29, r=15)
        d.text((184, ry + 12), lbl, font=fnt(28, bold=False), fill=DARK)
        pill(d, W - 242, ry + 11, cite, (224, 242, 254), BLUE, size=20, px=14, py=5)
        ry += 68
    img.save(path)


def s2_step1_notebook(path, state):
    """Deep teal-blue grounded knowledge studio."""
    img = v_grad((6, 22, 34), (8, 12, 26))
    img = glow(img, 860, 420, 300, BLUE, 90)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 72):
        d.line([(x, 0), (x, H)], fill=(14, 36, 54), width=1)

    pill(d, 76, 185, "STEP 1 OF 3", BLUE, WHITE, size=28)
    d.text((76, 282), "USE FREE", font=fnt(78), fill=WHITE)
    d.text((76, 372), "NOTEBOOKLM", font=fnt(78), fill=GOLD)

    d.rounded_rectangle([76, 520, W - 76, 1100], radius=30, fill=(14, 26, 44), outline=BLUE, width=4)
    d.text((120, 566), "notebooklm.google.com", font=mono(30), fill=GOLD)

    rows = [
        ("Upload your PDF", "Works with multiple files", GREEN),
        ("Clickable page citations", "Jumps straight to quote", BLUE),
        ("Scanned PDF? Drive OCR", "Open with Google Docs", AMBER),
    ]
    ry = 656
    for i, (h, s, c) in enumerate(rows):
        hi = i <= state
        d.rounded_rectangle([114, ry, W - 114, ry + 118], radius=20, fill=(22, 38, 62), outline=c if hi else (48, 64, 92), width=4 if hi else 2)
        draw_chk(d, 160, ry + 59, r=20, bg=c if hi else (48, 64, 92), fg=DARK if (hi and c != BLUE) else WHITE)
        d.text((208, ry + 22), h, font=fnt(34), fill=WHITE if hi else MUTED)
        d.text((208, ry + 68), s, font=fnt(25, bold=False), fill=SLATE if hi else MUTED)
        ry += 140
    img.save(path)


def s3_step2_prompt(path, state):
    """Midnight-violet prompt engineering canvas."""
    img = v_grad((16, 10, 34), (10, 12, 24))
    img = glow(img, 220, 760, 300, VIOLET, 90)
    d = ImageDraw.Draw(img)
    for i in range(-H, W + H, 160):
        d.line([(i, 0), (i - 360, H)], fill=(28, 20, 52), width=2)

    pill(d, 76, 185, "STEP 2 OF 3", VIOLET, WHITE, size=28)
    d.text((76, 282), "PASTE THIS", font=fnt(78), fill=WHITE)
    d.text((76, 372), "3-PART PROMPT", font=fnt(76), fill=GOLD)

    parts = [
        ("1. SUMMARY", '"5 key bullet points in plain English."', BLUE),
        ("2. PROOF", '"Every number, date & deadline + exact page #."', GOLD),
        ("3. GUARDRAIL", '"If missing, write NOT FOUND — never guess!"', GREEN),
    ]
    y = 535
    for i, (tag, q, c) in enumerate(parts):
        hi = i == state or state >= 2
        d.rounded_rectangle([76, y, W - 76, y + 178], radius=26, fill=(24, 22, 48), outline=c if hi else (58, 54, 92), width=5 if hi else 2)
        pill(d, 114, y + 26, tag, c, DARK if c in (GOLD, GREEN) else WHITE, size=22, px=18, py=7)
        d.text((114, y + 92), q, font=fnt(31, bold=hi), fill=WHITE if hi else SLATE)
        y += 206
    img.save(path)


def s4_step3_factcheck(path, state):
    """Deep forest-emerald verified fact-check shield canvas."""
    img = v_grad((6, 28, 20), (6, 14, 12))
    img = glow(img, W // 2, 740, 360, GREEN, 85)
    d = ImageDraw.Draw(img)
    for r in [460, 360, 260]:
        d.ellipse([W // 2 - r, 760 - r, W // 2 + r, 760 + r], outline=(18, 64, 44), width=2)

    pill(d, 76, 185, "STEP 3 OF 3", GREEN, DARK, size=28)
    d.text((76, 282), "30-SECOND", font=fnt(78), fill=WHITE)
    d.text((76, 372), "FACT-CHECK", font=fnt(78), fill=GOLD)

    checks = [
        ("CLICK CITATIONS", "Verify quotes in 1 tap"),
        ("CTRL+F 3 NUMBERS", "Catch any rounding errors"),
        ("ASK: WHAT'S MISSED?", "Spots hidden fine print"),
    ]
    y = 550
    for i, (h, s) in enumerate(checks):
        hi = i <= state
        d.rounded_rectangle([76, y, W - 76, y + 160], radius=26, fill=(14, 38, 28), outline=GOLD if i == state else GREEN, width=5 if i == state else 2)
        draw_chk(d, 142, y + 80, r=28, bg=GREEN if hi else (32, 68, 52), fg=DARK)
        d.text((196, y + 32), h, font=fnt(38), fill=WHITE if hi else MUTED)
        d.text((196, y + 88), s, font=fnt(28, bold=False), fill=GOLD if i == state else SLATE)
        y += 192
    img.save(path)


def s5_split_result(path, state):
    """High-contrast vertical split: Crimson 2.5 hrs vs Emerald 90 sec."""
    img = Image.new("RGB", (W, H), (36, 14, 20))
    d = ImageDraw.Draw(img)
    d.rectangle([W // 2, 0, W, H], fill=(10, 44, 28))
    d.line([(W // 2, 0), (W // 2, H)], fill=GOLD, width=6)

    d.rounded_rectangle([120, 195, W - 120, 315], radius=30, fill=(14, 16, 26), outline=GOLD, width=3)
    h = "BEFORE  vs  AFTER"
    hw = d.textlength(h, font=fnt(44))
    d.text(((W - hw) / 2, 226), h, font=fnt(44), fill=WHITE)

    d.text((76, 440), "2.5 HRS", font=fnt(82), fill=(255, 130, 142))
    d.text((76, 540), "MANUAL READ", font=fnt(40), fill=WHITE)
    for y, t in [(680, "Skim 84 pages"), (760, "Miss key clauses"), (840, "Exhausted brain")]:
        d.ellipse([76, y + 12, 96, y + 32], fill=PDF_RED)
        d.text((116, y), t, font=fnt(30, bold=False), fill=SLATE)

    d.text((W // 2 + 52, 440), "90 SEC", font=fnt(82), fill=GOLD)
    d.text((W // 2 + 52, 540), "VERIFIED AI", font=fnt(40), fill=WHITE)
    for y, t in [(680, "5 crisp bullets"), (760, "Exact page #s"), (840, "100% Free!")]:
        draw_chk(d, W // 2 + 68, y + 22, r=16, bg=GREEN, fg=DARK)
        d.text((W // 2 + 104, y), t, font=fnt(30, bold=(t == "100% Free!")), fill=GOLD if t == "100% Free!" else WHITE)
    img.save(path)


def s6_cta(path, state):
    """Dark navy spotlight pointing down to Related Video."""
    img = v_grad((10, 16, 42), (16, 10, 28))
    img = glow(img, W // 2, 620, 420, PDF_RED, 75)
    d = ImageDraw.Draw(img)

    pill(d, 76, 195, "FULL 4:00 WALKTHROUGH", GOLD, DARK, size=28)
    d.text((76, 290), "GET THE EXACT", font=fnt(76), fill=WHITE)
    d.text((76, 380), "PROMPT & CHECKLIST", font=fnt(66), fill=GOLD)

    d.rounded_rectangle([76, 535, W - 76, 975], radius=32, fill=(18, 22, 46), outline=GREEN, width=5)
    d.text((126, 585), "INSIDE THE FULL VIDEO:", font=fnt(30), fill=GOLD)
    bullets = [
        "NotebookLM vs Gemini vs ChatGPT",
        "Free scanned-PDF OCR trick",
        "Copy-paste 3-part prompt",
    ]
    y = 670
    for i, b in enumerate(bullets):
        draw_chk(d, 146, y + 22, r=18, bg=GREEN if i <= state else (42, 64, 96), fg=DARK)
        d.text((192, y), b, font=fnt(34, bold=(i == state)), fill=WHITE if i <= state else SLATE)
        y += 92

    d.rounded_rectangle([76, 1055, W - 76, 1195], radius=70, fill=YELLOW)
    cta = "TAP RELATED VIDEO BELOW"
    tw = d.textlength(cta, font=fnt(40))
    d.text(((W - tw) / 2, 1102), cta, font=fnt(40), fill=DARK)
    img.save(path)


BEATS = [
    # FRAME 0 HOOK — ~2.8 seconds, straight into Step 1 by second 3!
    {
        "narration": "Eighty-four pages to five verified bullets—free, in seconds!",
        "draw": s1_frame0_hook,
        "states": [0],
    },
    {
        "narration": "Step one: upload your PDF to Google NotebookLM for clickable page citations.",
        "draw": s2_step1_notebook,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step two: ask for five bullets, exact page numbers, and say never guess if missing.",
        "draw": s3_step2_prompt,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step three: run a thirty-second check—click citations, spot-check numbers, ask what was missed.",
        "draw": s4_step3_factcheck,
        "states": [0, 1, 2],
    },
    {
        "narration": "Two and a half hours of reading becomes ninety seconds—verified and free.",
        "draw": s5_split_result,
        "states": [0],
    },
    {
        "narration": "Want the exact prompt and tool guide? Tap the related video below, and subscribe to AutoFlow AI!",
        "draw": s6_cta,
        "states": [0, 1, 2],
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


def ts(t):
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def write_karaoke_ass(timeline, path):
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Arial,68,&H00FFFFFF,&H0000E6FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,70,70,400,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    chunk = 3
    for sc in timeline:
        words = sc["narration"].split()
        speech = max(0.35, sc["dur"] - PAD)
        groups = [words[i : i + chunk] for i in range(0, len(words), chunk)]
        total_w = sum(len(w) + 1 for w in words) or 1
        t = sc["start"]
        for g in groups:
            g_dur = speech * sum(len(w) + 1 for w in g) / total_w
            wt_sum = sum(len(w) + 1 for w in g) or 1
            wt = t
            for idx, active_word in enumerate(g):
                w_dur = g_dur * (len(active_word) + 1) / wt_sum
                parts = []
                for j, w in enumerate(g):
                    clean = w.replace("{", "(").replace("}", ")")
                    if j == idx:
                        parts.append(r"{\c&H0000E6FF&}" + clean + r"{\c&H00FFFFFF&}")
                    else:
                        parts.append(clean)
                ev.append(f"Dialogue: 0,{ts(wt)},{ts(wt + w_dur)},Cap,,0,0,0,,{' '.join(parts)}")
                wt += w_dur
            t += g_dur
    Path(path).write_text(hdr + "\n".join(ev) + "\n", encoding="utf-8")


def main():
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    print("1/5 synthesizing Andrew voiceover (+18%, PAD=0.05s)...")
    voices = []
    for i, b in enumerate(BEATS):
        wav = synth_voice(b["narration"], WORK / f"voice_{i:02d}.wav")
        d_s = tts.duration(wav) + PAD
        voices.append((wav, d_s))
        print(f"  beat {i+1}: {d_s:.2f}s")

    print("2/5 rendering 6 unique themed PDF-to-Bullets scenes...")
    seg_clips = []
    timeline = []
    t0 = 0.0
    seg_idx = 0
    for i, (b, (wav, dur)) in enumerate(zip(BEATS, voices)):
        states = b["states"]
        state_dur = dur / len(states)
        sub_files = []
        for s_i, st in enumerate(states):
            png = WORK / f"b{i:02d}_s{s_i:02d}.png"
            b["draw"](png, st)
            sub_mkv = WORK / f"sub_{seg_idx:02d}.mkv"
            subprocess.run(
                [
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-loop", "1", "-framerate", "30", "-i", str(png),
                    "-t", f"{state_dur:.3f}", "-r", "30",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                    str(sub_mkv),
                ],
                check=True,
            )
            sub_files.append(sub_mkv)
            seg_idx += 1

        sub_list = WORK / f"sublist_{i:02d}.txt"
        sub_list.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in sub_files))
        beat_mkv = WORK / f"beat_{i:02d}.mkv"
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error",
                "-f", "concat", "-safe", "0", "-i", str(sub_list),
                "-i", str(wav),
                "-map", "0:v:0", "-map", "1:a:0",
                "-af", f"apad=whole_dur={dur:.3f}",
                "-t", f"{dur:.3f}",
                "-c:v", "copy",
                "-c:a", "pcm_s16le", "-ar", "44100", "-ac", "1",
                str(beat_mkv),
            ],
            check=True,
        )
        seg_clips.append(beat_mkv)
        timeline.append({"start": t0, "dur": dur, "narration": b["narration"]})
        t0 += dur

    print("3/5 burning yellow karaoke captions + loudnorm (-16 LUFS)...")
    write_karaoke_ass(timeline, WORK / "cap.ass")
    concat_list = WORK / "list.txt"
    concat_list.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in seg_clips))
    out_mp4 = OUT / "video.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", "list.txt",
            "-vf", "subtitles=cap.ass",
            "-af", "loudnorm=I=-16:TP=-1:LRA=11",
            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(out_mp4.resolve()),
        ],
        cwd=WORK,
        check=True,
    )

    print("4/5 creating video_with_pip.mp4 (audio-reactive presenter bubble)...")
    out_pip = OUT / "video_with_pip.mp4"
    apply_pip_bubble(out_mp4, out_pip)

    print("5/5 saving metadata & upload checklist...")
    title = "84 Pages -> 5 Verified Bullets with FREE AI!"
    description = (
        "Turn an 84-page PDF into 5 verified bullet points in seconds using free AI (NotebookLM) — "
        "plus the exact 30-second fact-check routine so you never get burned by hallucinated numbers or fine print.\n\n"
        "Watch the full 4:00 tutorial linked in the Related Video right below!\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#pdfsummary #notebooklm #freeaitools #shorts #aiautomation"
    )
    tags = [
        "summarize pdf with ai free", "84 pages to 5 bullets", "notebooklm tutorial",
        "free ai tools", "check ai summary for mistakes", "productivity hacks",
        "autoflow ai", "shorts",
    ]
    meta = {
        "title": title,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "short",
        "voice": VOICE,
        "hook_seconds": round(voices[0][1], 2),
        "style": "frame0-shock-6-unique-scenes-v4",
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}.** {b['narration']}\n" for i, b in enumerate(BEATS)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (short — Video #4 companion, Frame-0 hook)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files:\n- video.mp4 (clean)\n- video_with_pip.mp4 (with glowing presenter bubble)\n\n"
        f"Related video (YouTube Studio):\n"
        f"- Link to: 'Summarize 84-Page PDFs FREE with AI (No Errors)'\n\n"
        f"Pinned comment:\n"
        f"Tap the Related video above for the full 4:00 copy-paste prompt + scanned-PDF trick! What's the longest PDF you've had to read?\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} & {out_pip} ({t0:.1f}s | Hook={voices[0][1]:.2f}s)")


if __name__ == "__main__":
    main()
