"""Build a ~5-minute 1080p framed tutorial video:
'Auto-Save Gmail Attachments to Google Drive (100% Free, No Coding!)'

Follows LONG_VIDEO_STYLE_GUIDE.md:
- Act 1 (0:00–0:32): Motion-graphics cold open (Pain -> Free Fix -> $0/mo -> Disclaimer)
- Act 2: Branded rounded window frame floating over AutoFlow AI micro-grid backdrop
- Act 3: Live result proof + Two Outcomes comparison + next-video bridge
- Calm teaching pace (+4%, PAD=0.30s), loudnorm (-17 LUFS), real auto-computed chapter timestamps
- Auto-generates matching 1280x720 thumbnail.jpg + upload_checklist.txt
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

W, H = 1920, 1080
OUT = S.OUT_DIR / "2026-12-19_auto-save-gmail-attachments-to-drive_long"
WORK = OUT / "work_long"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+4%"
PAD = 0.30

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
LIGHT_WIN = (246, 248, 252)
DARK_TXT = (20, 28, 48)
MATTE = (10, 10, 10)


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
    """Signature AutoFlow AI dark-navy micro-grid backdrop with subtle blue/violet corner glows."""
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # Soft corner accent tints (subtle radial rings)
    for r, col in [(420, (16, 30, 68)), (320, (20, 38, 86))]:
        d.ellipse([-r // 2, -r // 2, r + 180, r + 120], fill=col)
    for r, col in [(420, (34, 20, 68)), (300, (44, 26, 86))]:
        d.ellipse([W - r - 100, H - r - 60, W + r // 2, H + r // 2], fill=col)
    # Micro-grid
    step = 48
    for x in range(0, W, step):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, step):
        d.line([(0, y), (W, y)], fill=GRID, width=1)
    # Subtle brand pill in top-left corner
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


def framed_window(d, url="script.google.com", title_badge="", dark=True, x1=120, y1=115, x2=1800, y2=965):
    """Draw a sleek rounded browser/app window with soft shadow floating over the backdrop."""
    # Soft drop shadow
    d.rounded_rectangle([x1 + 12, y1 + 16, x2 + 12, y2 + 16], radius=28, fill=(5, 8, 18))
    body = WIN_BG if dark else LIGHT_WIN
    bar = WIN_BAR if dark else (228, 234, 246)
    border = BORDER if dark else (188, 200, 224)
    d.rounded_rectangle([x1, y1, x2, y2], radius=28, fill=body, outline=border, width=3)
    # Top chrome bar
    d.rounded_rectangle([x1, y1, x2, y1 + 66], radius=28, fill=bar)
    d.rectangle([x1, y1 + 38, x2, y1 + 66], fill=bar)
    # Traffic dots
    for i, c in enumerate([(239, 68, 68), (250, 204, 21), (34, 197, 94)]):
        d.ellipse([x1 + 26 + i * 28, y1 + 23, x1 + 42 + i * 28, y1 + 39], fill=c)
    # Address pill
    d.rounded_rectangle([x1 + 130, y1 + 14, x2 - 260, y1 + 52], radius=12, fill=(11, 16, 32) if dark else WHITE)
    d.text((x1 + 154, y1 + 20), url, font=mono(22), fill=(130, 190, 255) if dark else DARK_TXT)
    if title_badge:
        pill(d, x2 - 230, y1 + 14, title_badge, BLUE, WHITE, size=18, px=16, py=6)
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


# ================= ACT 1: COLD OPEN (0:00–0:32) =================

def s_cold_pain(path, st):
    img, d = backdrop()
    d.text((170, 145), "SEARCHING GMAIL FOR ONE RECEIPT...", font=fnt(52), fill=WHITE)
    cx1, cy1, cx2, cy2 = framed_window(d, "mail.google.com/search?q=invoice", "CLUTTER", dark=True, x1=170, y1=235, x2=1750, y2=880)
    rows = [
        ("Fwd: Updated invoice PDF?", "4 months ago • Buried"),
        ("Monthly billing statement", "7 months ago • Missing file?"),
        ("Receipt #8821 attached", "1 year ago • 42 replies deep"),
        ("Tax document — urgent", "Found after 12 minutes"),
    ]
    ry = cy1 + 16
    for i, (sub, meta) in enumerate(rows):
        d.rounded_rectangle([cx1, ry, cx2, ry + 88], radius=16, fill=(24, 34, 62), outline=(66, 86, 134), width=2)
        d.text((cx1 + 30, ry + 24), sub, font=fnt(30), fill=WHITE)
        mw = d.textlength(meta, font=fnt(24, bold=False))
        d.text((cx2 - 30 - mw, ry + 28), meta, font=fnt(24, bold=False), fill=SLATE)
        ry += 108

    progress_bar(d, cx1, cy2 - 48, cx2 - cx1, 14 if st == 0 else 0, color=RED, label="TIME SAVED")
    if st >= 1:
        # Big diagonal red slash + bold pill banner (exact cold-open trick!)
        d.line([(560, 770), (1360, 320)], fill=RED, width=18)
        d.rounded_rectangle([540, 760, 1380, 860], radius=50, fill=RED)
        txt = "×  ATTACHMENTS LOST IN EMAIL"
        tw = d.textlength(txt, font=fnt(44))
        d.text(((W - tw) / 2, 785), txt, font=fnt(44), fill=WHITE)
    img.save(path)


def s_cold_fix(path, st):
    img, d = backdrop()
    pill(d, 740, 115, "THE 100% FREE FIX", GREEN, DARK_TXT, size=26, px=28, py=12)
    title = "AUTO-SAVE EVERY ATTACHMENT"
    tw = d.textlength(title, font=fnt(64))
    d.text(((W - tw) / 2, 195), title, font=fnt(64), fill=WHITE)

    # Three connected rounded node cards (like reference hook_3x3)
    nodes = [
        (190, "GMAIL", "New attachment\narrives", BLUE, "mail"),
        (730, "APPS SCRIPT", "Runs automatically\ninside Google", VIOLET, "code"),
        (1270, "GOOGLE DRIVE", "Saved neatly\nin one folder", GREEN, "drive"),
    ]
    for i, (nx, lbl, sub, col, _) in enumerate(nodes):
        if i <= st:
            d.rounded_rectangle([nx, 360, nx + 460, 700], radius=32, fill=WIN_BG, outline=col, width=5)
            d.rounded_rectangle([nx + 36, 400, nx + 240, 456], radius=16, fill=col)
            d.text((nx + 60, 412), lbl, font=fnt(28), fill=DARK_TXT if col == GREEN else WHITE)
            d.text((nx + 38, 495), sub, font=fnt(42), fill=WHITE)
            if i > 0:
                px = nx - 80
                d.line([(px, 530), (nx, 530)], fill=GOLD, width=10)
                d.polygon([(nx - 18, 508), (nx + 4, 530), (nx - 18, 552)], fill=GOLD)

    progress_bar(d, 190, 820, 1540, 35 if st == 0 else (72 if st == 1 else 100), color=GREEN, label="AUTOMATION SETUP COMPLETE")
    img.save(path)


def s_cold_price(path, st):
    img, d = backdrop()
    # Side-by-side price comparison (like reference "$0 / MONTH")
    # Left: Paid automation tools
    d.rounded_rectangle([240, 210, 880, 840], radius=36, fill=WIN_BG, outline=BORDER, width=4)
    d.text((310, 280), "PAID TOOLS", font=fnt(30), fill=MUTED)
    d.text((310, 355), "$20+", font=fnt(120), fill=SLATE)
    d.text((310, 500), "/ MONTH", font=fnt(42), fill=MUTED)
    d.text((310, 595), "Task limits • Card required", font=fnt(30, bold=False), fill=SLATE)
    d.text((310, 650), "Zapier / Make paid tiers", font=fnt(30, bold=False), fill=SLATE)
    if st >= 1:
        d.line([(300, 720), (810, 330)], fill=RED, width=16)

    # Right: Free Google Apps Script
    d.rounded_rectangle([1040, 210, 1680, 840], radius=36, fill=(18, 34, 46), outline=GREEN, width=6)
    pill(d, 1110, 270, "NO SUBSCRIPTION", GREEN, DARK_TXT, size=24, px=22, py=10)
    d.text((1110, 360), "₹0", font=fnt(140), fill=GOLD)
    d.text((1110, 520), "/ MONTH FOREVER", font=fnt(40), fill=WHITE)
    d.text((1110, 615), "Runs inside your Google account", font=fnt(30, bold=False), fill=SLATE)
    d.text((1110, 670), "No coding • Set up in 10 mins", font=fnt(30, bold=False), fill=GREEN)

    # Bottom connector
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
        "This tutorial uses official Google Workspace tools (Gmail, Google Drive, and Apps Script).",
        "No third-party paid apps, hacks, or unofficial APIs are required.",
        "Always review script permissions before authorizing access to your Google account.",
    ]
    y = 400
    for ln in lines:
        lw = d.textlength(ln, font=fnt(34, bold=False))
        d.text(((W - lw) / 2, y), ln, font=fnt(34, bold=False), fill=(195, 195, 195))
        y += 66
    img.save(path)


# ================= ACT 2: FRAMED WALKTHROUGH =================

def s_step1_drive(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 1 OF 6", "Create Your Google Drive Folder")
    cx1, cy1, cx2, cy2 = framed_window(d, "drive.google.com/drive/folders/1aB2cD3eF4gH5iJ6kL7mN8oP", "DRIVE", dark=False)
    d.text((cx1, cy1), "My Drive  >  Email Attachments", font=fnt(40), fill=DARK_TXT)

    # Left button "+ New"
    d.rounded_rectangle([cx1, cy1 + 80, cx1 + 260, cy1 + 160], radius=40, fill=BLUE if st == 0 else (210, 222, 244))
    d.text((cx1 + 56, cy1 + 98), "+  New Folder", font=fnt(30), fill=WHITE if st == 0 else DARK_TXT)

    # Folder card
    d.rounded_rectangle([cx1 + 310, cy1 + 80, cx2, cy1 + 260], radius=24, fill=WHITE, outline=BLUE, width=4)
    d.text((cx1 + 355, cy1 + 115), "Email Attachments", font=fnt(42), fill=DARK_TXT)
    d.text((cx1 + 355, cy1 + 185), "All Gmail receipts, PDFs & invoices land here automatically", font=fnt(28, bold=False), fill=(90, 106, 136))

    # Highlight Folder ID extraction box
    if st >= 1:
        d.rounded_rectangle([cx1, cy1 + 320, cx2, cy1 + 540], radius=26, fill=(18, 25, 46), outline=GOLD, width=5)
        d.text((cx1 + 42, cy1 + 358), "COPY THE FOLDER ID FROM YOUR BROWSER URL BAR:", font=fnt(26), fill=GOLD)
        d.text((cx1 + 42, cy1 + 422), "drive.google.com/drive/folders/", font=mono(34), fill=SLATE)
        lw = d.textlength("drive.google.com/drive/folders/", font=mono(34))
        d.rounded_rectangle([cx1 + 38 + lw, cy1 + 412, cx1 + 56 + lw + d.textlength("1aB2cD3eF4gH5iJ6kL7mN8oP", font=mono(34)), cy1 + 474], radius=10, fill=GOLD)
        d.text((cx1 + 46 + lw, cy1 + 422), "1aB2cD3eF4gH5iJ6kL7mN8oP", font=mono(34), fill=DARK_TXT)
        d.text((cx1 + 42, cy1 + 490), "Paste this exact ID into the script in Step 4!", font=fnt(24, bold=False), fill=GREEN)
    img.save(path)


def s_step2_label(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 2 OF 6", "Prevent Duplicate Files with a Gmail Label")
    cx1, cy1, cx2, cy2 = framed_window(d, "mail.google.com/#settings/labels", "GMAIL", dark=False)
    d.text((cx1, cy1), "Create a tracking label in Gmail", font=fnt(42), fill=DARK_TXT)

    # Sidebar mockup
    d.rounded_rectangle([cx1, cy1 + 86, cx1 + 520, cy2 - 30], radius=24, fill=WHITE, outline=(204, 214, 232), width=3)
    d.text((cx1 + 36, cy1 + 122), "Labels", font=fnt(34), fill=DARK_TXT)
    d.rounded_rectangle([cx1 + 418, cy1 + 112, cx1 + 484, cy1 + 174], radius=14, fill=GREEN)
    d.text((cx1 + 436, cy1 + 118), "+", font=fnt(44), fill=DARK_TXT)

    items = [("Inbox", (120, 134, 160)), ("Starred", (120, 134, 160)), ("Sent", (120, 134, 160))]
    y = cy1 + 210
    for name, c in items:
        d.text((cx1 + 44, y), f"•  {name}", font=fnt(30, bold=False), fill=c)
        y += 66
    # New label highlighted
    d.rounded_rectangle([cx1 + 28, y - 6, cx1 + 492, y + 66], radius=14, fill=(224, 242, 254), outline=BLUE, width=3)
    d.text((cx1 + 48, y + 10), "✓  SavedToDrive", font=fnt(32), fill=BLUE)

    # Right explanation box
    d.rounded_rectangle([cx1 + 570, cy1 + 86, cx2, cy2 - 30], radius=24, fill=(18, 25, 46), outline=GREEN if st >= 1 else BORDER, width=4)
    d.text((cx1 + 616, cy1 + 132), "WHY THIS MATTERS:", font=fnt(28), fill=GOLD)
    pts = [
        "1. Script scans only emails WITHOUT this label",
        "2. Downloads every attachment to Google Drive",
        "3. Applies 'SavedToDrive' right after saving",
        "4. Result: zero duplicate copies, ever!",
    ]
    py = cy1 + 206
    for i, p in enumerate(pts):
        col = WHITE if i <= st + 1 else MUTED
        d.text((cx1 + 616, py), p, font=fnt(32, bold=(i == 3 and st >= 1)), fill=GREEN if (i == 3 and st >= 1) else col)
        py += 86
    img.save(path)


def s_step3_apps_script(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 3 OF 6", "Create a New Google Apps Script Project")
    cx1, cy1, cx2, cy2 = framed_window(d, "script.google.com/home", "SCRIPT", dark=True)
    steps = [
        ("1", "Open  script.google.com", "Sign in with the same Google account as Gmail & Drive"),
        ("2", "Click  + New project", "Top-left corner of the Apps Script dashboard"),
        ("3", "Rename to  Gmail Attachment Saver", "Click 'Untitled project' at the top so you recognize it later"),
        ("4", "Delete the default code", "Select all (Ctrl+A) and clear the editor window"),
    ]
    y = cy1 + 24
    for i, (num, title, sub) in enumerate(steps):
        focused = (i == st) or (st >= 2 and i >= 2)
        d.rounded_rectangle([cx1, y, cx2, y + 126], radius=20, fill=(26, 36, 66), outline=GOLD if focused else BORDER, width=4 if focused else 2)
        d.ellipse([cx1 + 30, y + 32, cx1 + 92, y + 94], fill=BLUE if focused else (46, 60, 96))
        d.text((cx1 + 51, y + 43), num, font=fnt(34), fill=WHITE)
        d.text((cx1 + 124, y + 24), title, font=fnt(36), fill=WHITE)
        d.text((cx1 + 124, y + 74), sub, font=fnt(25, bold=False), fill=SLATE)
        y += 150
    img.save(path)


def s_step4_code(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 4 OF 6", "Paste the Free Apps Script Code")
    cx1, cy1, cx2, cy2 = framed_window(d, "script.google.com  •  Code.gs", "CODE", dark=True)
    code_lines = [
        ('const FOLDER_ID = "PASTE_YOUR_FOLDER_ID_HERE";', 0, GOLD),
        ('const LABEL_NAME = "SavedToDrive";', 0, GOLD),
        ("", -1, SLATE),
        ("function saveAttachmentsToDrive() {", 1, (120, 195, 255)),
        ("  const folder = DriveApp.getFolderById(FOLDER_ID);", 1, WHITE),
        ("  const label = GmailApp.getUserLabelByName(LABEL_NAME);", 1, WHITE),
        ('  const query = "has:attachment -label:" + LABEL_NAME;', 2, GREEN),
        ("  const threads = GmailApp.search(query, 0, 20);", 2, WHITE),
        ("", -1, SLATE),
        ("  threads.forEach(t => {", 3, (120, 195, 255)),
        ("    t.getMessages().forEach(m => {", 3, WHITE),
        ("      m.getAttachments().forEach(att => {", 3, WHITE),
        ("        folder.createFile(att);", 3, GREEN),
        ("      });", 3, WHITE),
        ("    });", 3, WHITE),
        ("    t.addLabel(label);", 3, GOLD),
        ("  });", 3, (120, 195, 255)),
        ("}", 1, (120, 195, 255)),
    ]
    y = cy1 + 8
    for ln, grp, col in code_lines:
        is_hl = (grp == st)
        if is_hl and ln:
            d.rounded_rectangle([cx1 - 12, y - 3, cx2 + 12, y + 36], radius=8, fill=(32, 48, 86))
        d.text((cx1 + 8, y), ln, font=mono(26), fill=col if (is_hl or st >= 4 or grp == -1) else (160, 174, 205))
        y += 33

    notes = [
        "Highlight: Paste your Drive Folder ID & exact Label Name",
        "Connects to your Google Drive folder and Gmail label",
        "Smart search: grabs ONLY emails with attachments not yet saved",
        "Saves every file to Drive & marks the thread SavedToDrive!",
    ]
    note = notes[min(st, len(notes) - 1)]
    d.rounded_rectangle([cx1, cy2 - 58, cx2, cy2 - 2], radius=14, fill=BLUE)
    tw = d.textlength(note, font=fnt(25))
    d.text((cx1 + (cx2 - cx1 - tw) / 2, cy2 - 44), note, font=fnt(25), fill=WHITE)
    img.save(path)


def s_step4_protip(path, st):
    img, d = backdrop()
    chapter_chip(d, "PRO TIP", "Skip Tiny Email Logos & Keep Only Useful Files")
    cx1, cy1, cx2, cy2 = framed_window(d, "script.google.com  •  Smart Filter Upgrade", "PRO TIP", dark=True)

    d.text((cx1, cy1 + 10), "Stop junk email signature icons from filling your Drive:", font=fnt(36), fill=WHITE)
    d.rounded_rectangle([cx1, cy1 + 90, cx2, cy1 + 310], radius=22, fill=(13, 19, 34), outline=GREEN, width=4)
    d.text((cx1 + 36, cy1 + 126), "// Inside m.getAttachments().forEach(att => { ... })", font=mono(28), fill=MUTED)
    d.text((cx1 + 36, cy1 + 182), "if (att.getSize() > 50000) {   // skip icons < 50 KB", font=mono(31), fill=GOLD)
    d.text((cx1 + 36, cy1 + 236), '  const name = m.getDate().toISOString().slice(0,10) + "_" + att.getName();', font=mono(26), fill=GREEN)

    cards = [
        ("SIZE FILTER", "Skips tiny social icons & footer logos (< 50 KB)", BLUE),
        ("DATE PREFIX", "Auto-names files: 2026-12-19_Invoice.pdf", VIOLET),
        ("PDF ONLY?", "Add: has:attachment filename:pdf to your query", GREEN),
    ]
    x = cx1
    cw = (cx2 - cx1 - 60) // 3
    for i, (h, s, c) in enumerate(cards):
        d.rounded_rectangle([x, cy1 + 365, x + cw, cy1 + 610], radius=22, fill=(24, 34, 62), outline=c if i <= st else BORDER, width=4 if i <= st else 2)
        d.text((x + 30, cy1 + 408), h, font=fnt(28), fill=c)
        d.text((x + 30, cy1 + 468), s, font=fnt(25, bold=False), fill=WHITE)
        x += cw + 30
    img.save(path)


def s_step5_authorize(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 5 OF 6", "Run First Test & Authorize Access")
    cx1, cy1, cx2, cy2 = framed_window(d, "accounts.google.com  •  Permissions", "AUTH", dark=False)
    d.text((cx1, cy1 + 10), "One-time permission prompt (normal for personal scripts)", font=fnt(36), fill=DARK_TXT)

    boxes = [
        ("1", "Click  Save (disc icon)  →  Run ▶", "Executes saveAttachmentsToDrive() on your mailbox"),
        ("2", "Click  Review permissions", "Select your Google account"),
        ("3", "Click  Advanced  →  Go to Gmail Attachment Saver", "Shown only because this is your own private script"),
        ("4", "Click  Allow", "Grants access only to your Gmail & Drive — nobody else"),
    ]
    y = cy1 + 92
    for i, (n, t, s) in enumerate(boxes):
        hi = i == st or (st >= 2 and i == 2)
        d.rounded_rectangle([cx1, y, cx2, y + 116], radius=18, fill=WHITE, outline=BLUE if hi else (205, 215, 234), width=5 if hi else 2)
        d.ellipse([cx1 + 28, y + 26, cx1 + 88, y + 86], fill=GREEN if i < st else BLUE)
        d.text((cx1 + 48, y + 38), "✓" if i < st else n, font=fnt(32), fill=WHITE)
        d.text((cx1 + 116, y + 20), t, font=fnt(32), fill=DARK_TXT)
        d.text((cx1 + 116, y + 66), s, font=fnt(24, bold=False), fill=(85, 100, 130))
        y += 138
    img.save(path)


def s_step6_trigger(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 6 OF 6", "Add an Hourly Trigger (Runs 24/7)")
    cx1, cy1, cx2, cy2 = framed_window(d, "script.google.com  •  Triggers", "24/7 ON", dark=True)
    d.text((cx1, cy1 + 10), "Clock Icon (Left Sidebar)  →  + Add Trigger", font=fnt(40), fill=WHITE)

    rows = [
        ("Choose which function to run", "saveAttachmentsToDrive"),
        ("Select event source", "Time-driven"),
        ("Select type of time based trigger", "Hour timer"),
        ("Select hour interval", "Every hour  (runs even when PC is off!)"),
    ]
    y = cy1 + 104
    for i, (k, v) in enumerate(rows):
        hi = i <= st
        d.rounded_rectangle([cx1, y, cx2, y + 108], radius=18, fill=(24, 34, 62), outline=GREEN if (i == 3 and st >= 1) else (BLUE if hi else BORDER), width=4 if hi else 2)
        d.text((cx1 + 32, y + 16), k.upper(), font=fnt(20), fill=MUTED)
        d.text((cx1 + 32, y + 48), v, font=fnt(34), fill=GREEN if (i == 3 and st >= 1) else WHITE)
        y += 130

    d.rounded_rectangle([cx2 - 310, cy2 - 68, cx2, cy2 - 8], radius=30, fill=GREEN)
    d.text((cx2 - 240, cy2 - 54), "✓  SAVE TRIGGER", font=fnt(26), fill=DARK_TXT)
    img.save(path)


# ================= ACT 3: LIVE PROOF & NEXT-VIDEO BRIDGE =================

def s_live_proof(path, st):
    img, d = backdrop()
    chapter_chip(d, "LIVE RESULT", "Watch Attachments Auto-Save to Drive")
    # Split view: Gmail on left -> Google Drive on right
    d.rounded_rectangle([96, 155, 920, 920], radius=28, fill=LIGHT_WIN, outline=BLUE, width=4)
    d.text((140, 195), "Gmail Inbox", font=fnt(38), fill=DARK_TXT)
    pill(d, 640, 192, "SavedToDrive" if st >= 1 else "SCANNING...", GREEN if st >= 1 else BLUE, DARK_TXT if st >= 1 else WHITE, size=22)

    mails = [
        ("Invoice_4092.pdf", "Acme Hosting • $49"),
        ("Receipt_Mar2026.pdf", "Flight Booking • ₹5,420"),
        ("Contract_Signed.pdf", "Client Project • 1.2 MB"),
    ]
    my = 290
    for f, m in mails:
        d.rounded_rectangle([136, my, 880, my + 160], radius=18, fill=WHITE, outline=(204, 214, 232), width=2)
        d.text((168, my + 30), m, font=fnt(30), fill=DARK_TXT)
        pill(d, 168, my + 84, f"FILE: {f}", (224, 242, 254), BLUE, size=22)
        my += 186

    # Animated Arrow center
    d.line([(920, 540), (1000, 540)], fill=GOLD, width=14)
    d.polygon([(982, 514), (1010, 540), (982, 566)], fill=GOLD)

    # Right: Drive Folder
    d.rounded_rectangle([1000, 155, 1824, 920], radius=28, fill=WIN_BG, outline=GREEN, width=5)
    d.text((1044, 195), "Email Attachments", font=fnt(38), fill=WHITE)
    pill(d, 1620, 192, "SYNCED", GREEN, DARK_TXT, size=22)

    dy = 290
    for i, (f, _) in enumerate(mails):
        if i <= st or st >= 1:
            d.rounded_rectangle([1040, dy, 1784, dy + 160], radius=18, fill=(24, 38, 66), outline=GREEN, width=3)
            d.text((1074, dy + 32), f"2026-12-19_{f}", font=mono(27), fill=WHITE)
            d.text((1074, dy + 90), "Auto-saved safely to Google Drive", font=fnt(24, bold=False), fill=GREEN)
        dy += 186
    img.save(path)


def s_outro_bridge(path, st):
    img, d = backdrop()
    title = "BUILD YOUR FREE WORKSPACE AUTOMATION"
    tw = d.textlength(title, font=fnt(54))
    d.text(((W - tw) / 2, 130), title, font=fnt(54), fill=WHITE)

    # Two video card slots mimicking YouTube End Screen!
    cards = [
        (160, "WATCH PREVIOUS (PART 1)", "Auto-Sort Gmail with FREE Gemini AI", "Labels every email automatically", BLUE),
        (1000, "COMING NEXT (PART 3)", "Daily Summary Email from Google Sheets", "Complete the Google Workspace trilogy", VIOLET),
    ]
    for x, kicker, head, sub, col in cards:
        d.rounded_rectangle([x, 260, x + 760, 740], radius=32, fill=WIN_BG, outline=col, width=5)
        pill(d, x + 44, 310, kicker, col, WHITE, size=22, px=22, py=10)
        d.text((x + 44, 410), head, font=fnt(40), fill=WHITE)
        d.text((x + 44, 485), sub, font=fnt(28, bold=False), fill=SLATE)
        d.rounded_rectangle([x + 44, 595, x + 310, 665], radius=35, fill=GOLD)
        d.text((x + 86, 614), "▶  AutoFlow AI", font=fnt(26), fill=DARK_TXT)

    # Subscribe banner
    d.rounded_rectangle([460, 825, 1460, 935], radius=55, fill=GREEN)
    cta = "LIKE  •  COMMENT YOUR NEXT WORKFLOW  •  SUBSCRIBE"
    cw = d.textlength(cta, font=fnt(30))
    d.text(((W - cw) / 2, 862), cta, font=fnt(30), fill=DARK_TXT)
    img.save(path)


# Script scenes (~4:50 – 5:15 total, rich clear teaching narration!)
SCENES = [
    {
        "chapter": "Intro: Why Gmail Attachments Get Lost",
        "draw": s_cold_pain,
        "states": [0, 1],
        "narration": (
            "We have all been there. You urgently need an invoice or a signed PDF from months ago, "
            "so you type into Gmail search and scroll through dozens of cluttered threads while wasting ten minutes. "
            "Instead of hunting through old emails every single week, you can make Google automatically save every attachment "
            "straight into a neat Google Drive folder the moment it arrives."
        ),
    },
    {
        "chapter": None,
        "draw": s_cold_fix,
        "states": [0, 1, 2],
        "narration": (
            "The best part is that it uses zero third-party apps and zero paid subscriptions. "
            "We connect Gmail, Google Apps Script, and Google Drive directly inside your own Google account, "
            "so everything stays private and runs automatically in the background twenty-four seven."
        ),
    },
    {
        "chapter": None,
        "draw": s_cold_price,
        "states": [0, 1],
        "narration": (
            "Most automation platforms charge twenty dollars or more per month once you pass their tiny free task limits. "
            "With this built-in Google workflow, your cost is literally zero—forever—and you can set the entire system up "
            "in under ten minutes even if you have never written a single line of code."
        ),
    },
    {
        "chapter": None,
        "draw": s_disclaimer,
        "states": [0],
        "narration": (
            "Quick note: this walkthrough uses only official Google Workspace tools, and you should always review script permissions "
            "before authorizing any automation on your account."
        ),
    },
    {
        "chapter": "Step 1: Create Google Drive Folder & Copy ID",
        "draw": s_step1_drive,
        "states": [0, 1],
        "narration": (
            "Step one is creating your destination folder in Google Drive. Open drive.google.com, click the New button "
            "on the left, and create a folder called Email Attachments. Open that new folder and look right up at the address bar. "
            "You will see a long string of letters and numbers right after the word folders and the forward slash. "
            "That string is your Folder ID. Copy it into a temporary notepad because our script needs that exact ID "
            "to know precisely where to drop every file it finds."
        ),
    },
    {
        "chapter": "Step 2: Create a Gmail Label to Prevent Duplicates",
        "draw": s_step2_label,
        "states": [0, 1],
        "narration": (
            "Step two is creating one simple tracking label in Gmail so the script never saves the same attachment twice. "
            "Go to your Gmail sidebar, click the plus icon next to Labels, and name it SavedToDrive with no spaces. "
            "Here is why this tiny step is so smart: each time our script runs, it only looks at emails that do not have "
            "this label yet. After it downloads every attachment into Drive, it attaches the SavedToDrive label automatically. "
            "That guarantees zero duplicate files even when the script runs every hour."
        ),
    },
    {
        "chapter": "Step 3: Open Google Apps Script",
        "draw": s_step3_apps_script,
        "states": [0, 1, 2],
        "narration": (
            "Step three is setting up Google Apps Script, which is Google's free cloud automation platform built right into your account. "
            "Visit script.google.com while signed into the same Google account you use for Gmail and Drive. "
            "Click New Project in the top left corner. Click the title at the top that says Untitled project and rename it to "
            "Gmail Attachment Saver so it is easy to find later. Finally, select the small placeholder function inside the editor "
            "and delete it so you start with a completely clean workspace."
        ),
    },
    {
        "chapter": "Step 4: Paste & Configure the Auto-Save Script",
        "draw": s_step4_code,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step four is pasting our lightweight auto-save script. At the very top of the file, replace the placeholder text "
            "inside the quotation marks with the Google Drive Folder ID you copied in step one, and confirm the label name matches "
            "SavedToDrive character for character. Next, the function connects to Drive using DriveApp and looks up your label with GmailApp. "
            "It searches only for threads that have an attachment and do not yet carry your tracking label, processing up to twenty threads per run. "
            "For every matching message, it loops through each attachment, calls folder.createFile to save it cleanly to Drive, "
            "and finally marks the thread with your SavedToDrive label so it is never processed again."
        ),
    },
    {
        "chapter": "Pro Tip: Skip Email Logos & Add Date Prefixes",
        "draw": s_step4_protip,
        "states": [0, 1, 2],
        "narration": (
            "Here is a quick pro tip that makes this workflow ten times cleaner. Many business emails include tiny social media icons "
            "or company signature logos as attachments. If you wrap the createFile line inside a quick size check—say greater than "
            "fifty thousand bytes—the script automatically skips those tiny junk images while keeping real PDFs, invoices, and spreadsheets. "
            "You can also prepend the email date directly to the filename so everything sorts chronologically in Google Drive. "
            "And if you only ever want PDFs, simply add filename:pdf right into the search query."
        ),
    },
    {
        "chapter": "Step 5: Run First Test & Authorize Access",
        "draw": s_step5_authorize,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step five is saving your project and running your first manual test. Click the disc icon at the top to save, "
            "then click the Run button next to it. Google will immediately pop up an authorization screen asking for permission "
            "to read your Gmail and create files in your Drive. Click Review permissions, choose your account, and if you see "
            "a warning saying Google has not verified this app, do not panic. That simply appears because you wrote this private script yourself. "
            "Click Advanced, choose Go to Gmail Attachment Saver, and click Allow to complete your one-time authorization."
        ),
    },
    {
        "chapter": "Step 6: Set an Hourly Cloud Trigger (24/7)",
        "draw": s_step6_trigger,
        "states": [0, 1],
        "narration": (
            "Step six is putting the whole workflow on complete autopilot. On the left sidebar of Apps Script, click the clock icon "
            "labeled Triggers, then click Add Trigger in the bottom right corner. Choose saveAttachmentsToDrive as the function to run, "
            "change the event source to Time-driven, select Hour timer, and pick Every hour. Click Save. "
            "From this moment on, Google's own cloud servers wake up every single hour, check your inbox for new attachments, "
            "save them neatly into Google Drive, and label the thread—even when your laptop is completely shut down."
        ),
    },
    {
        "chapter": "Live Result & Next Workflow",
        "draw": s_live_proof,
        "states": [0, 1],
        "narration": (
            "And here is the live result. When invoices, booking receipts, or signed contracts land in your inbox, "
            "within the hour Gmail flips them to SavedToDrive and Google Drive displays every file cleanly organized with its date prefix. "
            "No more digging through old threads right before a tax deadline or client call, and zero monthly fees."
        ),
    },
    {
        "chapter": None,
        "draw": s_outro_bridge,
        "states": [0],
        "narration": (
            "If you missed part one where we taught Gmail to auto-label every incoming email using free Gemini AI, "
            "click that video on the left to pair both automations together. And subscribe to AutoFlow AI for part three, "
            "where we will send yourself a daily summary email straight from Google Sheets. "
            "Comment below which repetitive office task you want automated next!"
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
    """High-contrast 1280x720 thumbnail matching our channel aesthetic."""
    TW, TH = 1280, 720
    img = Image.new("RGB", (TW, TH), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, TW, 36):
        d.line([(x, 0), (x, TH)], fill=(22, 32, 56), width=1)
    for y in range(0, TH, 36):
        d.line([(0, y), (TW, y)], fill=(22, 32, 56), width=1)

    pill(d, 56, 48, "100% FREE", GREEN, DARK_TXT, size=24, px=22, py=10)
    pill(d, 250, 48, "NO CODING", BLUE, WHITE, size=24, px=22, py=10)

    d.text((56, 140), "AUTO-SAVE", font=fnt(92), fill=WHITE)
    d.text((56, 240), "GMAIL", font=fnt(104), fill=GOLD)
    d.text((56, 352), "TO DRIVE", font=fnt(104), fill=GOLD)

    d.rounded_rectangle([56, 486, 560, 560], radius=16, fill=VIOLET)
    d.text((88, 504), "FREE APPS SCRIPT  +", font=fnt(34), fill=WHITE)
    d.text((56, 610), "Runs 24/7   •   ₹0 / Month", font=fnt(28), fill=GREEN)

    # Right side visual card: Gmail -> Drive
    d.rounded_rectangle([680, 95, 1220, 625], radius=30, fill=WIN_BG, outline=BLUE, width=5)
    d.text((725, 136), "Gmail  →  Drive", font=fnt(36), fill=WHITE)
    pill(d, 1055, 135, "24/7 ON", GREEN, DARK_TXT, size=20, px=16, py=7)

    files = [
        ("INVOICE", RED, "Invoice_4092.pdf"),
        ("RECEIPT", GREEN, "Receipt_Mar.pdf"),
        ("CONTRACT", BLUE, "Signed_NDA.pdf"),
    ]
    fy = 230
    for tag, col, fname in files:
        d.rounded_rectangle([720, fy, 1180, fy + 98], radius=16, fill=LIGHT_WIN)
        pill(d, 742, fy + 26, tag, col, WHITE, size=20, px=14, py=7)
        d.text((905, fy + 31), fname, font=fnt(25), fill=DARK_TXT)
        fy += 118

    d.rounded_rectangle([740, 580, 1160, 646], radius=33, fill=GOLD)
    txt_ap = "ON AUTOPILOT!"
    tw_ap = d.textlength(txt_ap, font=fnt(30))
    d.text((740 + (420 - tw_ap) / 2, 594), txt_ap, font=fnt(30), fill=DARK_TXT)
    img.save(out_jpg, quality=93)


def main():
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    print("1/4 synthesizing clear teaching voiceover (+4%, PAD=0.30s)...")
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

    print("4/4 generating thumbnail + exact chapter timestamps + upload checklist...")
    build_thumbnail(OUT / "thumbnail.jpg")
    chap_lines = "\n".join(f"{fmt_ts(t)} {name}" for t, name in chapters)
    title = "Auto-Save Gmail Attachments to Google Drive (100% Free, No Coding!)"
    description = (
        "Stop digging through old Gmail threads for invoices, receipts, and PDFs! "
        "Learn how to automatically save every incoming Gmail attachment straight into a neat Google Drive folder "
        "using free Google Apps Script—set up once, runs 24/7 with zero paid tools.\n\n"
        f"Chapters:\n{chap_lines}\n\n"
        "Useful links:\n"
        "- Google Drive: https://drive.google.com\n"
        "- Google Apps Script: https://script.google.com\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#gmailautomation #googledrive #googleappsscript #aiautomation #productivity"
    )
    tags = [
        "save gmail attachments to google drive",
        "gmail automation",
        "google apps script",
        "auto save email attachments",
        "google drive automation",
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
        "style": "framed-1080p-tutorial-v2",
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}.** {sc['narration']}\n" for i, sc in enumerate(SCENES)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (long — framed 1080p tutorial v2)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files: video.mp4, thumbnail.jpg\n\n"
        f"Pinned comment suggestion:\n"
        f"Which type of email attachment do you lose most often — invoices, receipts, resumes, or contracts? "
        f"Also check out Part 1 (Gmail Auto-Sorter with Gemini AI) linked in the End Screen!\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} ({t0:.1f}s / {t0/60:.2f} min)")


if __name__ == "__main__":
    main()
