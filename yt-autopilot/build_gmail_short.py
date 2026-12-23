"""Build a cohesive, practical, on-brand 9:16 companion Short for the main Gmail Auto-Sorter video."""
import json
import os
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Ensure project imports work
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

# Ensure ffmpeg/ffprobe are on PATH if installed via WinGet
WINGET_FFMPEG_BIN = Path(
    r"C:\Users\UshaKiranAlluri\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
)
if WINGET_FFMPEG_BIN.exists() and str(WINGET_FFMPEG_BIN) not in os.environ.get("PATH", ""):
    os.environ["PATH"] = str(WINGET_FFMPEG_BIN) + os.pathsep + os.environ.get("PATH", "")

from autopilot import render, tts
from autopilot.config import S

W, H = 1080, 1920
OUT = S.OUT_DIR / "2026-12-19_auto-sort-your-gmail-inbox-with-free-gemini-ai-in-_short"
WORK = OUT / "work_practical"

# Brand palette matching channel logo, banner, and main thumbnail
BG = (11, 16, 32)
GRID = (26, 36, 62)
CARD_BG = (19, 27, 50)
CARD_BORDER = (52, 71, 118)
WHITE = (255, 255, 255)
SLATE = (186, 200, 224)
BLUE = (37, 99, 235)
VIOLET = (124, 58, 237)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
RED = (239, 68, 68)
AMBER = (245, 158, 11)
LIGHT_CARD = (245, 247, 252)
DARK_TEXT = (20, 28, 48)


def font(size, bold=True):
    candidates = (
        ["C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/segoeuib.ttf", "DejaVuSans-Bold.ttf"]
        if bold
        else ["C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/segoeui.ttf", "DejaVuSans.ttf"]
    )
    for f in candidates:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def mono(size):
    for f in ["C:/Windows/Fonts/consolab.ttf", "C:/Windows/Fonts/consola.ttf", "DejaVuSansMono.ttf"]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return font(size, bold=False)


def base_canvas():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # Subtle micro-grid
    step = 48
    for x in range(0, W, step):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, step):
        d.line([(0, y), (W, y)], fill=GRID, width=1)
    # Top brand header bar
    d.rounded_rectangle([70, 95, 390, 155], radius=30, fill=(22, 34, 68), outline=BLUE, width=2)
    d.text((108, 108), "AUTOFLOW ", font=font(30), fill=WHITE)
    w_af = d.textlength("AUTOFLOW ", font=font(30))
    d.text((108 + w_af, 108), "AI", font=font(30), fill=GOLD)
    return img, d


