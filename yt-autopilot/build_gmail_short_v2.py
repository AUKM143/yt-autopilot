"""Build v2 Gmail Auto-Sorter Short in the minimalist matte-black progressive motion-graphics style.

Saves to a NEW output folder so the previous Short remains untouched.
Follows SHORTS_STYLE_GUIDE.md:
- Matte pure-black (#0A0A0A) canvas, tiny uppercase kicker, bold left-aligned headline
- Thin-bordered rounded cards with active-item crisp white focus swap
- Progressive sub-beat reveals every ~1.5-2.5s (progress bar, node flow, branching chart)
- Faster voiceover (+16%), minimal scene pad (0.06s), loudnorm (-16 LUFS)
- Word-by-word yellow (#FFE600) active-word karaoke ASS captions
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

# Ensure WinGet ffmpeg/ffprobe are on PATH
WINGET_FFMPEG_BIN = Path(
    r"C:\Users\UshaKiranAlluri\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
)
if WINGET_FFMPEG_BIN.exists() and str(WINGET_FFMPEG_BIN) not in os.environ.get("PATH", ""):
    os.environ["PATH"] = str(WINGET_FFMPEG_BIN) + os.pathsep + os.environ.get("PATH", "")

from autopilot import tts
from autopilot.config import S

W, H = 1080, 1920
OUT = S.OUT_DIR / "2026-12-19_gmail-auto-sorter-v2-style_short"
WORK = OUT / "work_v2"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+16%"
PAD = 0.06

# Minimalist matte-black palette (matching reference video)
BG = (10, 10, 10)
CARD = (20, 20, 20)
BORDER_DIM = (52, 52, 52)
BORDER_FOCUS = (255, 255, 255)
WHITE = (255, 255, 255)
MUTED = (135, 135, 135)
DIM_TEXT = (110, 110, 110)
YELLOW = (255, 230, 0)
TRACK = (38, 38, 38)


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


def canvas(kicker="", headline_lines=()):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    if kicker:
        d.text((84, 210), kicker.upper(), font=fnt(28, bold=False), fill=MUTED)
    y = 264
    for line in headline_lines:
        d.text((84, y), line, font=fnt(78), fill=WHITE)
        y += 88
    return img, d


def row_card(d, y, left_label, right_label="", focused=False, h=148, icon="dot"):
    border = BORDER_FOCUS if focused else BORDER_DIM
    bw = 4 if focused else 2
    txt_col = WHITE if focused else (175, 175, 175)
    r_col = WHITE if focused else MUTED
    d.rounded_rectangle([84, y, W - 84, y + h], radius=24, fill=CARD, outline=border, width=bw)
    # Minimal thin-stroke geometric icon on left
    cx, cy = 148, y + h // 2
    ic_col = WHITE if focused else (120, 120, 120)
    if icon == "mail":
        d.rounded_rectangle([cx - 22, cy - 16, cx + 22, cy + 16], radius=5, outline=ic_col, width=3)
        d.line([(cx - 20, cy - 12), (cx, cy + 2), (cx + 20, cy - 12)], fill=ic_col, width=3)
    elif icon == "tag":
        d.polygon([(cx - 18, cy - 14), (cx + 6, cy - 14), (cx + 20, cy), (cx + 6, cy + 14), (cx - 18, cy + 14)], outline=ic_col, width=3)
    elif icon == "key":
        d.ellipse([cx - 20, cy - 12, cx + 2, cy + 10], outline=ic_col, width=3)
        d.line([(cx + 2, cy - 1), (cx + 22, cy - 1)], fill=ic_col, width=3)
        d.line([(cx + 16, cy - 1), (cx + 16, cy + 9)], fill=ic_col, width=3)
    elif icon == "clock":
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=ic_col, width=3)
        d.line([(cx, cy), (cx, cy - 11)], fill=ic_col, width=3)
        d.line([(cx, cy), (cx + 9, cy + 5)], fill=ic_col, width=3)
    else:
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=YELLOW if focused else ic_col)

    d.text((206, y + (h - 46) // 2 - 2), left_label, font=fnt(42), fill=txt_col)
    if right_label:
        rw = d.textlength(right_label, font=fnt(34, bold=False))
        d.text((W - 126 - rw, y + (h - 38) // 2), right_label, font=fnt(34, bold=False), fill=r_col)


def progress_bar(d, y, label, pct):
    d.text((84, y), label.upper(), font=fnt(24, bold=False), fill=MUTED)
    ptxt = f"{int(pct)}%"
    pw = d.textlength(ptxt, font=fnt(26))
    d.text((W - 84 - pw, y - 2), ptxt, font=fnt(26), fill=WHITE)
    bar_y = y + 46
    d.rounded_rectangle([84, bar_y, W - 84, bar_y + 18], radius=9, fill=TRACK)
    fill_w = max(18, int((W - 168) * pct / 100.0))
    d.rounded_rectangle([84, bar_y, 84 + fill_w, bar_y + 18], radius=9, fill=WHITE)


# ---------- Visual Beat Builders (progressive reveals) ----------

def beat_hook(path, state):
    # state: 0 -> row1 focus + 38%, 1 -> row2 focus + 81%
    img, d = canvas("NORMALLY", ["YOU WASTE", "HOURS ON"])
    row_card(d, 560, "NEWSLETTERS", "DAILY", focused=(state == 0), icon="mail")
    row_card(d, 742, "MISSED CLIENTS", "URGENT", focused=(state >= 1), icon="mail")
    pct = 38 if state == 0 else 81
    progress_bar(d, 1020, "INBOX CLUTTER BEFORE YOU READ", pct)
    img.save(path)


def beat_flow(path, state):
    # Node flow: GMAIL -> GEMINI AI -> LABELS
    img, d = canvas("THE FREE FIX", ["AI SORTS IT", "AUTOMATICALLY"])
    # Three stacked minimal nodes with connecting vertical lines
    nodes = [
        (560, "GMAIL INBOX", "Unread mail arrives", "mail"),
        (800, "GEMINI AI", "Free API reads context", "key"),
        (1040, "AUTO LABELS", "Urgent • Finance • Work", "tag"),
    ]
    for i, (ny, title, sub, icon) in enumerate(nodes):
        if i <= state:
            focused = i == state
            border = BORDER_FOCUS if focused else BORDER_DIM
            bw = 4 if focused else 2
            d.rounded_rectangle([84, ny, W - 84, ny + 152], radius=26, fill=CARD, outline=border, width=bw)
            d.text((138, ny + 34), title, font=fnt(40), fill=WHITE if focused else (190, 190, 190))
            d.text((138, ny + 88), sub, font=fnt(30, bold=False), fill=MUTED)
            # Small status badge on right
            badge = "FREE" if i == 1 else ("LIVE" if i == 2 else "INPUT")
            col = YELLOW if focused else MUTED
            tw = d.textlength(badge, font=fnt(24))
            d.text((W - 134 - tw, ny + 56), badge, font=fnt(24), fill=col)
            if i > 0:
                d.line([(W // 2, ny - 88), (W // 2, ny)], fill=WHITE if focused else BORDER_DIM, width=4)
                d.ellipse([W // 2 - 7, ny - 7, W // 2 + 7, ny + 7], fill=WHITE)
    img.save(path)


def beat_step1(path, state):
    img, d = canvas("STEP 1 OF 3", ["CREATE FOUR", "GMAIL LABELS"])
    labels = ["URGENT", "FINANCE", "WORK", "SUBSCRIPTIONS"]
    y = 540
    for i, lbl in enumerate(labels):
        if i <= state or state >= 2:
            row_card(d, y, lbl, "LABEL", focused=(i == min(state, 3)), h=128, icon="tag")
        y += 150
    img.save(path)


def beat_step2(path, state):
    img, d = canvas("STEP 2 OF 3", ["GRAB A FREE", "API KEY"])
    d.rounded_rectangle([84, 540, W - 84, 1130], radius=28, fill=CARD, outline=BORDER_FOCUS if state >= 1 else BORDER_DIM, width=3)
    d.rounded_rectangle([126, 586, W - 126, 656], radius=16, fill=(14, 14, 14), outline=BORDER_DIM, width=2)
    d.text((160, 606), "aistudio.google.com", font=mono(32), fill=WHITE)

    steps = [
        ("01", "Click  Get API key"),
        ("02", "Create key in new project"),
        ("03", "Copy key  •  No card needed"),
    ]
    sy = 720
    for i, (num, txt) in enumerate(steps):
        col = WHITE if i <= state else DIM_TEXT
        d.text((136, sy), num, font=mono(30), fill=YELLOW if i == state else col)
        d.text((210, sy - 4), txt, font=fnt(36, bold=(i == state)), fill=col)
        sy += 110

    if state >= 1:
        d.rounded_rectangle([136, 1020, W - 136, 1086], radius=16, fill=WHITE)
        txt = "₹0 / FREE TIER  •  COPIED"
        tw = d.textlength(txt, font=fnt(28))
        d.text(((W - tw) / 2, 1038), txt, font=fnt(28), fill=BG)
    img.save(path)


def beat_step3(path, state):
    img, d = canvas("STEP 3 OF 3", ["RUN IT ON", "AUTOPILOT"])
    d.rounded_rectangle([84, 540, W - 84, 880], radius=26, fill=CARD, outline=BORDER_FOCUS if state == 0 else BORDER_DIM, width=3)
    d.text((130, 582), "script.google.com  •  Code.gs", font=mono(28), fill=MUTED)
    code = [
        'const API_KEY = "YOUR_KEY";',
        'const LABELS = ["Urgent",',
        '  "Finance", "Work"];',
        'function sortInbox() { ... }',
    ]
    cy = 650
    for ln in code:
        d.text((130, cy), ln, font=mono(32), fill=WHITE if state == 0 else (160, 160, 160))
        cy += 50

    # Trigger card lights up on state 1
    row_card(d, 930, "HOURLY TRIGGER", "24/7 ON" if state >= 1 else "OFF", focused=(state >= 1), h=148, icon="clock")
    progress_bar(d, 1130, "MANUAL EMAIL WORK SAVED", 45 if state == 0 else 92)
    img.save(path)


def beat_outcomes(path, state):
    # Signature split diagram from the reference video!
    img, d = canvas("TWO OUTCOMES", [])
    cx = W // 2
    d.text((cx - 88, 286), "YOUR INBOX", font=fnt(26, bold=False), fill=MUTED)
    d.ellipse([cx - 14, 332, cx + 14, 360], fill=WHITE)

    # Branching curves to left & right cards
    d.line([(cx, 360), (cx, 402), (295, 428), (295, 480)], fill=WHITE if state >= 0 else BORDER_DIM, width=3)
    d.line([(cx, 360), (cx, 402), (W - 295, 428), (W - 295, 480)], fill=WHITE if state >= 1 else BORDER_DIM, width=3)

    # Left card: MANUAL
    left_focus = state == 0
    d.rounded_rectangle([84, 480, cx - 22, 1160], radius=26, fill=CARD,
                        outline=BORDER_FOCUS if left_focus else BORDER_DIM, width=4 if left_focus else 2)
    d.text((120, 526), "IF YOU", font=fnt(24, bold=False), fill=MUTED)
    d.text((120, 562), "SORT", font=fnt(58), fill=WHITE if left_focus else (175, 175, 175))
    d.text((120, 626), "MANUALLY", font=fnt(44), fill=WHITE if left_focus else (150, 150, 150))
    # Flat/declining minimal line
    d.line([(124, 830), (220, 860), (310, 900), (cx - 64, 960)], fill=(120, 120, 120), width=4)
    d.text((120, 1020), "Hours lost every", font=fnt(30, bold=False), fill=MUTED)
    d.text((120, 1060), "single week", font=fnt(30, bold=False), fill=MUTED)

    # Right card: AUTOPILOT
    right_focus = state >= 1
    d.rounded_rectangle([cx + 22, 480, W - 84, 1160], radius=26, fill=CARD,
                        outline=BORDER_FOCUS if right_focus else BORDER_DIM, width=4 if right_focus else 2)
    d.text((cx + 58, 526), "WITH", font=fnt(24, bold=False), fill=MUTED)
    d.text((cx + 58, 562), "AUTOPILOT", font=fnt(50), fill=WHITE if right_focus else (170, 170, 170))
    # Rising crisp white curve
    pts = [(cx + 62, 930), (cx + 170, 900), (cx + 275, 835), (W - 128, 725)]
    d.line(pts, fill=YELLOW if right_focus else (120, 120, 120), width=6)
    d.ellipse([W - 138, 715, W - 118, 735], fill=YELLOW if right_focus else MUTED)
    d.text((cx + 58, 1020), "Sorted 24/7 with", font=fnt(30, bold=False), fill=WHITE if right_focus else MUTED)
    d.text((cx + 58, 1060), "free Gemini AI", font=fnt(30, bold=False), fill=YELLOW if right_focus else MUTED)
    img.save(path)


def beat_cta(path, state):
    img, d = canvas("FULL SETUP", ["WATCH THE", "FULL TUTORIAL"])
    d.rounded_rectangle([84, 520, W - 84, 960], radius=28, fill=CARD, outline=BORDER_FOCUS, width=4)
    d.text((134, 574), "INSIDE THE 5:31 VIDEO", font=fnt(28), fill=YELLOW)
    items = [
        "All 6 setup steps from scratch",
        "Exact prompt to generate script",
        "Authorization & Trigger setup",
    ]
    y = 656
    for i, it in enumerate(items):
        d.ellipse([136, y + 12, 158, y + 34], fill=WHITE if i <= state else MUTED)
        d.text((186, y), it, font=fnt(36, bold=(i == state)), fill=WHITE if i <= state else MUTED)
        y += 88

    # High-contrast yellow CTA bar pointing directly down to Related Video link
    d.rounded_rectangle([84, 1040, W - 84, 1180], radius=70, fill=YELLOW)
    cta = "TAP RELATED VIDEO BELOW  ▼"
    tw = d.textlength(cta, font=fnt(40))
    d.text(((W - tw) / 2, 1086), cta, font=fnt(40), fill=BG)
    img.save(path)


# Script beats (short, crisp, high-energy)
BEATS = [
    {
        "narration": "Normally, you waste hours digging through newsletters and missing urgent emails.",
        "draw": beat_hook,
        "states": [0, 1],
    },
    {
        "narration": "Now imagine Gmail sending every unread email to free Gemini AI, and labeling it automatically.",
        "draw": beat_flow,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step one: create four clear labels. Urgent, Finance, Work, and Subscriptions.",
        "draw": beat_step1,
        "states": [0, 1, 2, 3],
    },
    {
        "narration": "Step two: grab a free Gemini API key from Google AI Studio. Zero card required.",
        "draw": beat_step2,
        "states": [0, 1],
    },
    {
        "narration": "Step three: paste the Apps Script template, add your key, and turn on an hourly trigger.",
        "draw": beat_step3,
        "states": [0, 1],
    },
    {
        "narration": "Two outcomes: keep sorting manually and lose hours, or run it on autopilot twenty-four seven.",
        "draw": beat_outcomes,
        "states": [0, 1],
    },
    {
        "narration": "Want the full six-step tutorial and prompt? Tap the related video below, and subscribe to AutoFlow AI!",
        "draw": beat_cta,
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
    """Word-by-word yellow active-word highlight captions (matching reference style)."""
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
        speech = max(0.4, sc["dur"] - PAD)
        groups = [words[i : i + chunk] for i in range(0, len(words), chunk)]
        # Weight time per word by character length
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
                        # Bright yellow #FFE600 (ASS BGR = &H0000E6FF&)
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

    print("1/4 synthesizing fast energetic voiceover (+16%)...")
    voices = []
    for i, b in enumerate(BEATS):
        wav = synth_voice(b["narration"], WORK / f"voice_{i:02d}.wav")
        voices.append((wav, tts.duration(wav) + PAD))

    print("2/4 rendering progressive matte-black motion-graphics sub-beats...")
    seg_clips = []
    timeline = []
    t0 = 0.0
    seg_idx = 0
    for i, (b, (wav, dur)) in enumerate(zip(BEATS, voices)):
        # Create a silent-free image stream showing each progressive state evenly across the beat
        states = b["states"]
        state_dur = dur / len(states)
        sub_files = []
        for s_i, st in enumerate(states):
            png = WORK / f"b{i:02d}_s{s_i:02d}.png"
            b["draw"](png, st)
            sub_mkv = WORK / f"sub_{seg_idx:02d}.mkv"
            # Crisp subtle push-in only on final state, clean crisp frames for diagram beats
            cmd = [
                "ffmpeg", "-y", "-loglevel", "error",
                "-loop", "1", "-framerate", "30", "-i", str(png),
                "-t", f"{state_dur:.3f}", "-r", "30",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                str(sub_mkv),
            ]
            subprocess.run(cmd, check=True)
            sub_files.append(sub_mkv)
            seg_idx += 1

        # Concat visual sub-beats and mux with this beat's voiceover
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

    print("3/4 burning word-by-word yellow captions + loudnorm (-16 LUFS)...")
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

    print("4/4 saving metadata & upload checklist...")
    title = "Stop Sorting Gmail Manually — Free Gemini AI Autopilot!"
    description = (
        "Stop digging through newsletters and missing urgent emails. Here's the exact 3-step free workflow "
        "using Gmail labels, a free Gemini API key, and Google Apps Script to auto-sort your inbox 24/7.\n\n"
        "Watch the full 5:31 step-by-step tutorial linked in the Related Video right below!\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#gmailautomation #geminiapi #googleappsscript #shorts #aiautomation"
    )
    tags = [
        "gmail automation", "gemini api", "google apps script", "auto sort gmail",
        "inbox zero", "free ai tools", "ai automation", "autoflow ai", "shorts",
    ]
    meta = {
        "title": title,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "short",
        "style": "matte-black-progressive-v2",
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}. [progressive-card]** {b['narration']}\n" for i, b in enumerate(BEATS)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (short v2 — matte-black progressive style)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files: video.mp4\n\n"
        f"IMPORTANT for driving views to your main video:\n"
        f"- In YouTube Studio, set 'Related video' to: 'Auto-Sort Your Gmail with Gemini and Apps Script'.\n"
        f"- Pin a comment: 'Tap the related video above for the full 5-min setup + exact script prompt!'\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} ({t0:.1f}s)")


if __name__ == "__main__":
    main()
