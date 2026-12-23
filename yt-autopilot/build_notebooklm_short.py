"""Build Video #5's data-backed companion Short:
'50 Files -> 1 FREE AI Brain (NotebookLM)!'

Follows proven channel rules:
- Frame 0 (0.0s): INSTANT bold '50 FILES -> 1 AI BRAIN' visual + fast punchy hook (NO slow question!)
- Straight into Step 1 right after the hook
- 6 unique themed backgrounds (zero repetitive flat black!)
- Voice: en-US-AndrewMultilingualNeural (+18%, PAD=0.05s, loudnorm -16 LUFS)
- Word-by-word bright yellow (#FFE600) karaoke captions
- Exports BOTH video.mp4 (clean) and video_with_pip.mp4 (glowing presenter bubble)
- Zero missing emoji glyphs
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
OUT = S.OUT_DIR / "2026-12-23_notebooklm-50-to-1-brain_short"
WORK = OUT / "work_nb_short"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+18%"
PAD = 0.05

WHITE = (255, 255, 255)
SLATE = (196, 210, 232)
MUTED = (144, 162, 188)
YELLOW = (255, 230, 0)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
CYAN = (34, 211, 238)
BLUE = (59, 130, 246)
VIOLET = (139, 92, 246)
RED = (239, 68, 68)
AMBER = (245, 158, 11)
DARK = (12, 18, 34)
LIGHT = (246, 249, 252)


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


def glow(img, cx, cy, r, col, alpha=95):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*col, alpha))
    ov = ov.filter(ImageFilter.GaussianBlur(r // 2))
    out = img.convert("RGBA")
    out.alpha_composite(ov)
    return out.convert("RGB")


def pill(d, x, y, text, bg, fg=WHITE, size=26, px=22, py=9):
    f = fnt(size)
    tw = d.textlength(text, font=f)
    h = size + py * 2
    d.rounded_rectangle([x, y, x + tw + px * 2, y + h], radius=h // 2, fill=bg)
    d.text((x + px, y + py - 2), text, font=f, fill=fg)
    return x + tw + px * 2


def draw_chk(d, cx, cy, r=18, bg=GREEN, fg=DARK):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    d.line([(cx - r // 2 + 1, cy), (cx - 2, cy + r // 2 - 2), (cx + r // 2 + 1, cy - r // 2 + 2)], fill=fg, width=4)


# ---------- 6 UNIQUE THEMED SCENES ----------

def s1_frame0_hook(path, state):
    """FRAME 0: Instant 50 FILES -> 1 AI BRAIN transformation!"""
    img = v_grad((10, 18, 40), (8, 12, 24))
    img = glow(img, 240, 560, 320, RED, 85)
    img = glow(img, 820, 960, 340, CYAN, 100)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 64):
        d.line([(x, 0), (x, H)], fill=(18, 30, 52), width=1)
    for y in range(0, H, 64):
        d.line([(0, y), (W, y)], fill=(18, 30, 52), width=1)

    nx = pill(d, 76, 160, "100% FREE", GREEN, DARK, size=28)
    pill(d, nx + 20, 160, "NOTEBOOKLM", CYAN, DARK, size=28)

    d.text((76, 268), "50 FILES", font=fnt(104), fill=WHITE)
    d.text((76, 386), "-> 1 AI BRAIN", font=fnt(94), fill=GOLD)

    # Top card: Scattered chaos
    d.rounded_rectangle([76, 545, W - 76, 768], radius=28, fill=(44, 18, 28), outline=RED, width=5)
    pill(d, 114, 576, "SCATTERED  •  4 HRS LOST", RED, WHITE, size=22, px=18, py=8)
    tags = [("PDFs", RED), ("DOCS", BLUE), ("YT", VIOLET), ("NOTES", AMBER)]
    tx = 114
    for lbl, col in tags:
        tx = pill(d, tx, 660, lbl, col, DARK if col == AMBER else WHITE, size=26, px=28, py=12) + 22

    # Gold beam arrow
    d.line([(W // 2, 772), (W // 2, 842)], fill=GOLD, width=14)
    d.polygon([(W // 2 - 28, 822), (W // 2, 858), (W // 2 + 28, 822)], fill=GOLD)

    # Bottom card: Crisp NotebookLM hub
    d.rounded_rectangle([76, 862, W - 76, 1185], radius=28, fill=LIGHT, outline=CYAN, width=6)
    pill(d, 114, 894, "ONE CITED SECOND BRAIN", CYAN, DARK, size=22, px=18, py=8)
    items = [("Cross-doc answers + citations", "[1][2]"), ("1-click Study Guide & Briefing", "STUDIO"), ("2-host AI Audio Podcast", "AUDIO")]
    ry = 964
    for lbl, b in items:
        d.rounded_rectangle([114, ry, W - 114, ry + 58], radius=12, fill=WHITE, outline=(204, 224, 236), width=2)
        draw_chk(d, 150, ry + 29, r=15)
        d.text((184, ry + 12), lbl, font=fnt(27, bold=False), fill=DARK)
        pill(d, W - 260, ry + 11, b, (224, 242, 254), BLUE, size=19, px=14, py=5)
        ry += 68
    img.save(path)


def s2_step1_sources(path, state):
    """Deep teal-cyan source upload studio."""
    img = v_grad((6, 28, 36), (8, 12, 26))
    img = glow(img, 860, 440, 320, CYAN, 85)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 72):
        d.line([(x, 0), (x, H)], fill=(12, 42, 56), width=1)

    pill(d, 76, 185, "STEP 1 OF 4", CYAN, DARK, size=28)
    d.text((76, 282), "1 TOPIC =", font=fnt(78), fill=WHITE)
    d.text((76, 372), "1 NOTEBOOK", font=fnt(78), fill=GOLD)

    rows = [
        ("PDF & TXT FILES", "Up to 500K words each", BLUE),
        ("DOCS & SLIDES", "Direct from Google Drive", GREEN),
        ("YOUTUBE URLS", "Auto-indexes transcripts", RED),
        ("WEB & NOTES", "50 sources free per vault", VIOLET),
    ]
    ry = 525
    for i, (h, s, c) in enumerate(rows):
        hi = i <= state
        d.rounded_rectangle([76, ry, W - 76, ry + 132], radius=22, fill=(14, 34, 48), outline=c if hi else (42, 62, 82), width=4 if hi else 2)
        draw_chk(d, 132, ry + 66, r=22, bg=c if hi else (42, 62, 82), fg=DARK if (hi and c == GREEN) else WHITE)
        d.text((180, ry + 26), h, font=fnt(34), fill=WHITE if hi else MUTED)
        d.text((180, ry + 74), s, font=fnt(25, bold=False), fill=SLATE if hi else MUTED)
        ry += 154
    img.save(path)


def s3_step2_checkboxes(path, state):
    """Deep royal-blue source checkbox filter visual."""
    img = v_grad((10, 20, 48), (6, 12, 28))
    img = glow(img, 240, 760, 300, BLUE, 90)
    d = ImageDraw.Draw(img)
    for y in range(0, H, 90):
        d.line([(0, y), (W, y)], fill=(18, 34, 68), width=1)

    pill(d, 76, 185, "STEP 2 OF 4  •  PRO TIP", BLUE, WHITE, size=26)
    d.text((76, 282), "USE SOURCE", font=fnt(78), fill=WHITE)
    d.text((76, 372), "CHECKBOXES", font=fnt(78), fill=GOLD)

    files = [
        ("Vendor_A_Quote.pdf", True),
        ("Vendor_B_Quote.pdf", True),
        ("Old_2024_Budget.pdf", False),
        ("Kickoff_Notes.doc", state >= 1),
    ]
    d.rounded_rectangle([76, 530, W - 76, 1085], radius=28, fill=(16, 28, 56), outline=CYAN, width=4)
    d.text((118, 574), "Uncheck old files  •  Isolate 2 PDFs!", font=fnt(30), fill=GOLD)
    fy = 656
    for fn, checked in files:
        d.rounded_rectangle([114, fy, W - 114, fy + 84], radius=16, fill=(26, 44, 80) if checked else (16, 24, 44))
        if checked:
            draw_chk(d, 158, fy + 42, r=18, bg=CYAN, fg=DARK)
        else:
            d.rounded_rectangle([140, fy + 24, 176, fy + 60], radius=8, outline=MUTED, width=3)
        d.text((204, fy + 22), fn, font=mono(30), fill=WHITE if checked else MUTED)
        fy += 102
    img.save(path)


def s4_step3_citations(path, state):
    """Midnight-violet prompt & citation badge visual."""
    img = v_grad((20, 12, 42), (10, 12, 26))
    img = glow(img, 840, 620, 320, VIOLET, 95)
    d = ImageDraw.Draw(img)
    for i in range(-H, W + H, 160):
        d.line([(i, 0), (i - 360, H)], fill=(32, 22, 60), width=2)

    pill(d, 76, 185, "STEP 3 OF 4", VIOLET, WHITE, size=28)
    d.text((76, 282), "ASK & CLICK", font=fnt(78), fill=WHITE)
    d.text((76, 372), "CITATIONS", font=fnt(78), fill=GOLD)

    d.rounded_rectangle([76, 535, W - 76, 725], radius=24, fill=(28, 24, 58), outline=GOLD, width=4)
    pill(d, 114, 566, "PROMPT", GOLD, DARK, size=21, px=16, py=6)
    d.text((114, 628), '"Compare prices & deadlines in a table."', font=fnt(32), fill=WHITE)

    ans = [
        ("Vendor A: Rs 48,000 fixed", "[1] p.12"),
        ("Notice period: 30 days prior", "[2] p.41"),
        ("Launch date: Jan 18, 2027", "[3] Notes"),
    ]
    ay = 775
    for i, (t, b) in enumerate(ans):
        hi = i <= state
        d.rounded_rectangle([76, ay, W - 76, ay + 104], radius=20, fill=(20, 34, 62), outline=CYAN if hi else (54, 58, 92), width=4 if hi else 2)
        d.text((114, ay + 30), t, font=fnt(32, bold=False), fill=WHITE if hi else MUTED)
        pill(d, W - 270, ay + 25, b, BLUE if hi else (48, 54, 84), WHITE, size=22, px=16, py=8)
        ay += 126
    img.save(path)


def s5_step4_studio(path, state):
    """Warm amber-gold studio podcast & study guide backdrop."""
    img = v_grad((32, 20, 8), (12, 12, 22))
    img = glow(img, W // 2, 760, 360, AMBER, 90)
    d = ImageDraw.Draw(img)
    for r in [460, 350, 240]:
        d.ellipse([W // 2 - r, 780 - r, W // 2 + r, 780 + r], outline=(76, 52, 20), width=2)

    pill(d, 76, 185, "STEP 4 OF 4", AMBER, DARK, size=28)
    d.text((76, 282), "1-CLICK STUDIO", font=fnt(76), fill=WHITE)
    d.text((76, 372), "& AI PODCAST", font=fnt(76), fill=GOLD)

    cards = [
        ("STUDY GUIDE", "Quizzes, glossary & FAQ", CYAN),
        ("BRIEFING DOC", "1-page shareable summary", GREEN),
        ("AUDIO OVERVIEW", "2-host podcast from YOUR docs!", GOLD),
    ]
    cy = 550
    for i, (h, s, c) in enumerate(cards):
        hi = i == state or state >= 2
        d.rounded_rectangle([76, cy, W - 76, cy + 162], radius=26, fill=(28, 22, 14), outline=c if hi else (72, 54, 28), width=5 if hi else 2)
        pill(d, 114, cy + 28, h, c, DARK, size=22, px=18, py=7)
        d.text((114, cy + 92), s, font=fnt(34, bold=hi), fill=WHITE if hi else SLATE)
        cy += 190
    img.save(path)


def s6_cta(path, state):
    """Navy + Cyan spotlight CTA pointing straight to the 7:43 full guide."""
    img = v_grad((8, 18, 44), (16, 12, 34))
    img = glow(img, W // 2, 620, 420, CYAN, 85)
    d = ImageDraw.Draw(img)

    pill(d, 76, 195, "FULL 7:43 GUIDE", GOLD, DARK, size=28)
    d.text((76, 290), "GET ALL 3", font=fnt(78), fill=WHITE)
    d.text((76, 380), "EXACT PROMPTS", font=fnt(74), fill=GOLD)

    d.rounded_rectangle([76, 535, W - 76, 975], radius=32, fill=(16, 26, 54), outline=CYAN, width=5)
    d.text((126, 585), "INSIDE THE FULL TUTORIAL:", font=fnt(30), fill=GOLD)
    bullets = [
        "All 7 steps + Convert-to-Source trick",
        "Scanned-PDF OCR & Drive sync tip",
        "3 copy-paste prompts + live example",
    ]
    y = 670
    for i, b in enumerate(bullets):
        draw_chk(d, 146, y + 22, r=18, bg=GREEN if i <= state else (42, 64, 96), fg=DARK)
        d.text((192, y), b, font=fnt(33, bold=(i == state)), fill=WHITE if i <= state else SLATE)
        y += 92

    d.rounded_rectangle([76, 1055, W - 76, 1195], radius=70, fill=YELLOW)
    cta = "TAP RELATED VIDEO BELOW"
    tw = d.textlength(cta, font=fnt(40))
    d.text(((W - tw) / 2, 1102), cta, font=fnt(40), fill=DARK)
    img.save(path)


BEATS = [
    {
        "narration": "Fifty scattered files into one free AI brain—in ten minutes!",
        "draw": s1_frame0_hook,
        "states": [0],
    },
    {
        "narration": "Step one: make one NotebookLM vault per topic, and drop in PDFs, Docs, YouTube links, or notes.",
        "draw": s2_step1_sources,
        "states": [0, 1, 2, 3],
    },
    {
        "narration": "Step two: use the left checkboxes to hide outdated files or compare exactly two PDFs.",
        "draw": s3_step2_checkboxes,
        "states": [0, 1],
    },
    {
        "narration": "Step three: ask cross-document questions, then click any citation badge to verify the exact quote.",
        "draw": s4_step3_citations,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step four: turn everything into a study guide, briefing doc, or two-host AI podcast in one click.",
        "draw": s5_step4_studio,
        "states": [0, 1, 2],
    },
    {
        "narration": "Want all three copy-paste prompts and the full setup? Tap the related video below, and subscribe to AutoFlow AI!",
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

    print("2/5 rendering 6 unique themed NotebookLM scenes...")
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
    title = "50 Files -> 1 FREE AI Brain (NotebookLM)"
    description = (
        "Turn up to 50 scattered PDFs, Google Docs, YouTube links, and notes into one free, cited AI second brain "
        "using Google NotebookLM—plus source checkboxes and 1-click AI podcasts!\n\n"
        "Watch the full 7:43 step-by-step guide linked in the Related Video right below!\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#notebooklm #secondbrain #freeaitools #shorts #aiautomation"
    )
    tags = [
        "notebooklm tutorial", "50 files 1 ai brain", "second brain ai free",
        "google notebooklm", "notebooklm audio overview", "free ai tools",
        "autoflow ai", "shorts",
    ]
    checklist = (
        f"UPLOAD CHECKLIST (short — Video #5 companion, Frame-0 hook)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files:\n- video.mp4 (clean)\n- video_with_pip.mp4 (with glowing presenter bubble)\n\n"
        f"Related video (YouTube Studio):\n"
        f"- Link to: 'Build a FREE Second Brain in NotebookLM (Full Guide)'\n\n"
        f"Pinned comment:\n"
        f"Tap the Related video above for the full 7:43 guide + all 3 copy-paste prompts! What's your first NotebookLM vault?\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} & {out_pip} ({t0:.1f}s | Hook={voices[0][1]:.2f}s)")


if __name__ == "__main__":
    main()