def pill(d, x, y, text, bg, fg=WHITE, size=32, pad_x=26, pad_y=12):
    f = font(size)
    tw = d.textlength(text, font=f)
    h = size + pad_y * 2
    d.rounded_rectangle([x, y, x + tw + pad_x * 2, y + h], radius=h // 2, fill=bg)
    d.text((x + pad_x, y + pad_y - 2), text, font=f, fill=fg)
    return x + tw + pad_x * 2


def draw_hook(path):
    img, d = base_canvas()
    pill(d, 70, 210, "100% FREE", GREEN, fg=DARK_TEXT, size=32)
    pill(d, 300, 210, "NO CODING", BLUE, fg=WHITE, size=32)

    d.text((70, 310), "STOP SORTING", font=font(78), fill=WHITE)
    d.text((70, 405), "GMAIL MANUALLY", font=font(78), fill=GOLD)
    d.text((70, 505), "Auto-label every email with Gemini AI", font=font(38, bold=False), fill=SLATE)

    # Simulated Gmail inbox card
    d.rounded_rectangle([70, 600, W - 70, 1210], radius=34, fill=LIGHT_CARD, outline=VIOLET, width=5)
    d.rounded_rectangle([70, 600, W - 70, 695], radius=34, fill=(228, 234, 246))
    d.rectangle([70, 660, W - 70, 695], fill=(228, 234, 246))
    d.text((115, 626), "Gmail  •  AI Sorted", font=font(38), fill=DARK_TEXT)
    pill(d, 720, 622, "24/7 ON", VIOLET, fg=WHITE, size=24, pad_x=20, pad_y=8)

    rows = [
        ("URGENT", RED, "Client contract needs sign-off today"),
        ("FINANCE", GREEN, "Invoice #4082 payment receipt"),
        ("WORK", BLUE, "Q4 roadmap review — action items"),
        ("NEWSLETTERS", AMBER, "Weekly AI tools roundup"),
    ]
    ry = 730
    for badge, color, subj in rows:
        d.rounded_rectangle([105, ry, W - 105, ry + 100], radius=18, fill=WHITE, outline=(214, 222, 238), width=2)
        bw = d.textlength(badge, font=font(26))
        d.rounded_rectangle([128, ry + 24, 168 + bw, ry + 76], radius=12, fill=color)
        d.text((148, ry + 34), badge, font=font(26), fill=WHITE if color != AMBER else DARK_TEXT)
        d.text((192 + bw, ry + 32), subj, font=font(27, bold=False), fill=DARK_TEXT)
        ry += 116

    img.save(path)
    return path


def draw_step1(path):
    img, d = base_canvas()
    pill(d, 70, 210, "STEP 1 OF 4", BLUE, fg=WHITE, size=32)
    d.text((70, 310), "Create Your", font=font(76), fill=WHITE)
    d.text((70, 400), "Gmail Labels", font=font(76), fill=GOLD)
    d.text((70, 500), "Pick 4–5 clear buckets for the AI", font=font(38, bold=False), fill=SLATE)

    d.rounded_rectangle([70, 600, W - 70, 1210], radius=34, fill=CARD_BG, outline=CARD_BORDER, width=4)
    d.text((120, 648), "Gmail Sidebar  →  Labels", font=font(40), fill=WHITE)
    d.rounded_rectangle([W - 210, 642, W - 115, 702], radius=14, fill=GREEN)
    d.text((W - 183, 648), "+", font=font(46), fill=DARK_TEXT)

    labels = [
        ("Urgent", RED, "Time-sensitive & client replies"),
        ("Finance", GREEN, "Receipts, invoices, bank alerts"),
        ("Work", BLUE, "Projects, meetings, team updates"),
        ("Subscriptions", AMBER, "Newsletters & promo digests"),
    ]
    y = 745
    for name, col, desc in labels:
        d.rounded_rectangle([115, y, W - 115, y + 98], radius=18, fill=(28, 39, 70), outline=CARD_BORDER, width=2)
        d.ellipse([148, y + 31, 184, y + 67], fill=col)
        d.text((210, y + 18), name, font=font(34), fill=WHITE)
        d.text((210, y + 58), desc, font=font(24, bold=False), fill=SLATE)
        y += 112

    img.save(path)
    return path


def draw_step2(path):
    img, d = base_canvas()
    pill(d, 70, 210, "STEP 2 OF 4", VIOLET, fg=WHITE, size=32)
    d.text((70, 310), "Grab a Free", font=font(76), fill=WHITE)
    d.text((70, 400), "Gemini API Key", font=font(76), fill=GOLD)
    d.text((70, 500), "No credit card required • Under 2 mins", font=font(36, bold=False), fill=SLATE)

    d.rounded_rectangle([70, 600, W - 70, 1210], radius=34, fill=CARD_BG, outline=VIOLET, width=4)
    # Browser bar
    d.rounded_rectangle([110, 645, W - 110, 710], radius=18, fill=(12, 18, 36), outline=CARD_BORDER, width=2)
    d.text((145, 661), "aistudio.google.com", font=mono(32), fill=(120, 190, 255))

    steps = [
        ("1", "Click  Get API Key"),
        ("2", "Select  Create API key in new project"),
        ("3", "Copy & keep your key private"),
    ]
    y = 770
    for num, txt in steps:
        d.ellipse([115, y, 180, y + 65], fill=BLUE)
        d.text((137, y + 12), num, font=font(36), fill=WHITE)
        d.text((210, y + 13), txt, font=font(36), fill=WHITE)
        y += 115

    # Highlight button mockup
    d.rounded_rectangle([140, 1105, W - 140, 1175], radius=18, fill=GREEN)
    btn_txt = "AIzaSy••••••••••••••••••  (Copied!)"
    tw = d.textlength(btn_txt, font=mono(28))
    d.text(((W - tw) / 2, 1125), btn_txt, font=mono(28), fill=DARK_TEXT)

    img.save(path)
    return path


def draw_step3(path):
    img, d = base_canvas()
    pill(d, 70, 210, "STEP 3 OF 4", BLUE, fg=WHITE, size=32)
    d.text((70, 310), "Paste Into", font=font(76), fill=WHITE)
    d.text((70, 400), "Apps Script", font=font(76), fill=GOLD)
    d.text((70, 500), "Runs inside your own Google account", font=font(36, bold=False), fill=SLATE)

    d.rounded_rectangle([70, 600, W - 70, 1210], radius=34, fill=(13, 19, 34), outline=BLUE, width=4)
    d.rounded_rectangle([70, 600, W - 70, 685], radius=34, fill=(24, 36, 66))
    d.rectangle([70, 650, W - 70, 685], fill=(24, 36, 66))
    d.text((115, 624), "script.google.com  •  Code.gs", font=mono(29), fill=SLATE)
    pill(d, W - 260, 616, "▶ RUN", GREEN, fg=DARK_TEXT, size=24, pad_x=22, pad_y=8)

    code_lines = [
        ("const API_KEY = ", '"YOUR_GEMINI_KEY";', GOLD),
        ("const LABELS = [", "", WHITE),
        ('  "Urgent", "Finance",', "", GREEN),
        ('  "Work", "Subscriptions"', "", GREEN),
        ("];", "", WHITE),
        ("", "", SLATE),
        ("// Reads unread mail & asks Gemini", "", (120, 145, 190)),
        ("function sortInbox() {", "", (120, 190, 255)),
        ("  // Applies exact label automatically", "", (120, 145, 190)),
        ("}", "", (120, 190, 255)),
    ]
    y = 735
    for left, right, col in code_lines:
        d.text((115, y), left, font=mono(31), fill=col if not right else WHITE)
        if right:
            lw = d.textlength(left, font=mono(31))
            d.text((115 + lw, y), right, font=mono(31), fill=col)
        y += 45

    img.save(path)
    return path


def draw_step4(path):
    img, d = base_canvas()
    pill(d, 70, 210, "STEP 4 OF 4", GREEN, fg=DARK_TEXT, size=32)
    d.text((70, 310), "Set a Timer", font=font(76), fill=WHITE)
    d.text((70, 400), "Runs 24/7", font=font(76), fill=GOLD)
    d.text((70, 500), "Even when your computer is turned off", font=font(36, bold=False), fill=SLATE)

    d.rounded_rectangle([70, 600, W - 70, 1210], radius=34, fill=CARD_BG, outline=GREEN, width=4)
    d.text((120, 650), "Apps Script  →  Triggers", font=font(40), fill=WHITE)

    fields = [
        ("Function to run", "sortInbox"),
        ("Event source", "Time-driven"),
        ("Interval", "Hour timer  →  Every hour"),
        ("Status", "ACTIVE  •  On Autopilot"),
    ]
    y = 745
    for k, v in fields:
        d.rounded_rectangle([115, y, W - 115, y + 98], radius=18, fill=(28, 39, 70), outline=CARD_BORDER, width=2)
        d.text((148, y + 14), k.upper(), font=font(21), fill=SLATE)
        d.text((148, y + 44), v, font=font(33), fill=GREEN if "ACTIVE" in v else WHITE)
        y += 112

    img.save(path)
    return path


def draw_cta(path):
    img, d = base_canvas()
    pill(d, 70, 220, "FULL WALKTHROUGH", GOLD, fg=DARK_TEXT, size=32)

    d.text((70, 330), "WATCH THE", font=font(80), fill=WHITE)
    d.text((70, 425), "FULL TUTORIAL", font=font(80), fill=GOLD)

    d.rounded_rectangle([70, 560, W - 70, 1020], radius=36, fill=CARD_BG, outline=VIOLET, width=5)
    d.text((125, 620), "Inside the 5:31 full video:", font=font(40), fill=WHITE)
    bullets = [
        "Complete 6-step setup from scratch",
        "Exact prompt to generate the script",
        "Authorization & Trigger walkthrough",
    ]
    y = 705
    for b in bullets:
        d.ellipse([130, y + 12, 158, y + 40], fill=GREEN)
        d.text((185, y), b, font=font(35, bold=False), fill=SLATE)
        y += 88

    # Big arrow pill pointing to Related Video link at bottom of Shorts player
    d.rounded_rectangle([95, 1090, W - 95, 1215], radius=62, fill=BLUE, outline=GOLD, width=4)
    cta = "TAP RELATED VIDEO BELOW  ▼"
    tw = d.textlength(cta, font=font(42))
    d.text(((W - tw) / 2, 1128), cta, font=font(42), fill=WHITE)

    img.save(path)
    return path


SCENES = [
    {
        "fn": draw_hook,
        "narration": "Stop sorting Gmail manually. Gemini AI can label every email for free—zero coding.",
        "on_screen_text": "",
    },
    {
        "fn": draw_step1,
        "narration": "First, create four labels in Gmail: Urgent, Finance, Work, and Subscriptions.",
        "on_screen_text": "",
    },
    {
        "fn": draw_step2,
        "narration": "Second, grab a free Gemini API key in Google AI Studio. No card needed.",
        "on_screen_text": "",
    },
    {
        "fn": draw_step3,
        "narration": "Third, open script.google.com, paste the template with your key and labels, and hit Run.",
        "on_screen_text": "",
    },
    {
        "fn": draw_step4,
        "narration": "Then set an hourly time-driven trigger so it sorts mail automatically 24/7.",
        "on_screen_text": "",
    },
    {
        "fn": draw_cta,
        "narration": "Want the full setup and exact prompt? Tap the related video below, and subscribe to AutoFlow AI!",
        "on_screen_text": "",
    },
]


def main():
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    print("1/4 synthesizing voiceover...")
    voices = []
    for i, sc in enumerate(SCENES):
        wav = tts.synth(sc["narration"], WORK / f"voice_{i:02d}.wav")
        voices.append((wav, tts.duration(wav) + S.PAD))

    print("2/4 rendering on-brand UI slides...")
    clips, timeline = [], []
    t0 = 0.0
    for i, (sc, (wav, dur)) in enumerate(zip(SCENES, voices)):
        png = sc["fn"](WORK / f"slide_{i:02d}.png")
        clips.append(render.scene_clip(i, ("image", png), dur, wav, W, H, WORK))
        timeline.append({"start": t0, "dur": dur, "narration": sc["narration"], "on_screen_text": ""})
        t0 += dur

    print("3/4 burning captions + assembling MP4...")
    render.write_ass(timeline, WORK / "cap.ass", W, H, "short")
    video = OUT / "video.mp4"
    render.assemble(clips, "cap.ass", video, WORK)

    print("4/4 updating script & upload metadata...")
    title = "Auto-Sort Gmail with FREE Gemini AI (Full Tutorial Below!)"
    description = (
        "Stop sorting Gmail manually! Here's the exact 4-step workflow using Gmail labels, a free Gemini API key, "
        "Google Apps Script, and a time-driven trigger to auto-label your inbox 24/7—with zero coding.\n\n"
        "Watch the full 5:31 step-by-step tutorial linked in the Related Video right below!\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#gmailautomation #geminiapi #googleappsscript #shorts #aiautomation"
    )
    tags = [
        "gmail automation",
        "gemini api",
        "google apps script",
        "auto sort gmail",
        "inbox zero",
        "free ai tools",
        "ai automation",
        "autoflow ai",
        "shorts",
    ]
    meta = {
        "title": title,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "short",
        "warnings": [],
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}. [ui-card]** {sc['narration']}\n" for i, sc in enumerate(SCENES)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (short)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files: video.mp4\n\n"
        f"IMPORTANT for driving views to your main video:\n"
        f"- In YouTube Studio, set 'Related video' to your full video: 'Auto-Sort Your Gmail with Gemini and Apps Script'.\n"
        f"- Pin a comment: 'Tap the related video above for the full 5-min step-by-step setup + prompt!'\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {video} ({t0:.1f}s)")


if __name__ == "__main__":
    main()
