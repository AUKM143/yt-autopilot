"""Build the trained matte-black companion Short for Video #2:
'Auto-Save Gmail Attachments to Google Drive (100% Free, No Coding!)'

Follows SHORTS_STYLE_GUIDE.md + user's voice/avatar preferences:
- Voice: en-US-AndrewMultilingualNeural (+16%, PAD=0.06s, loudnorm -16 LUFS)
- Matte pure-black (#0A0A0A) canvas, uppercase kickers, bold left-aligned headlines
- Active-border focus swaps, node diagram, branching TWO OUTCOMES chart, progress bars
- Word-by-word bright yellow (#FFE600) karaoke captions
- Also exports video_with_pip.mp4 with the glowing audio-reactive presenter bubble
- Zero emoji glyphs (clean geometric shapes & standard text only)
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
from autopilot.pip_bubble import apply_pip_bubble

W, H = 1080, 1920
OUT = S.OUT_DIR / "2026-12-20_drive-attachments-v2-style_short"
WORK = OUT / "work_drive_short"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+16%"
PAD = 0.06

# Minimalist matte-black palette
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
    cx, cy = 148, y + h // 2
    ic_col = WHITE if focused else (120, 120, 120)
    if icon == "doc":
        d.rounded_rectangle([cx - 16, cy - 22, cx + 16, cy + 22], radius=4, outline=ic_col, width=3)
        d.line([(cx - 8, cy - 8), (cx + 8, cy - 8)], fill=ic_col, width=2)
        d.line([(cx - 8, cy + 2), (cx + 8, cy + 2)], fill=ic_col, width=2)
        d.line([(cx - 8, cy + 12), (cx + 4, cy + 12)], fill=ic_col, width=2)
    elif icon == "folder":
        d.rounded_rectangle([cx - 22, cy - 12, cx + 22, cy + 18], radius=4, outline=ic_col, width=3)
        d.line([(cx - 20, cy - 12), (cx - 12, cy - 20), (cx - 2, cy - 20), (cx + 4, cy - 12)], fill=ic_col, width=3)
    elif icon == "tag":
        d.polygon([(cx - 18, cy - 14), (cx + 6, cy - 14), (cx + 20, cy), (cx + 6, cy + 14), (cx - 18, cy + 14)], outline=ic_col, width=3)
    elif icon == "clock":
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], outline=ic_col, width=3)
        d.line([(cx, cy), (cx, cy - 11)], fill=ic_col, width=3)
        d.line([(cx, cy), (cx + 9, cy + 5)], fill=ic_col, width=3)
    else:
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=YELLOW if focused else ic_col)

    d.text((206, y + (h - 46) // 2 - 2), left_label, font=fnt(40), fill=txt_col)
    if right_label:
        rw = d.textlength(right_label, font=fnt(32, bold=False))
        d.text((W - 126 - rw, y + (h - 36) // 2), right_label, font=fnt(32, bold=False), fill=r_col)


def progress_bar(d, y, label, pct):
    d.text((84, y), label.upper(), font=fnt(24, bold=False), fill=MUTED)
    ptxt = f"{int(pct)}%"
    pw = d.textlength(ptxt, font=fnt(26))
    d.text((W - 84 - pw, y - 2), ptxt, font=fnt(26), fill=WHITE)
    bar_y = y + 46
    d.rounded_rectangle([84, bar_y, W - 84, bar_y + 18], radius=9, fill=TRACK)
    fill_w = max(18, int((W - 168) * pct / 100.0))
    d.rounded_rectangle([84, bar_y, 84 + fill_w, bar_y + 18], radius=9, fill=WHITE)


# ---------- Progressive Matte-Black Beats ----------

def beat_hook(path, state):
    img, d = canvas("NORMALLY", ["YOU DIG GMAIL", "FOR ONE FILE"])
    row_card(d, 560, "OLD INVOICES", "BURIED", focused=(state == 0), icon="doc")
    row_card(d, 742, "RECEIPTS & PDFS", "MISSING?", focused=(state >= 1), icon="doc")
    progress_bar(d, 1020, "TIME WASTED SEARCHING THREADS", 42 if state == 0 else 84)
    img.save(path)


def beat_flow(path, state):
    img, d = canvas("THE FREE FIX", ["AUTO-SAVE", "TO DRIVE"])
    nodes = [
        (560, "GMAIL INBOX", "New attachment arrives", "INPUT"),
        (800, "APPS SCRIPT", "Runs free inside Google", "FREE"),
        (1040, "GOOGLE DRIVE", "Saved neatly in one folder", "24/7"),
    ]
    for i, (ny, title, sub, badge) in enumerate(nodes):
        if i <= state:
            focused = i == state
            border = BORDER_FOCUS if focused else BORDER_DIM
            bw = 4 if focused else 2
            d.rounded_rectangle([84, ny, W - 84, ny + 152], radius=26, fill=CARD, outline=border, width=bw)
            d.text((138, ny + 34), title, font=fnt(40), fill=WHITE if focused else (190, 190, 190))
            d.text((138, ny + 88), sub, font=fnt(30, bold=False), fill=MUTED)
            tw = d.textlength(badge, font=fnt(24))
            d.text((W - 134 - tw, ny + 56), badge, font=fnt(24), fill=YELLOW if focused else MUTED)
            if i > 0:
                d.line([(W // 2, ny - 88), (W // 2, ny)], fill=WHITE if focused else BORDER_DIM, width=4)
                d.ellipse([W // 2 - 7, ny - 7, W // 2 + 7, ny + 7], fill=WHITE)
    img.save(path)


def beat_step1(path, state):
    img, d = canvas("STEP 1 OF 3", ["DRIVE FOLDER", "+ GMAIL LABEL"])
    row_card(d, 550, "Email Attachments", "FOLDER", focused=(state == 0), h=140, icon="folder")
    if state >= 0:
        d.rounded_rectangle([84, 720, W - 84, 850], radius=20, fill=(16, 16, 16), outline=BORDER_FOCUS if state == 1 else BORDER_DIM, width=3 if state == 1 else 2)
        d.text((124, 742), "COPY FOLDER ID FROM URL", font=fnt(22, bold=False), fill=MUTED)
        d.text((124, 782), ".../folders/", font=mono(30), fill=MUTED)
        lw = d.textlength(".../folders/", font=mono(30))
        d.text((124 + lw, 782), "1aB2cD3eF4gH", font=mono(30), fill=YELLOW if state == 1 else WHITE)
    if state >= 1:
        row_card(d, 895, "SavedToDrive", "NO DUPES", focused=(state >= 2), h=140, icon="tag")
    img.save(path)


def beat_step2(path, state):
    img, d = canvas("STEP 2 OF 3", ["PASTE THE", "FREE SCRIPT"])
    d.rounded_rectangle([84, 545, W - 84, 1085], radius=28, fill=CARD, outline=BORDER_FOCUS, width=3)
    d.text((130, 592), "script.google.com  •  Code.gs", font=mono(28), fill=MUTED)
    lines = [
        ('const FOLDER_ID = "YOUR_ID";', 0),
        ('const LABEL = "SavedToDrive";', 0),
        ("", -1),
        ("const q = 'has:attachment -label:'", 1),
        ("  + LABEL;", 1),
        ("folder.createFile(att);", 2),
        ("thread.addLabel(label);", 2),
    ]
    y = 668
    for ln, grp in lines:
        col = YELLOW if (grp == state and ln) else (WHITE if grp <= state else DIM_TEXT)
        d.text((130, y), ln, font=mono(30), fill=col)
        y += 54
    img.save(path)


def beat_step3(path, state):
    img, d = canvas("STEP 3 OF 3", ["PUT IT ON", "AUTOPILOT"])
    row_card(d, 560, "SIZE FILTER", "> 50 KB", focused=(state == 0), h=144, icon="doc")
    row_card(d, 738, "HOURLY TRIGGER", "24/7 ON" if state >= 1 else "OFF", focused=(state >= 1), h=144, icon="clock")
    progress_bar(d, 1000, "MANUAL DOWNLOADS ELIMINATED", 48 if state == 0 else 95)
    img.save(path)


def beat_outcomes(path, state):
    img, d = canvas("TWO OUTCOMES", [])
    cx = W // 2
    d.text((cx - 118, 286), "YOUR ATTACHMENTS", font=fnt(25, bold=False), fill=MUTED)
    d.ellipse([cx - 14, 332, cx + 14, 360], fill=WHITE)

    d.line([(cx, 360), (cx, 402), (295, 428), (295, 480)], fill=WHITE if state >= 0 else BORDER_DIM, width=3)
    d.line([(cx, 360), (cx, 402), (W - 295, 428), (W - 295, 480)], fill=WHITE if state >= 1 else BORDER_DIM, width=3)

    left_focus = state == 0
    d.rounded_rectangle([84, 480, cx - 22, 1160], radius=26, fill=CARD,
                        outline=BORDER_FOCUS if left_focus else BORDER_DIM, width=4 if left_focus else 2)
    d.text((120, 526), "MANUAL", font=fnt(24, bold=False), fill=MUTED)
    d.text((120, 562), "HUNT", font=fnt(58), fill=WHITE if left_focus else (175, 175, 175))
    d.text((120, 626), "OLD THREADS", font=fnt(40), fill=WHITE if left_focus else (150, 150, 150))
    d.line([(124, 830), (220, 860), (310, 905), (cx - 64, 965)], fill=(120, 120, 120), width=4)
    d.text((120, 1020), "Or pay $20+/mo", font=fnt(30, bold=False), fill=MUTED)
    d.text((120, 1060), "for Zapier / Make", font=fnt(30, bold=False), fill=MUTED)

    right_focus = state >= 1
    d.rounded_rectangle([cx + 22, 480, W - 84, 1160], radius=26, fill=CARD,
                        outline=BORDER_FOCUS if right_focus else BORDER_DIM, width=4 if right_focus else 2)
    d.text((cx + 58, 526), "WITH", font=fnt(24, bold=False), fill=MUTED)
    d.text((cx + 58, 562), "AUTOPILOT", font=fnt(50), fill=WHITE if right_focus else (170, 170, 170))
    pts = [(cx + 62, 930), (cx + 170, 895), (cx + 275, 830), (W - 128, 720)]
    d.line(pts, fill=YELLOW if right_focus else (120, 120, 120), width=6)
    d.ellipse([W - 138, 710, W - 118, 730], fill=YELLOW if right_focus else MUTED)
    d.text((cx + 58, 1020), "Saved 24/7 in Drive", font=fnt(30, bold=False), fill=WHITE if right_focus else MUTED)
    d.text((cx + 58, 1060), "100% Free forever", font=fnt(30, bold=False), fill=YELLOW if right_focus else MUTED)
    img.save(path)


def beat_cta(path, state):
    img, d = canvas("FULL WALKTHROUGH", ["WATCH THE", "FULL TUTORIAL"])
    d.rounded_rectangle([84, 520, W - 84, 960], radius=28, fill=CARD, outline=BORDER_FOCUS, width=4)
    d.text((134, 574), "INSIDE THE 7:00 VIDEO", font=fnt(28), fill=YELLOW)
    items = [
        "Copy-paste Apps Script code",
        "Skip junk logos + date prefixes",
        "Authorization & hourly trigger",
    ]
    y = 656
    for i, it in enumerate(items):
        d.ellipse([136, y + 12, 158, y + 34], fill=WHITE if i <= state else MUTED)
        d.text((186, y), it, font=fnt(36, bold=(i == state)), fill=WHITE if i <= state else MUTED)
        y += 88

    d.rounded_rectangle([84, 1040, W - 84, 1180], radius=70, fill=YELLOW)
    cta = "TAP RELATED VIDEO BELOW"
    tw = d.textlength(cta, font=fnt(40))
    d.text(((W - tw) / 2, 1086), cta, font=fnt(40), fill=BG)
    img.save(path)


BEATS = [
    {
        "narration": "Normally, you dig through hundreds of old Gmail threads just to find one invoice.",
        "draw": beat_hook,
        "states": [0, 1],
    },
    {
        "narration": "Now imagine every Gmail attachment saving straight into Google Drive automatically—for free.",
        "draw": beat_flow,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step one: create a Drive folder, copy its ID from the URL, and add a SavedToDrive Gmail label so nothing duplicates.",
        "draw": beat_step1,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step two: open script.google.com, paste the free Apps Script, drop in your folder ID and label name.",
        "draw": beat_step2,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step three: skip tiny signature icons, then set an hourly trigger so it runs twenty-four seven.",
        "draw": beat_step3,
        "states": [0, 1],
    },
    {
        "narration": "Two outcomes: keep hunting old emails or paying twenty dollars a month, or automate it free forever.",
        "draw": beat_outcomes,
        "states": [0, 1],
    },
    {
        "narration": "Want the full code, pro tips, and live setup? Tap the related video below, and subscribe to AutoFlow AI!",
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

    print("1/5 synthesizing Andrew voiceover (+16%, PAD=0.06s)...")
    voices = []
    for i, b in enumerate(BEATS):
        wav = synth_voice(b["narration"], WORK / f"voice_{i:02d}.wav")
        voices.append((wav, tts.duration(wav) + PAD))

    print("2/5 rendering matte-black progressive motion-graphics beats...")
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

    print("4/5 creating video_with_pip.mp4 (audio-reactive glowing presenter bubble)...")
    out_pip = OUT / "video_with_pip.mp4"
    apply_pip_bubble(out_mp4, out_pip)

    print("5/5 saving metadata, script & upload checklist...")
    title = "Auto-Save Gmail Attachments to Drive FREE (Full Setup Below!)"
    description = (
        "Stop digging through hundreds of old Gmail threads for one invoice or receipt! "
        "Here's the exact 3-step free workflow using Google Drive, a SavedToDrive label, "
        "and Google Apps Script to save every attachment automatically 24/7—zero paid tools.\n\n"
        "Watch the full 7:00 step-by-step tutorial linked in the Related Video right below!\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#gmailautomation #googledrive #googleappsscript #shorts #aiautomation"
    )
    tags = [
        "save gmail attachments to google drive", "gmail automation", "google apps script",
        "auto save email attachments", "google drive automation", "free ai tools",
        "autoflow ai", "shorts",
    ]
    meta = {
        "title": title,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "short",
        "voice": VOICE,
        "style": "matte-black-progressive-v2",
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}. [progressive-card]** {b['narration']}\n" for i, b in enumerate(BEATS)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (short — Video #2 companion)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files:\n- video.mp4 (clean matte-black)\n- video_with_pip.mp4 (with glowing presenter bubble)\n\n"
        f"IMPORTANT for driving views to Video #2:\n"
        f"- In YouTube Studio, set 'Related video' to: 'Auto-Save Gmail Attachments to Google Drive (100% Free, No Coding!)'.\n"
        f"- Pin a comment: 'Tap the Related video above for the full 7-min walkthrough + copy-paste script!'\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} & {out_pip} ({t0:.1f}s)")


if __name__ == "__main__":
    main()
