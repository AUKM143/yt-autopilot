"""Build flagship 1080p tutorial Video #3 (Part 3 of Google Workspace Trilogy):
'Daily Summary Email from Google Sheets (100% Free, No Coding!)'

Best graphics & practical edits:
- Voice: en-US-AndrewMultilingualNeural (+4%, PAD=0.28s, loudnorm -17 LUFS)
- Act 1 Cold Open: Pain -> Red Slash -> Animated 3-Node Flow -> Paid vs Free -> Disclaimer
- Act 2 Branded Rounded-Window Walkthrough with line-by-line highlights & vector icons
- Act 3 Side-by-side Live Result Proof (Sheet -> Formatted 8:00 AM HTML Gmail Digest) + End Screen
- Zero emoji glyphs (100% crisp geometric shapes & supported text only)
- Auto-generates matching 1280x720 thumbnail.jpg + upload_checklist.txt with exact chapters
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
OUT = S.OUT_DIR / "2026-12-21_daily-summary-email-from-google-sheets_long"
WORK = OUT / "work_sheets"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+4%"
PAD = 0.28

# AutoFlow AI Signature Palette
BG = (11, 16, 32)
GRID = (23, 33, 58)
WIN_BG = (18, 25, 46)
WIN_BAR = (27, 38, 68)
BORDER = (56, 76, 122)
WHITE = (255, 255, 255)
SLATE = (184, 198, 224)
MUTED = (128, 145, 180)
BLUE = (37, 99, 235)
VIOLET = (124, 58, 237)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
RED = (239, 68, 68)
AMBER = (245, 158, 11)
LIGHT_WIN = (246, 248, 252)
DARK_TXT = (20, 28, 48)
MATTE = (10, 10, 10)
SHEET_GREEN = (15, 157, 88)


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


def fmt_ts(secs):
    s = max(0, int(secs))
    return f"{s // 60:02d}:{s % 60:02d}"


def backdrop():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for r, col in [(420, (16, 30, 68)), (320, (20, 38, 86))]:
        d.ellipse([-r // 2, -r // 2, r + 180, r + 120], fill=col)
    for r, col in [(420, (34, 20, 68)), (300, (44, 26, 86))]:
        d.ellipse([W - r - 100, H - r - 60, W + r // 2, H + r // 2], fill=col)
    step = 48
    for x in range(0, W, step):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, step):
        d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rounded_rectangle([54, 34, 290, 80], radius=23, fill=(18, 28, 56), outline=BLUE, width=2)
    d.text((80, 42), "AUTOFLOW ", font=fnt(24), fill=WHITE)
    w_af = d.textlength("AUTOFLOW ", font=fnt(24))
    d.text((80 + w_af, 42), "AI", font=fnt(24), fill=GOLD)
    return img, d


def pill(d, x, y, text, bg, fg=WHITE, size=24, px=22, py=10):
    f = fnt(size)
    tw = d.textlength(text, font=f)
    h = size + py * 2
    d.rounded_rectangle([x, y, x + tw + px * 2, y + h], radius=h // 2, fill=bg)
    d.text((x + px, y + py - 2), text, font=f, fill=fg)
    return x + tw + px * 2


def framed_window(d, url="docs.google.com/spreadsheets", badge="", dark=True, x1=120, y1=115, x2=1800, y2=965):
    d.rounded_rectangle([x1 + 12, y1 + 16, x2 + 12, y2 + 16], radius=28, fill=(5, 8, 18))
    body = WIN_BG if dark else LIGHT_WIN
    bar = WIN_BAR if dark else (228, 234, 246)
    border = BORDER if dark else (188, 200, 224)
    d.rounded_rectangle([x1, y1, x2, y2], radius=28, fill=body, outline=border, width=3)
    d.rounded_rectangle([x1, y1, x2, y1 + 66], radius=28, fill=bar)
    d.rectangle([x1, y1 + 38, x2, y1 + 66], fill=bar)
    for i, c in enumerate([(239, 68, 68), (250, 204, 21), (34, 197, 94)]):
        d.ellipse([x1 + 26 + i * 28, y1 + 23, x1 + 42 + i * 28, y1 + 39], fill=c)
    d.rounded_rectangle([x1 + 130, y1 + 14, x2 - 260, y1 + 52], radius=12, fill=(11, 16, 32) if dark else WHITE)
    d.text((x1 + 154, y1 + 20), url, font=mono(22), fill=(130, 190, 255) if dark else DARK_TXT)
    if badge:
        pill(d, x2 - 230, y1 + 14, badge, BLUE, WHITE, size=18, px=16, py=6)
    return (x1 + 48, y1 + 98, x2 - 48, y2 - 36)


def chapter_chip(d, step_text, label_text):
    end_x = pill(d, 315, 34, step_text, GOLD, DARK_TXT, size=20, px=18, py=9)
    d.text((end_x + 18, 41), label_text, font=fnt(24), fill=SLATE)


def progress_bar(d, x, y, w, pct, color=GREEN, label=""):
    if label:
        d.text((x, y - 34), label, font=fnt(22, bold=False), fill=SLATE)
        pt = f"{int(pct)}%"
        tw = d.textlength(pt, font=fnt(24))
        d.text((x + w - tw, y - 36), pt, font=fnt(24), fill=WHITE)
    d.rounded_rectangle([x, y, x + w, y + 20], radius=10, fill=(36, 48, 82))
    fw = max(20, int(w * pct / 100.0))
    d.rounded_rectangle([x, y, x + fw, y + 20], radius=10, fill=color)


def draw_check(d, cx, cy, r=18, bg=GREEN, fg=DARK_TXT):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    d.line([(cx - r // 2 + 1, cy), (cx - 2, cy + r // 2 - 2), (cx + r // 2 + 1, cy - r // 2 + 2)], fill=fg, width=4)


# ================= ACT 1: COLD OPEN =================

def s_cold_pain(path, st):
    img, d = backdrop()
    d.text((170, 145), "CHECKING SPREADSHEETS EVERY MORNING...", font=fnt(50), fill=WHITE)
    cx1, cy1, cx2, cy2 = framed_window(d, "docs.google.com/spreadsheets/daily-tracker", "MANUAL", dark=False, x1=170, y1=235, x2=1750, y2=880)

    # Mini spreadsheet table header
    cols = [("DATE", 190), ("TASK / ORDER", 540), ("OWNER", 250), ("AMOUNT", 220), ("STATUS", 230)]
    tx = cx1
    d.rectangle([cx1, cy1 + 10, cx2, cy1 + 68], fill=SHEET_GREEN)
    for label, cw in cols:
        d.text((tx + 18, cy1 + 24), label, font=fnt(24), fill=WHITE)
        tx += cw

    rows = [
        ("2026-12-21", "Website redesign invoice", "Priya", "Rs 24,500", "PAID"),
        ("2026-12-21", "Client onboarding call", "Rahul", "Rs 12,000", "PENDING"),
        ("2026-12-20", "Monthly ad spend", "Team", "Rs 8,400", "DONE"),
        ("2026-12-20", "Renew domain & SSL", "IT", "Rs 3,350", "PENDING"),
    ]
    ry = cy1 + 68
    for i, r in enumerate(rows):
        row_bg = WHITE if i % 2 == 0 else (238, 243, 250)
        d.rectangle([cx1, ry, cx2, ry + 84], fill=row_bg, outline=(214, 222, 236), width=1)
        tx = cx1
        for j, (val, (_, cw)) in enumerate(zip(r, cols)):
            col = RED if (j == 4 and val == "PENDING") else (GREEN if (j == 4 and val == "PAID") else DARK_TXT)
            d.text((tx + 18, ry + 27), val, font=fnt(25, bold=(j == 4)), fill=col)
            tx += cw
        ry += 84

    progress_bar(d, cx1, cy2 - 46, cx2 - cx1, 16 if st == 0 else 0, color=RED, label="MORNING CLARITY WITHOUT AUTOMATION")
    if st >= 1:
        d.line([(540, 770), (1380, 320)], fill=RED, width=18)
        d.rounded_rectangle([510, 760, 1410, 862], radius=51, fill=RED)
        txt = "STOP CHECKING SHEETS MANUALLY"
        tw = d.textlength(txt, font=fnt(42))
        d.text(((W - tw) / 2, 786), txt, font=fnt(42), fill=WHITE)
    img.save(path)


def s_cold_fix(path, st):
    img, d = backdrop()
    pill(d, 725, 115, "THE 100% FREE FIX", GREEN, DARK_TXT, size=26, px=28, py=12)
    title = "YOUR 8:00 AM DAILY BRIEFING"
    tw = d.textlength(title, font=fnt(64))
    d.text(((W - tw) / 2, 195), title, font=fnt(64), fill=WHITE)

    nodes = [
        (190, "GOOGLE SHEETS", "Tracks tasks, sales\n& expenses", SHEET_GREEN),
        (730, "APPS SCRIPT", "Summarizes totals\n& pending items", VIOLET),
        (1270, "GMAIL INBOX", "Clean HTML digest\nevery 8:00 AM", BLUE),
    ]
    for i, (nx, lbl, sub, col) in enumerate(nodes):
        if i <= st:
            d.rounded_rectangle([nx, 360, nx + 460, 700], radius=32, fill=WIN_BG, outline=col, width=5)
            d.rounded_rectangle([nx + 36, 400, nx + 290, 456], radius=16, fill=col)
            d.text((nx + 58, 412), lbl, font=fnt(25), fill=WHITE)
            d.text((nx + 38, 498), sub, font=fnt(40), fill=WHITE)
            if i > 0:
                px = nx - 80
                d.line([(px, 530), (nx, 530)], fill=GOLD, width=10)
                d.polygon([(nx - 18, 508), (nx + 4, 530), (nx - 18, 552)], fill=GOLD)

    progress_bar(d, 190, 820, 1540, 35 if st == 0 else (70 if st == 1 else 100), color=GREEN, label="AUTOMATED REPORTING READY")
    img.save(path)


def s_cold_price(path, st):
    img, d = backdrop()
    d.rounded_rectangle([240, 210, 880, 840], radius=36, fill=WIN_BG, outline=BORDER, width=4)
    d.text((310, 280), "REPORTING APPS", font=fnt(30), fill=MUTED)
    d.text((310, 355), "$25+", font=fnt(120), fill=SLATE)
    d.text((310, 500), "/ MONTH", font=fnt(42), fill=MUTED)
    d.text((310, 595), "Paid dashboards & connectors", font=fnt(30, bold=False), fill=SLATE)
    d.text((310, 650), "Zapier / Make / BI tools", font=fnt(30, bold=False), fill=SLATE)
    if st >= 1:
        d.line([(300, 720), (810, 330)], fill=RED, width=16)

    d.rounded_rectangle([1040, 210, 1680, 840], radius=36, fill=(18, 34, 46), outline=GREEN, width=6)
    pill(d, 1110, 270, "NO SUBSCRIPTION", GREEN, DARK_TXT, size=24, px=22, py=10)
    d.text((1110, 360), "Rs 0", font=fnt(132), fill=GOLD)
    d.text((1110, 520), "/ MONTH FOREVER", font=fnt(40), fill=WHITE)
    d.text((1110, 615), "Uses only Google Sheets + Gmail", font=fnt(30, bold=False), fill=SLATE)
    d.text((1110, 670), "Zero coding • 10-minute setup", font=fnt(30, bold=False), fill=GREEN)

    d.line([(880, 525), (1040, 525)], fill=GOLD, width=10)
    d.polygon([(1022, 505), (1044, 525), (1022, 545)], fill=GOLD)
    img.save(path)


def s_disclaimer(path, st):
    img = Image.new("RGB", (W, H), MATTE)
    d = ImageDraw.Draw(img)
    txt = "DISCLAIMER"
    tw = d.textlength(txt, font=fnt(56))
    d.text(((W - tw) / 2, 260), txt, font=fnt(56), fill=RED)
    lines = [
        "This walkthrough uses only official Google Workspace tools (Sheets, Apps Script, and Gmail).",
        "No paid third-party services, extensions, or API keys are required.",
        "Always review script permissions before authorizing access to your Google account.",
    ]
    y = 400
    for ln in lines:
        lw = d.textlength(ln, font=fnt(34, bold=False))
        d.text(((W - lw) / 2, y), ln, font=fnt(34, bold=False), fill=(195, 195, 195))
        y += 66
    img.save(path)


# ================= ACT 2: FRAMED WALKTHROUGH =================

def s_step1_sheet(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 1 OF 5", "Set Up Your Google Sheet Columns")
    cx1, cy1, cx2, cy2 = framed_window(d, "docs.google.com/spreadsheets  •  Daily Tracker", "SHEET", dark=False)
    d.text((cx1, cy1), "Keep Row 1 clean with 5 simple headers:", font=fnt(36), fill=DARK_TXT)

    cols = [("A: Date", 220), ("B: Item", 510), ("C: Category", 270), ("D: Amount", 250), ("E: Status", 280)]
    tx = cx1
    d.rectangle([cx1, cy1 + 78, cx2, cy1 + 142], fill=SHEET_GREEN)
    for lbl, cw in cols:
        d.text((tx + 18, cy1 + 94), lbl, font=fnt(26), fill=WHITE)
        tx += cw

    sample_rows = [
        ("2026-12-21", "Client retainer payment", "Sales", "24500", "DONE"),
        ("2026-12-21", "Send proposal to Acme", "Follow-up", "12000", "PENDING"),
        ("2026-12-21", "Cloud hosting invoice", "Expense", "4200", "DONE"),
        ("2026-12-21", "Approve Q1 design deck", "Project", "8500", "PENDING"),
    ]
    ry = cy1 + 142
    for i, r in enumerate(sample_rows):
        d.rectangle([cx1, ry, cx2, ry + 84], fill=WHITE if i % 2 == 0 else (238, 243, 250), outline=(214, 222, 236), width=1)
        tx = cx1
        for j, (val, (_, cw)) in enumerate(zip(r, cols)):
            col = AMBER if (j == 4 and val == "PENDING") else (SHEET_GREEN if (j == 4 and val == "DONE") else DARK_TXT)
            d.text((tx + 18, ry + 26), val, font=fnt(26, bold=(j in (3, 4))), fill=col)
            tx += cw
        ry += 84

    if st >= 1:
        d.rounded_rectangle([cx1, cy2 - 140, cx2, cy2 - 14], radius=20, fill=(18, 25, 46), outline=GOLD, width=4)
        d.text((cx1 + 36, cy2 - 116), "WHY CLEAN COLUMNS MATTER:", font=fnt(24), fill=GOLD)
        d.text((cx1 + 36, cy2 - 74), "Row 1 headers let Apps Script sum Column D (Amount) & flag every PENDING item automatically.", font=fnt(27, bold=False), fill=WHITE)
    img.save(path)


def s_step2_open_script(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 2 OF 5", "Open Apps Script Inside Your Sheet")
    cx1, cy1, cx2, cy2 = framed_window(d, "docs.google.com/spreadsheets  •  Extensions Menu", "MENU", dark=False)

    # Top Google Sheets menu bar mockup
    d.rounded_rectangle([cx1, cy1, cx2, cy1 + 74], radius=14, fill=WHITE, outline=(204, 214, 232), width=2)
    menus = ["File", "Edit", "View", "Insert", "Format", "Data", "Tools", "Extensions", "Help"]
    mx = cx1 + 30
    for m in menus:
        if m == "Extensions":
            d.rounded_rectangle([mx - 12, cy1 + 12, mx + d.textlength(m, font=fnt(28)) + 12, cy1 + 62], radius=10, fill=BLUE)
            d.text((mx, cy1 + 20), m, font=fnt(28), fill=WHITE)
            ext_x = mx - 12
        else:
            d.text((mx, cy1 + 20), m, font=fnt(28, bold=False), fill=DARK_TXT)
        mx += d.textlength(m, font=fnt(28)) + 44

    # Dropdown menu under Extensions
    d.rounded_rectangle([ext_x, cy1 + 76, ext_x + 360, cy1 + 260], radius=14, fill=WHITE, outline=BLUE, width=3)
    d.text((ext_x + 28, cy1 + 100), "Add-ons", font=fnt(28, bold=False), fill=MUTED)
    d.text((ext_x + 28, cy1 + 150), "Macros", font=fnt(28, bold=False), fill=MUTED)
    d.rounded_rectangle([ext_x + 12, cy1 + 196, ext_x + 348, cy1 + 248], radius=10, fill=(224, 242, 254))
    d.text((ext_x + 28, cy1 + 205), "Apps Script  ->", font=fnt(28), fill=BLUE)

    # Bottom step cards
    steps = [
        ("1", "Bound straight to this Sheet", "No Spreadsheet ID needed!"),
        ("2", "Rename to Daily Sheet Digest", "Easy to find in your projects"),
        ("3", "Delete the default empty code", "Start with a clean Code.gs"),
    ]
    sx = cx1
    sw = (cx2 - cx1 - 60) // 3
    for i, (n, h, sub) in enumerate(steps):
        hi = i <= st
        d.rounded_rectangle([sx, cy1 + 330, sx + sw, cy1 + 590], radius=24, fill=(18, 25, 46), outline=GOLD if i == st else BORDER, width=4 if i == st else 2)
        d.ellipse([sx + 32, cy1 + 366, sx + 94, cy1 + 428], fill=BLUE if hi else (46, 60, 96))
        d.text((sx + 54, cy1 + 377), n, font=fnt(34), fill=WHITE)
        d.text((sx + 32, cy1 + 458), h, font=fnt(30), fill=WHITE)
        d.text((sx + 32, cy1 + 516), sub, font=fnt(24, bold=False), fill=SLATE)
        sx += sw + 30
    img.save(path)


def s_step3_code(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 3 OF 5", "Paste the Daily Summary Email Script")
    cx1, cy1, cx2, cy2 = framed_window(d, "script.google.com  •  Daily Sheet Digest (Code.gs)", "CODE", dark=True)
    code = [
        ('const RECIPIENT = "you@gmail.com";', 0, GOLD),
        ('const SHEET_NAME = "Sheet1";', 0, GOLD),
        ("", -1, SLATE),
        ("function sendDailySummary() {", 1, (120, 195, 255)),
        ("  const sheet = SpreadsheetApp.getActive().getSheetByName(SHEET_NAME);", 1, WHITE),
        ("  const rows = sheet.getDataRange().getValues().slice(1);", 1, WHITE),
        ("  let total = 0, pending = [];", 2, GREEN),
        ("  rows.forEach(r => {", 2, WHITE),
        ("    total += Number(r[3]) || 0;", 2, GREEN),
        ('    if (String(r[4]).toUpperCase() === "PENDING") pending.push(r[1]);', 2, GOLD),
        ("  });", 2, WHITE),
        ('  const html = `<h2>Daily Summary</h2><p><b>Total:</b> Rs ${total}</p>`', 3, (120, 195, 255)),
        ('             + `<p><b>Pending (${pending.length}):</b> ${pending.join(", ")}</p>`;', 3, (120, 195, 255)),
        ('  MailApp.sendEmail({ to: RECIPIENT, subject: "8 AM Daily Digest", htmlBody: html });', 3, GREEN),
        ("}", 1, (120, 195, 255)),
    ]
    y = cy1 + 8
    for ln, grp, col in code:
        hl = grp == st
        if hl and ln:
            d.rounded_rectangle([cx1 - 12, y - 3, cx2 + 12, y + 34], radius=8, fill=(32, 48, 86))
        d.text((cx1 + 6, y), ln, font=mono(24), fill=col if (hl or st >= 4 or grp == -1) else (162, 176, 206))
        y += 37

    notes = [
        "Set your email address and exact tab name at the top",
        "Reads every row below Row 1 headers automatically",
        "Calculates total amount (Col D) & collects every PENDING item (Col E)",
        "Builds a clean HTML summary and emails it via Gmail!",
    ]
    note = notes[min(st, len(notes) - 1)]
    d.rounded_rectangle([cx1, cy2 - 58, cx2, cy2 - 2], radius=14, fill=BLUE)
    tw = d.textlength(note, font=fnt(25))
    d.text((cx1 + (cx2 - cx1 - tw) / 2, cy2 - 44), note, font=fnt(25), fill=WHITE)
    img.save(path)


def s_step3_protip(path, st):
    img, d = backdrop()
    chapter_chip(d, "PRO TIP", "3 Upgrades That Make Your Digest Even Better")
    cx1, cy1, cx2, cy2 = framed_window(d, "Daily Sheet Digest  •  Optional Power Upgrades", "PRO TIP", dark=True)

    d.text((cx1, cy1 + 10), "Turn a simple email into a clean executive briefing:", font=fnt(38), fill=WHITE)
    cards = [
        ("MULTIPLE PEOPLE", "Send to your team or manager\nby comma-separating emails:\n\"you@gmail.com, boss@co.com\"", BLUE),
        ("SKIP EMPTY DAYS", "Only send an email when\npending.length > 0 so your\ninbox stays quiet on off-days.", VIOLET),
        ("HTML TABLE FORMAT", "Wrap rows inside styled\n<table> tags for crisp mobile\n& desktop readability.", GREEN),
    ]
    x = cx1
    cw = (cx2 - cx1 - 60) // 3
    for i, (h, sub, c) in enumerate(cards):
        hi = i <= st
        d.rounded_rectangle([x, cy1 + 110, x + cw, cy1 + 480], radius=24, fill=(24, 34, 62), outline=c if hi else BORDER, width=4 if hi else 2)
        d.rounded_rectangle([x + 30, cy1 + 148, x + cw - 30, cy1 + 200], radius=12, fill=c if hi else (42, 56, 92))
        d.text((x + 50, cy1 + 160), h, font=fnt(24), fill=DARK_TXT if (hi and c == GREEN) else WHITE)
        d.text((x + 34, cy1 + 245), sub, font=fnt(28, bold=False), fill=WHITE if hi else MUTED)
        x += cw + 30

    d.rounded_rectangle([cx1, cy2 - 120, cx2, cy2 - 18], radius=18, fill=(13, 19, 34), outline=GOLD, width=3)
    d.text((cx1 + 36, cy2 - 86), "Bonus: Add Sheet links inside htmlBody so one tap opens the exact spreadsheet!", font=fnt(28), fill=GOLD)
    img.save(path)


def s_step4_authorize(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 4 OF 5", "Test & Grant One-Time Google Permissions")
    cx1, cy1, cx2, cy2 = framed_window(d, "accounts.google.com  •  Authorization", "AUTH", dark=False)
    d.text((cx1, cy1 + 10), "Verify your first summary email arrives in 5 seconds:", font=fnt(36), fill=DARK_TXT)

    boxes = [
        ("1", "Click Save  ->  Run sendDailySummary()", "Runs one immediate test email to your inbox"),
        ("2", "Click Review permissions & choose account", "Standard Google security prompt for personal scripts"),
        ("3", "Advanced  ->  Go to Daily Sheet Digest", "Safe — you own and control this private script"),
        ("4", "Click Allow & check your Gmail inbox", "Your formatted summary email arrives instantly!"),
    ]
    y = cy1 + 92
    for i, (n, t, s) in enumerate(boxes):
        hi = i == st
        d.rounded_rectangle([cx1, y, cx2, y + 116], radius=18, fill=WHITE, outline=BLUE if hi else (205, 215, 234), width=5 if hi else 2)
        if i < st:
            draw_check(d, cx1 + 58, y + 58, r=30, bg=GREEN, fg=DARK_TXT)
        else:
            d.ellipse([cx1 + 28, y + 28, cx1 + 88, y + 88], fill=BLUE)
            d.text((cx1 + 48, y + 40), n, font=fnt(32), fill=WHITE)
        d.text((cx1 + 116, y + 20), t, font=fnt(32), fill=DARK_TXT)
        d.text((cx1 + 116, y + 66), s, font=fnt(24, bold=False), fill=(85, 100, 130))
        y += 138
    img.save(path)


def s_step5_trigger(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 5 OF 5", "Schedule Your 8:00 AM Daily Trigger")
    cx1, cy1, cx2, cy2 = framed_window(d, "script.google.com  •  Triggers", "8 AM DAILY", dark=True)
    d.text((cx1, cy1 + 10), "Clock Icon (Left Sidebar)  ->  + Add Trigger", font=fnt(40), fill=WHITE)

    rows = [
        ("Choose which function to run", "sendDailySummary"),
        ("Select event source", "Time-driven"),
        ("Select type of time based trigger", "Day timer"),
        ("Select time of day", "8am to 9am  (sends automatically every morning!)"),
    ]
    y = cy1 + 104
    for i, (k, v) in enumerate(rows):
        hi = i <= st
        d.rounded_rectangle([cx1, y, cx2, y + 108], radius=18, fill=(24, 34, 62),
                            outline=GREEN if (i == 3 and st >= 1) else (BLUE if hi else BORDER), width=4 if hi else 2)
        d.text((cx1 + 32, y + 16), k.upper(), font=fnt(20), fill=MUTED)
        d.text((cx1 + 32, y + 48), v, font=fnt(34), fill=GREEN if (i == 3 and st >= 1) else WHITE)
        y += 130

    d.rounded_rectangle([cx2 - 310, cy2 - 68, cx2, cy2 - 8], radius=30, fill=GREEN)
    d.text((cx2 - 252, cy2 - 54), "SAVE TRIGGER", font=fnt(26), fill=DARK_TXT)
    img.save(path)


# ================= ACT 3: LIVE RESULT & TRILOGY BRIDGE =================

def s_live_proof(path, st):
    img, d = backdrop()
    chapter_chip(d, "LIVE RESULT", "From Spreadsheet to Clean 8:00 AM Inbox Briefing")

    # Left: Google Sheet summary
    d.rounded_rectangle([96, 155, 860, 920], radius=28, fill=WIN_BG, outline=SHEET_GREEN, width=4)
    d.text((140, 198), "Daily Tracker (Sheet)", font=fnt(36), fill=WHITE)
    pill(d, 635, 194, "UPDATED", SHEET_GREEN, WHITE, size=20)
    kpis = [("Total Rows Logged", "4 entries today"), ("Total Amount (Col D)", "Rs 49,200"), ("Pending Items (Col E)", "2 action items")]
    ky = 295
    for k, v in kpis:
        d.rounded_rectangle([136, ky, 820, ky + 150], radius=20, fill=(24, 36, 66), outline=BORDER, width=2)
        d.text((170, ky + 32), k.upper(), font=fnt(22), fill=MUTED)
        d.text((170, ky + 76), v, font=fnt(40), fill=WHITE)
        ky += 186

    # Animated gold arrow
    d.line([(860, 540), (960, 540)], fill=GOLD, width=14)
    d.polygon([(942, 514), (972, 540), (942, 566)], fill=GOLD)

    # Right: Formatted Gmail Daily Digest preview
    d.rounded_rectangle([972, 155, 1824, 920], radius=28, fill=LIGHT_WIN, outline=BLUE, width=5)
    d.text((1018, 195), "8 AM Daily Digest", font=fnt(38), fill=DARK_TXT)
    pill(d, 1590, 194, "GMAIL 8:00", BLUE, WHITE, size=20)
    d.text((1018, 252), "From: Google Apps Script  •  To: you@gmail.com", font=fnt(22, bold=False), fill=(90, 106, 136))

    # KPI tiles inside the email
    d.rounded_rectangle([1018, 310, 1380, 465], radius=18, fill=WHITE, outline=(210, 220, 238), width=2)
    d.text((1050, 336), "TOTAL AMOUNT", font=fnt(20), fill=MUTED)
    d.text((1050, 378), "Rs 49,200", font=fnt(46), fill=SHEET_GREEN)

    d.rounded_rectangle([1408, 310, 1778, 465], radius=18, fill=WHITE, outline=(210, 220, 238), width=2)
    d.text((1440, 336), "PENDING", font=fnt(20), fill=MUTED)
    d.text((1440, 378), "2 items", font=fnt(46), fill=AMBER)

    # Pending items list inside email
    d.rounded_rectangle([1018, 500, 1778, 860], radius=20, fill=WHITE, outline=(210, 220, 238), width=2)
    d.text((1052, 532), "Action Items Waiting Today:", font=fnt(28), fill=DARK_TXT)
    items = ["Send proposal to Acme  (Rs 12,000)", "Approve Q1 design deck  (Rs 8,500)"]
    iy = 602
    for it in items:
        draw_check(d, 1072, iy + 20, r=16, bg=GOLD, fg=DARK_TXT)
        d.text((1110, iy + 2), it, font=fnt(28, bold=False), fill=DARK_TXT)
        iy += 76
    d.rounded_rectangle([1052, 764, 1410, 824], radius=16, fill=BLUE)
    d.text((1092, 778), "Open Google Sheet  ->", font=fnt(24), fill=WHITE)
    img.save(path)


def s_outro_trilogy(path, st):
    img, d = backdrop()
    title = "COMPLETE YOUR FREE WORKSPACE TRILOGY"
    tw = d.textlength(title, font=fnt(54))
    d.text(((W - tw) / 2, 125), title, font=fnt(54), fill=WHITE)

    cards = [
        (160, "PART 1  •  GMAIL", "Auto-Sort Gmail with FREE Gemini AI", "Labels every email automatically", BLUE),
        (1000, "PART 2  •  DRIVE", "Auto-Save Gmail Attachments to Drive", "Saves every PDF & invoice 24/7", VIOLET),
    ]
    for x, kicker, head, sub, col in cards:
        d.rounded_rectangle([x, 255, x + 760, 735], radius=32, fill=WIN_BG, outline=col, width=5)
        pill(d, x + 44, 305, kicker, col, WHITE, size=22, px=22, py=10)
        d.text((x + 44, 405), head, font=fnt(36), fill=WHITE)
        d.text((x + 44, 476), sub, font=fnt(28, bold=False), fill=SLATE)
        d.rounded_rectangle([x + 44, 590, x + 310, 660], radius=35, fill=GOLD)
        d.text((x + 86, 609), "AutoFlow AI", font=fnt(26), fill=DARK_TXT)

    d.rounded_rectangle([430, 815, 1490, 925], radius=55, fill=GREEN)
    cta = "LIKE  •  COMMENT YOUR NEXT AUTOMATION  •  SUBSCRIBE"
    cw = d.textlength(cta, font=fnt(30))
    d.text(((W - cw) / 2, 852), cta, font=fnt(30), fill=DARK_TXT)
    img.save(path)


SCENES = [
    {
        "chapter": "Intro: Why Manual Sheet Checking Wastes Mornings",
        "draw": s_cold_pain,
        "states": [0, 1],
        "narration": (
            "Every morning, millions of us open the exact same Google Sheet just to check yesterday's numbers, "
            "spot pending tasks, or see what changed overnight. What if instead of opening spreadsheets manually, "
            "Google emailed you a clean, ready-to-read morning briefing at eight AM sharp—automatically?"
        ),
    },
    {
        "chapter": None,
        "draw": s_cold_fix,
        "states": [0, 1, 2],
        "narration": (
            "And you do not need any paid software, dashboards, or Zapier subscriptions to do it. "
            "We connect Google Sheets, Google Apps Script, and Gmail directly inside your own Google account. "
            "It summarizes your totals, lists every pending item, and drops it right in your inbox every single morning."
        ),
    },
    {
        "chapter": None,
        "draw": s_cold_price,
        "states": [0, 1],
        "narration": (
            "Reporting tools and automation platforms easily cost twenty-five dollars or more per month. "
            "With this built-in Google workflow, your cost is zero forever—and you can set it up in under ten minutes "
            "even with zero coding experience."
        ),
    },
    {
        "chapter": None,
        "draw": s_disclaimer,
        "states": [0],
        "narration": (
            "Quick note: this tutorial uses only official Google Workspace tools. Always review permissions "
            "before authorizing any script inside your Google account."
        ),
    },
    {
        "chapter": "Step 1: Set Up Clean Google Sheet Columns",
        "draw": s_step1_sheet,
        "states": [0, 1],
        "narration": (
            "Step one is setting up clean headers in row one of your Google Sheet. "
            "In this example, we have five simple columns: Date in column A, Item in column B, Category in column C, "
            "Amount in column D, and Status in column E. Keeping your Amount values as plain numbers and using clear statuses "
            "like DONE and PENDING lets our script calculate totals accurately and flag every item that still needs attention."
        ),
    },
    {
        "chapter": "Step 2: Open Apps Script Inside Your Sheet",
        "draw": s_step2_open_script,
        "states": [0, 1, 2],
        "narration": (
            "Step two is opening Google Apps Script directly from your spreadsheet. Click Extensions in the top menu bar, "
            "then choose Apps Script. Opening it from inside your Sheet binds the script directly to that spreadsheet, "
            "so you do not even have to copy a Spreadsheet ID. Click the title at the top and rename it to Daily Sheet Digest, "
            "then delete the tiny empty starter function so your editor is completely clean."
        ),
    },
    {
        "chapter": "Step 3: Paste & Understand the Summary Script",
        "draw": s_step3_code,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step three is pasting our lightweight daily summary script. At the top, enter your email address for RECIPIENT "
            "and confirm SHEET_NAME matches the exact tab name at the bottom of your spreadsheet. "
            "Inside sendDailySummary, the script reads every row below row one using getDataRange and slice one. "
            "It loops through your rows, adds up every number in column D, and collects every row marked PENDING in column E. "
            "Finally, it wraps those results into a clean HTML message and emails it straight to your inbox using MailApp.sendEmail."
        ),
    },
    {
        "chapter": "Pro Tip: Team Emails, Quiet Days & HTML Tables",
        "draw": s_step3_protip,
        "states": [0, 1, 2],
        "narration": (
            "Here are three quick upgrades to make your morning digest even sharper. "
            "First, you can send it to multiple teammates or your manager simply by comma-separating their email addresses inside RECIPIENT. "
            "Second, wrap the sendEmail line in an if check so it stays quiet on days with zero pending items. "
            "And third, include a direct link back to your Google Sheet inside the HTML body so one tap takes you straight to the source data."
        ),
    },
    {
        "chapter": "Step 4: Run First Test & Authorize Access",
        "draw": s_step4_authorize,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step four is saving your script and running one manual test. Click Save, then click Run to execute sendDailySummary right now. "
            "Google will ask for one-time permission to read your Sheet and send email from your Gmail account. "
            "Click Review permissions, choose your account, select Advanced, click Go to Daily Sheet Digest, and hit Allow. "
            "Switch over to Gmail and refresh—you will see your very first automated daily briefing waiting at the top of your inbox."
        ),
    },
    {
        "chapter": "Step 5: Schedule Your 8:00 AM Daily Trigger",
        "draw": s_step5_trigger,
        "states": [0, 1],
        "narration": (
            "Step five is putting it on complete autopilot. Click the clock icon labeled Triggers on the left sidebar of Apps Script, "
            "then click Add Trigger in the bottom right. Select sendDailySummary as your function, set the event source to Time-driven, "
            "choose Day timer, and pick eight AM to nine AM. Click Save. "
            "Every single morning from now on, Google's cloud runs this script and emails your briefing even when your computer is completely off."
        ),
    },
    {
        "chapter": "Live Result: Your 8:00 AM Briefing in Gmail",
        "draw": s_live_proof,
        "states": [0],
        "narration": (
            "And here is what your morning looks like now. Instead of opening tabs and adding columns yourself, "
            "your spreadsheet updates automatically flow into a clean Gmail briefing showing your total amount, "
            "how many items are pending, and the exact action items waiting today—with one button to open the full Sheet."
        ),
    },
    {
        "chapter": None,
        "draw": s_outro_trilogy,
        "states": [0],
        "narration": (
            "That completes our three-part free Google Workspace automation trilogy! "
            "If you missed part one where we auto-sorted Gmail with free Gemini AI, or part two where we auto-saved every Gmail attachment "
            "straight to Google Drive, click either video on screen right now. Subscribe to AutoFlow AI and comment which workflow you want next!"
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


def build_thumbnail(out_jpg):
    """High-contrast spotless 1280x720 thumbnail with zero emoji glyphs."""
    TW, TH = 1280, 720
    img = Image.new("RGB", (TW, TH), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, TW, 36):
        d.line([(x, 0), (x, TH)], fill=(22, 32, 56), width=1)
    for y in range(0, TH, 36):
        d.line([(0, y), (TW, y)], fill=(22, 32, 56), width=1)

    pill(d, 56, 48, "100% FREE", GREEN, DARK_TXT, size=24, px=22, py=10)
    pill(d, 250, 48, "8 AM DAILY", BLUE, WHITE, size=24, px=22, py=10)

    d.text((56, 140), "AUTO-EMAIL", font=fnt(86), fill=WHITE)
    d.text((56, 238), "GOOGLE", font=fnt(100), fill=GOLD)
    d.text((56, 346), "SHEETS", font=fnt(100), fill=GOLD)

    d.rounded_rectangle([56, 486, 565, 560], radius=16, fill=VIOLET)
    d.text((88, 504), "FREE APPS SCRIPT", font=fnt(34), fill=WHITE)
    d.text((56, 610), "Runs 24/7   •   Rs 0 / Month", font=fnt(28), fill=GREEN)

    # Right side visual card: Sheet -> 8 AM Digest Email
    d.rounded_rectangle([676, 92, 1222, 626], radius=30, fill=WIN_BG, outline=SHEET_GREEN, width=5)
    d.text((718, 134), "8 AM Daily Digest", font=fnt(34), fill=WHITE)
    pill(d, 1058, 133, "AUTO", GREEN, DARK_TXT, size=20, px=16, py=7)

    # Two KPI mini cards
    d.rounded_rectangle([718, 212, 938, 355], radius=18, fill=LIGHT_WIN)
    d.text((742, 236), "TOTAL", font=fnt(20), fill=MUTED)
    d.text((742, 274), "Rs 49K", font=fnt(44), fill=SHEET_GREEN)

    d.rounded_rectangle([960, 212, 1180, 355], radius=18, fill=LIGHT_WIN)
    d.text((984, 236), "PENDING", font=fnt(20), fill=MUTED)
    d.text((984, 274), "2 Tasks", font=fnt(42), fill=AMBER)

    # Digest preview rows
    d.rounded_rectangle([718, 382, 1180, 540], radius=18, fill=LIGHT_WIN)
    pill(d, 742, 408, "ACTION", RED, WHITE, size=18, px=14, py=6)
    d.text((868, 412), "Proposal to Acme", font=fnt(26), fill=DARK_TXT)
    pill(d, 742, 468, "READY", BLUE, WHITE, size=18, px=14, py=6)
    d.text((868, 472), "Q1 design review", font=fnt(26), fill=DARK_TXT)

    d.rounded_rectangle([740, 576, 1160, 646], radius=35, fill=GOLD)
    txt = "EVERY MORNING!"
    tw = d.textlength(txt, font=fnt(30))
    d.text((740 + (420 - tw) / 2, 592), txt, font=fnt(30), fill=DARK_TXT)
    img.save(out_jpg, quality=93)


def main():
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    print("1/4 synthesizing Andrew voiceover (+4%, PAD=0.28s)...")
    voices = []
    for i, sc in enumerate(SCENES):
        wav = synth_voice(sc["narration"], WORK / f"voice_{i:02d}.wav")
        voices.append((wav, tts.duration(wav) + PAD))

    print("2/4 rendering 1080p framed walkthrough scenes...")
    clips = []
    chapters = []
    t0 = 0.0
    sub_idx = 0
    for i, (sc, (wav, dur)) in enumerate(zip(SCENES, voices)):
        if sc["chapter"]:
            chapters.append((t0, sc["chapter"]))
        states = sc["states"]
        st_dur = dur / len(states)
        sub_files = []
        for s_i, st in enumerate(states):
            png = WORK / f"s{i:02d}_b{s_i:02d}.png"
            sc["draw"](png, st)
            sub_mkv = WORK / f"sub_{sub_idx:03d}.mkv"
            subprocess.run(
                [
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-loop", "1", "-framerate", "30", "-i", str(png),
                    "-t", f"{st_dur:.3f}", "-r", "30",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                    str(sub_mkv),
                ],
                check=True,
            )
            sub_files.append(sub_mkv)
            sub_idx += 1

        sub_list = WORK / f"sublist_{i:02d}.txt"
        sub_list.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in sub_files))
        sc_mkv = WORK / f"scene_{i:02d}.mkv"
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
                str(sc_mkv),
            ],
            check=True,
        )
        clips.append(sc_mkv)
        t0 += dur

    print(f"3/4 assembling final 1080p MP4 ({t0:.1f}s) with loudnorm (-17 LUFS)...")
    concat_list = WORK / "list.txt"
    concat_list.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in clips))
    out_mp4 = OUT / "video.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", "list.txt",
            "-af", "loudnorm=I=-17:TP=-1:LRA=11",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(out_mp4.resolve()),
        ],
        cwd=WORK,
        check=True,
    )

    print("4/4 generating thumbnail + exact chapters + upload checklist...")
    build_thumbnail(OUT / "thumbnail.jpg")
    chap_lines = "\n".join(f"{fmt_ts(t)} {name}" for t, name in chapters)
    title = "Send Yourself a Daily Summary Email from Google Sheets FREE!"
    description = (
        "Stop opening spreadsheets every morning just to check totals and pending tasks! "
        "Learn how to automatically send yourself a clean 8:00 AM daily summary email straight from Google Sheets "
        "using free Google Apps Script—zero paid tools, zero coding required.\n\n"
        f"Chapters:\n{chap_lines}\n\n"
        "Useful links:\n"
        "- Google Sheets: https://sheets.google.com\n"
        "- Google Apps Script: https://script.google.com\n\n"
        "Part 3 of our Free Google Workspace Automation Trilogy:\n"
        "- Part 1: Auto-Sort Gmail with Gemini AI & Apps Script\n"
        "- Part 2: Auto-Save Gmail Attachments to Google Drive FREE\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#googlesheets #googleappsscript #gmailautomation #productivity #aiautomation"
    )
    tags = [
        "google sheets daily email summary",
        "send email from google sheets automatically",
        "google apps script tutorial",
        "daily digest email google sheets",
        "google workspace automation",
        "free productivity tools",
        "no coding automation",
        "autoflow ai",
    ]
    meta = {
        "title": title,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "long",
        "voice": VOICE,
        "style": "framed-1080p-tutorial-v3",
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}.** {sc['narration']}\n" for i, sc in enumerate(SCENES)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (long — Video #3, Part 3 of Google Workspace Trilogy)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files: video.mp4, thumbnail.jpg\n\n"
        f"End Screen (last 20s):\n"
        f"- Link Part 1 (Gmail Auto-Sorter) + Part 2 (Drive Attachment Saver)\n\n"
        f"Pinned comment:\n"
        f"What number or status would you love emailed to you every morning at 8 AM — sales totals, pending tasks, expenses, or leads?\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} ({t0:.1f}s / {t0/60:.2f} min)")


if __name__ == "__main__":
    main()

