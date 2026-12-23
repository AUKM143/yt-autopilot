"""Build Video #4 (1080p framed tutorial):
'Summarize Long PDFs in Seconds with FREE AI (And Catch Mistakes!)'

Fresh PDF-themed visual identity (deep slate-navy + crimson-coral PDF accent + gold + emerald verified green)
so every video in the AutoFlow AI series feels distinct while staying on-brand:
- Voice: en-US-AndrewMultilingualNeural (+4%, PAD=0.28s, loudnorm -17 LUFS)
- Act 1 Cold Open: 84-page PDF pain -> Free AI 5-bullet summary -> Hallucination warning + 30s fact-check
- Act 2 Practical walkthrough: Free tool picker, upload + OCR tip, 3-part prompt, 3-step mistake check, save/reuse
- Act 3 Before/After live proof with page citations + End Screen bridge to Drive (Part 2) & NotebookLM (Next)
- Zero missing emoji glyphs (100% crisp geometric shapes & standard text)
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
OUT = S.OUT_DIR / "2026-12-22_summarize-long-pdfs-free-ai_long"
WORK = OUT / "work_pdf"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+4%"
PAD = 0.28

# Fresh PDF-Series Palette (Deep Slate + Crimson PDF + Gold + Verified Green)
BG = (13, 14, 24)
GRID = (28, 28, 46)
WIN_BG = (20, 22, 38)
WIN_BAR = (32, 34, 56)
BORDER = (68, 72, 106)
WHITE = (255, 255, 255)
SLATE = (192, 200, 220)
MUTED = (136, 144, 172)
PDF_RED = (232, 68, 84)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
BLUE = (59, 130, 246)
VIOLET = (139, 92, 246)
AMBER = (245, 158, 11)
LIGHT_WIN = (248, 247, 250)
DARK_TXT = (22, 24, 38)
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
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # Crimson-coral top-left subtle glow + royal-blue bottom-right subtle glow
    d.ellipse([-220, -220, 560, 440], fill=(42, 16, 28))
    d.ellipse([W - 560, H - 440, W + 220, H + 220], fill=(18, 26, 56))
    for x in range(0, W, 48):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 48):
        d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rounded_rectangle([54, 34, 290, 80], radius=23, fill=(24, 26, 46), outline=PDF_RED, width=2)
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


def framed_window(d, url="notebooklm.google.com", badge="", dark=True, x1=120, y1=115, x2=1800, y2=965):
    d.rounded_rectangle([x1 + 12, y1 + 16, x2 + 12, y2 + 16], radius=28, fill=(6, 6, 12))
    body = WIN_BG if dark else LIGHT_WIN
    bar = WIN_BAR if dark else (232, 230, 238)
    border = BORDER if dark else (196, 194, 212)
    d.rounded_rectangle([x1, y1, x2, y2], radius=28, fill=body, outline=border, width=3)
    d.rounded_rectangle([x1, y1, x2, y1 + 66], radius=28, fill=bar)
    d.rectangle([x1, y1 + 38, x2, y1 + 66], fill=bar)
    for i, c in enumerate([PDF_RED, GOLD, GREEN]):
        d.ellipse([x1 + 26 + i * 28, y1 + 23, x1 + 42 + i * 28, y1 + 39], fill=c)
    d.rounded_rectangle([x1 + 130, y1 + 14, x2 - 260, y1 + 52], radius=12, fill=(13, 14, 24) if dark else WHITE)
    d.text((x1 + 154, y1 + 20), url, font=mono(22), fill=(180, 200, 255) if dark else DARK_TXT)
    if badge:
        pill(d, x2 - 230, y1 + 14, badge, PDF_RED, WHITE, size=18, px=16, py=6)
    return (x1 + 48, y1 + 98, x2 - 48, y2 - 36)


def chapter_chip(d, step_text, label_text):
    end_x = pill(d, 315, 34, step_text, GOLD, DARK_TXT, size=20, px=18, py=9)
    d.text((end_x + 18, 41), label_text, font=fnt(24), fill=SLATE)


def draw_check(d, cx, cy, r=18, bg=GREEN, fg=DARK_TXT):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    d.line([(cx - r // 2 + 1, cy), (cx - 2, cy + r // 2 - 2), (cx + r // 2 + 1, cy - r // 2 + 2)], fill=fg, width=4)


def progress_bar(d, x, y, w, pct, color=GREEN, label=""):
    if label:
        d.text((x, y - 34), label, font=fnt(22, bold=False), fill=SLATE)
        pt = f"{int(pct)}%"
        tw = d.textlength(pt, font=fnt(24))
        d.text((x + w - tw, y - 36), pt, font=fnt(24), fill=WHITE)
    d.rounded_rectangle([x, y, x + w, y + 20], radius=10, fill=(38, 40, 66))
    fw = max(20, int(w * pct / 100.0))
    d.rounded_rectangle([x, y, x + fw, y + 20], radius=10, fill=color)


# ================= ACT 1: COLD OPEN =================

def s_cold_pain(path, st):
    img, d = backdrop()
    d.text((170, 145), "READING AN 84-PAGE PDF TONIGHT...", font=fnt(52), fill=WHITE)
    cx1, cy1, cx2, cy2 = framed_window(d, "Q4_Report_84_Pages.pdf  •  Page 4 of 84", "PDF", dark=False, x1=170, y1=235, x2=1750, y2=880)

    # Dense wall-of-text document mockup lines
    y = cy1 + 18
    for i in range(9):
        w_line = (cx2 - cx1 - 80) if i % 3 != 2 else int((cx2 - cx1) * 0.65)
        col = (195, 198, 212) if i > 0 else DARK_TXT
        if i == 0:
            d.text((cx1 + 20, y - 4), "Section 2.4 — Obligations, Renewal Terms & Liability Clauses", font=fnt(30), fill=DARK_TXT)
        else:
            d.rounded_rectangle([cx1 + 20, y + 8, cx1 + 20 + w_line, y + 26], radius=6, fill=col)
        y += 48

    progress_bar(d, cx1, cy2 - 46, cx2 - cx1, 5 if st == 0 else 10, color=PDF_RED, label="PROGRESS AFTER 25 MINUTES")
    if st >= 1:
        d.line([(530, 770), (1390, 320)], fill=PDF_RED, width=18)
        d.rounded_rectangle([500, 760, 1420, 862], radius=51, fill=PDF_RED)
        txt = "STOP READING 84 PAGES MANUALLY"
        tw = d.textlength(txt, font=fnt(40))
        d.text(((W - tw) / 2, 787), txt, font=fnt(40), fill=WHITE)
    img.save(path)


def s_cold_fix(path, st):
    img, d = backdrop()
    pill(d, 725, 115, "THE 100% FREE WORKFLOW", GREEN, DARK_TXT, size=26, px=28, py=12)
    title = "84 PAGES  ->  5 VERIFIED BULLETS"
    tw = d.textlength(title, font=fnt(60))
    d.text(((W - tw) / 2, 195), title, font=fnt(60), fill=WHITE)

    nodes = [
        (190, "LONG PDF", "Contracts, research\nor textbooks", PDF_RED),
        (730, "FREE AI TOOL", "NotebookLM / Gemini\nwith page citations", BLUE),
        (1270, "FACT-CHECKED", "5 bullets + 30-sec\naccuracy check", GREEN),
    ]
    for i, (nx, lbl, sub, col) in enumerate(nodes):
        if i <= st:
            d.rounded_rectangle([nx, 360, nx + 460, 700], radius=32, fill=WIN_BG, outline=col, width=5)
            d.rounded_rectangle([nx + 36, 400, nx + 290, 456], radius=16, fill=col)
            d.text((nx + 58, 412), lbl, font=fnt(25), fill=DARK_TXT if col == GREEN else WHITE)
            d.text((nx + 38, 498), sub, font=fnt(40), fill=WHITE)
            if i > 0:
                px = nx - 80
                d.line([(px, 530), (nx, 530)], fill=GOLD, width=10)
                d.polygon([(nx - 18, 508), (nx + 4, 530), (nx - 18, 552)], fill=GOLD)

    progress_bar(d, 190, 820, 1540, 35 if st == 0 else (72 if st == 1 else 100), color=GREEN, label="TIME SAVED ON LONG DOCUMENTS")
    img.save(path)


def s_cold_mistake_hook(path, st):
    img, d = backdrop()
    d.rounded_rectangle([240, 200, 880, 850], radius=36, fill=WIN_BG, outline=AMBER, width=5)
    pill(d, 300, 255, "WATCH OUT", AMBER, DARK_TXT, size=24, px=22, py=10)
    d.text((300, 345), "AI CAN", font=fnt(74), fill=WHITE)
    d.text((300, 430), "MISS OR", font=fnt(74), fill=AMBER)
    d.text((300, 515), "HALLUCINATE", font=fnt(64), fill=PDF_RED)
    d.text((300, 635), "Wrong dates, rounded numbers,", font=fnt(28, bold=False), fill=SLATE)
    d.text((300, 680), "or skipped fine-print clauses.", font=fnt(28, bold=False), fill=SLATE)

    d.rounded_rectangle([1040, 200, 1680, 850], radius=36, fill=(16, 36, 30), outline=GREEN, width=6)
    pill(d, 1100, 255, "INCLUDED IN THIS VIDEO", GREEN, DARK_TXT, size=24, px=22, py=10)
    d.text((1100, 345), "30-SEC", font=fnt(82), fill=GOLD)
    d.text((1100, 445), "FACT-CHECK", font=fnt(72), fill=WHITE)
    d.text((1100, 565), "1. Require exact page citations", font=fnt(29, bold=False), fill=WHITE)
    d.text((1100, 620), "2. Spot-check 3 key numbers", font=fnt(29, bold=False), fill=WHITE)
    d.text((1100, 675), "3. Ask: What did you leave out?", font=fnt(29, bold=False), fill=GREEN)

    d.line([(880, 525), (1040, 525)], fill=GOLD, width=10)
    d.polygon([(1022, 505), (1044, 525), (1022, 545)], fill=GOLD)
    img.save(path)


def s_disclaimer(path, st):
    img = Image.new("RGB", (W, H), MATTE)
    d = ImageDraw.Draw(img)
    txt = "PRIVACY NOTE"
    tw = d.textlength(txt, font=fnt(56))
    d.text(((W - tw) / 2, 260), txt, font=fnt(56), fill=GOLD)
    lines = [
        "Never upload passwords, bank statements, government IDs, or confidential NDAs",
        "to public free AI tools unless your organization explicitly allows it.",
        "Always verify critical legal, medical, or financial details against the original PDF.",
    ]
    y = 400
    for ln in lines:
        lw = d.textlength(ln, font=fnt(34, bold=False))
        d.text(((W - lw) / 2, y), ln, font=fnt(34, bold=False), fill=(195, 195, 195))
        y += 66
    img.save(path)


# ================= ACT 2: PRACTICAL WALKTHROUGH =================

def s_step1_tools(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 1 OF 5", "Pick the Best Free AI Tool for Your PDF")
    cx1, cy1, cx2, cy2 = framed_window(d, "FREE PDF AI TOOLS  •  Comparison", "TOOLS", dark=True)

    cards = [
        ("NOTEBOOKLM", "BEST FOR ACCURACY", [
            "Clickable page citations",
            "Combines multiple PDFs",
            "Low hallucination rate",
            "100% Free with Google",
        ], GREEN, "notebooklm.google.com"),
        ("GEMINI FREE", "FASTEST SINGLE PDF", [
            "Instant 5-bullet summary",
            "Upload straight from Drive",
            "Great for everyday reports",
            "100% Free tier",
        ], BLUE, "gemini.google.com"),
        ("CHATGPT FREE", "QUICK Q&A", [
            "Good for rewriting tone",
            "Simple follow-up questions",
            "Daily file upload cap",
            "Free account works",
        ], VIOLET, "chatgpt.com"),
    ]
    x = cx1
    cw = (cx2 - cx1 - 60) // 3
    for i, (name, tag, pts, col, url) in enumerate(cards):
        hi = i == st or st >= 3
        d.rounded_rectangle([x, cy1 + 20, x + cw, cy2 - 30], radius=26, fill=(24, 28, 48), outline=col if hi else BORDER, width=5 if hi else 2)
        pill(d, x + 32, cy1 + 56, tag, col, DARK_TXT if col == GREEN else WHITE, size=20, px=18, py=8)
        d.text((x + 32, cy1 + 126), name, font=fnt(40), fill=WHITE)
        d.text((x + 32, cy1 + 184), url, font=mono(21), fill=GOLD if hi else MUTED)
        py = cy1 + 260
        for p in pts:
            draw_check(d, x + 50, py + 16, r=14, bg=col if hi else (54, 58, 86), fg=DARK_TXT if (hi and col == GREEN) else WHITE)
            d.text((x + 82, py), p, font=fnt(27, bold=False), fill=WHITE if hi else SLATE)
            py += 76
        x += cw + 30
    img.save(path)


def s_step2_upload(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 2 OF 5", "Upload Your PDF (Plus the Scanned-PDF Trick)")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Add Sources", "UPLOAD", dark=False)

    # Dashed dropzone box
    d.rounded_rectangle([cx1, cy1 + 20, cx2, cy1 + 360], radius=28, fill=WHITE, outline=BLUE if st == 0 else GREEN, width=5)
    t_big = "Q4_Report_84_Pages.pdf  —  Uploaded & Indexed!" if st >= 1 else "Drop PDF here or click  + Add Source"
    tw = d.textlength(t_big, font=fnt(38))
    d.text((cx1 + (cx2 - cx1 - tw) / 2, cy1 + 135), t_big, font=fnt(38), fill=GREEN if st >= 1 else DARK_TXT)
    sub = "Ready for grounded Q&A and page-cited summaries" if st >= 1 else "Supports PDFs, Google Docs, Slides, and web URLs"
    sw = d.textlength(sub, font=fnt(26, bold=False))
    d.text((cx1 + (cx2 - cx1 - sw) / 2, cy1 + 202), sub, font=fnt(26, bold=False), fill=(88, 96, 124))

    # Scanned PDF OCR pro tip box
    d.rounded_rectangle([cx1, cy1 + 408, cx2, cy2 - 20], radius=24, fill=(20, 22, 38), outline=AMBER, width=4)
    pill(d, cx1 + 34, cy1 + 440, "SCANNED PDF TRICK", AMBER, DARK_TXT, size=22, px=18, py=8)
    d.text((cx1 + 34, cy1 + 508), "If AI says 'cannot read this PDF', it is likely a scanned image.", font=fnt(32), fill=WHITE)
    d.text((cx1 + 34, cy1 + 564), "Fix: Upload to Google Drive -> Right-click -> Open with Google Docs.", font=fnt(28, bold=False), fill=GOLD)
    d.text((cx1 + 34, cy1 + 614), "Google Drive automatically converts image text into searchable text for free!", font=fnt(26, bold=False), fill=SLATE)
    img.save(path)


def s_step3_prompt(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 3 OF 5", "Use This 3-Part Prompt Template")
    cx1, cy1, cx2, cy2 = framed_window(d, "PROMPT TEMPLATE  •  Copy & Paste", "PROMPT", dark=True)

    parts = [
        ("PART 1 — SUMMARY", '"Summarize this PDF into 5 concise bullet points in plain English."', BLUE),
        ("PART 2 — EXACT DATA", '"List every key number, date, fee, and deadline with its EXACT page number."', GOLD),
        ("PART 3 — GUARDRAIL", '"If something is unclear or missing, say NOT FOUND — do NOT guess or invent details."', GREEN),
    ]
    y = cy1 + 34
    for i, (label, quote, col) in enumerate(parts):
        hi = i == st or st >= 3
        d.rounded_rectangle([cx1, y, cx2, y + 178], radius=22, fill=(26, 28, 50), outline=col if hi else BORDER, width=5 if hi else 2)
        pill(d, cx1 + 34, y + 26, label, col, DARK_TXT if col in (GOLD, GREEN) else WHITE, size=20, px=16, py=7)
        d.text((cx1 + 34, y + 92), quote, font=fnt(30, bold=hi), fill=WHITE if hi else SLATE)
        y += 208
    img.save(path)


def s_step4_factcheck(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 4 OF 5", "The 30-Second Mistake & Fact-Check Routine")
    cx1, cy1, cx2, cy2 = framed_window(d, "FACT-CHECK CHECKLIST  •  Never Trust Blindly", "VERIFY", dark=False)

    checks = [
        ("1", "Click & Verify Citations", "In NotebookLM, click the small number badge beside each claim to jump straight to the exact source quote."),
        ("2", "Ctrl+F Three Key Numbers", "Open the original PDF and search the 3 most important prices, dates, or percentages — catch rounding errors fast."),
        ("3", "Ask: 'What Did You Miss?'", "Follow up with: 'List any exceptions, penalties, renewal terms, or fine print not covered above.'"),
    ]
    y = cy1 + 34
    for i, (n, head, body) in enumerate(checks):
        hi = i == st or st >= 3
        d.rounded_rectangle([cx1, y, cx2, y + 176], radius=22, fill=WHITE, outline=GREEN if hi else (204, 206, 222), width=5 if hi else 2)
        if i < st:
            draw_check(d, cx1 + 66, y + 88, r=32, bg=GREEN, fg=DARK_TXT)
        else:
            d.ellipse([cx1 + 34, y + 56, cx1 + 98, y + 120], fill=PDF_RED if hi else (140, 146, 170))
            d.text((cx1 + 56, y + 68), n, font=fnt(34), fill=WHITE)
        d.text((cx1 + 130, y + 32), head, font=fnt(38), fill=DARK_TXT)
        d.text((cx1 + 130, y + 92), body, font=fnt(25, bold=False), fill=(68, 74, 102))
        y += 206
    img.save(path)


def s_step5_reuse(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 5 OF 5", "Turn Summaries Into Reusable Notes")
    cx1, cy1, cx2, cy2 = framed_window(d, "SAVE & SHARE  •  One-Click Output", "EXPORT", dark=True)

    d.text((cx1, cy1 + 16), "Do not lose your verified summary inside a chat tab:", font=fnt(36), fill=WHITE)
    options = [
        ("GOOGLE DOCS", "Save as a clean 1-page briefing\nwith source page numbers intact.", BLUE),
        ("GMAIL / TEAM", "Email the 5 verified bullets\nstraight to your manager or client.", PDF_RED),
        ("NOTEBOOKLM", "Keep multiple PDFs together\nto build a searchable study base.", GREEN),
    ]
    x = cx1
    cw = (cx2 - cx1 - 60) // 3
    for i, (h, s, c) in enumerate(options):
        hi = i <= st
        d.rounded_rectangle([x, cy1 + 115, x + cw, cy1 + 490], radius=24, fill=(26, 28, 50), outline=c if hi else BORDER, width=4 if hi else 2)
        pill(d, x + 32, cy1 + 158, h, c, DARK_TXT if c == GREEN else WHITE, size=22, px=18, py=8)
        d.text((x + 32, cy1 + 258), s, font=fnt(29, bold=False), fill=WHITE if hi else MUTED)
        x += cw + 30

    d.rounded_rectangle([cx1, cy2 - 115, cx2, cy2 - 18], radius=18, fill=(14, 18, 34), outline=GOLD, width=3)
    d.text((cx1 + 36, cy2 - 82), "Pro tip: Ask AI to convert the summary into a 3-column Action Plan table!", font=fnt(28), fill=GOLD)
    img.save(path)


# ================= ACT 3: BEFORE/AFTER PROOF & BRIDGE =================

def s_live_proof(path, st):
    img, d = backdrop()
    chapter_chip(d, "LIVE RESULT", "Before vs. After — Verified Summary with Citations")

    # Left: 84-page PDF
    d.rounded_rectangle([96, 155, 820, 920], radius=28, fill=WIN_BG, outline=PDF_RED, width=4)
    pill(d, 140, 198, "BEFORE  •  84 PAGES", PDF_RED, WHITE, size=22)
    d.text((140, 276), "Q4_Contract_84_Pages.pdf", font=fnt(34), fill=WHITE)
    y = 358
    for i in range(8):
        w_ln = 620 if i % 3 != 2 else 410
        d.rounded_rectangle([140, y, 140 + w_ln, y + 22], radius=8, fill=(64, 68, 98))
        y += 50
    d.rounded_rectangle([140, 790, 770, 864], radius=16, fill=(56, 20, 28))
    d.text((178, 810), "Reading time: ~2.5 hours", font=fnt(30), fill=(255, 160, 168))

    # Gold Arrow
    d.line([(820, 540), (930, 540)], fill=GOLD, width=14)
    d.polygon([(912, 514), (942, 540), (912, 566)], fill=GOLD)

    # Right: Verified 5-bullet summary
    d.rounded_rectangle([942, 155, 1824, 920], radius=28, fill=LIGHT_WIN, outline=GREEN, width=5)
    pill(d, 988, 196, "AFTER  •  VERIFIED SUMMARY", GREEN, DARK_TXT, size=22)
    bullets = [
        ("1. Annual fee: Rs 48,000 fixed", "[p.12]"),
        ("2. Auto-renewal notice: 30 days prior", "[p.41]"),
        ("3. Early exit penalty waived Q1", "[p.63]"),
        ("4. Delivery SLA: 5 business days", "[p.71]"),
        ("5. Fine print: Data export free", "[p.78]"),
    ]
    by = 290
    for txt, cite in bullets:
        d.rounded_rectangle([988, by, 1778, by + 76], radius=14, fill=WHITE, outline=(210, 224, 214), width=2)
        draw_check(d, 1024, by + 38, r=15, bg=GREEN, fg=DARK_TXT)
        d.text((1058, by + 20), txt, font=fnt(28, bold=False), fill=DARK_TXT)
        pill(d, 1656, by + 18, cite, (224, 242, 254), BLUE, size=20, px=16, py=6)
        by += 92

    d.rounded_rectangle([988, 790, 1778, 864], radius=16, fill=GREEN)
    d.text((1170, 810), "Total time: Under 90 seconds!", font=fnt(30), fill=DARK_TXT)
    img.save(path)


def s_outro_bridge(path, st):
    img, d = backdrop()
    title = "KEEP AUTOMATING YOUR WORKFLOW FOR FREE"
    tw = d.textlength(title, font=fnt(52))
    d.text(((W - tw) / 2, 125), title, font=fnt(52), fill=WHITE)

    cards = [
        (160, "WATCH PREVIOUS  •  PART 2", "Auto-Save Gmail Attachments to Drive", "Collect every PDF automatically 24/7", PDF_RED),
        (1000, "COMING NEXT  •  VIDEO #5", "Build a Knowledge Base with NotebookLM", "Chat with all your PDFs in 10 minutes", BLUE),
    ]
    for x, kicker, head, sub, col in cards:
        d.rounded_rectangle([x, 255, x + 760, 735], radius=32, fill=WIN_BG, outline=col, width=5)
        pill(d, x + 44, 305, kicker, col, WHITE, size=22, px=22, py=10)
        d.text((x + 44, 405), head, font=fnt(35), fill=WHITE)
        d.text((x + 44, 476), sub, font=fnt(28, bold=False), fill=SLATE)
        d.rounded_rectangle([x + 44, 590, x + 310, 660], radius=35, fill=GOLD)
        d.text((x + 86, 609), "AutoFlow AI", font=fnt(26), fill=DARK_TXT)

    d.rounded_rectangle([430, 815, 1490, 925], radius=55, fill=GREEN)
    cta = "LIKE  •  COMMENT YOUR LONGEST PDF  •  SUBSCRIBE"
    cw = d.textlength(cta, font=fnt(30))
    d.text(((W - cw) / 2, 852), cta, font=fnt(30), fill=DARK_TXT)
    img.save(path)


SCENES = [
    {
        "chapter": "Intro: Stop Reading 84-Page PDFs Manually",
        "draw": s_cold_pain,
        "states": [0, 1],
        "narration": (
            "We have all stared at an eighty-page PDF contract, report, or textbook knowing it will eat our entire evening. "
            "With the right free AI workflow, you can turn that entire document into five crystal-clear takeaways in seconds—and "
            "more importantly, verify every single claim so you never get burned by an AI mistake."
        ),
    },
    {
        "chapter": None,
        "draw": s_cold_fix,
        "states": [0, 1, 2],
        "narration": (
            "Best of all, this workflow costs zero rupees and requires no paid subscriptions. "
            "You upload your PDF to a grounded free AI tool, generate page-cited bullet points, "
            "and run a fast thirty-second fact-check straight against the original document."
        ),
    },
    {
        "chapter": None,
        "draw": s_cold_mistake_hook,
        "states": [0],
        "narration": (
            "Because here is the truth most tutorials skip: AI can round numbers, mix up dates, or quietly skip fine print. "
            "That is why today I am giving you both the exact prompt template and my three-step verification routine."
        ),
    },
    {
        "chapter": None,
        "draw": s_disclaimer,
        "states": [0],
        "narration": (
            "Quick privacy note: avoid uploading passwords, bank statements, government IDs, or strictly confidential contracts "
            "to public free AI tools, and always double-check legal or financial details against the original PDF."
        ),
    },
    {
        "chapter": "Step 1: Choose the Right Free AI Tool",
        "draw": s_step1_tools,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step one is picking the best free tool for your document. My top choice for accuracy is Google NotebookLM, "
            "because it grounds every answer strictly in your uploaded PDF and adds clickable page citations. "
            "If you just need a super fast single-file overview straight from Google Drive, Gemini Free works great. "
            "And ChatGPT Free is handy for quick follow-up Q and A, though it has a daily upload limit."
        ),
    },
    {
        "chapter": "Step 2: Upload Your PDF (+ Scanned-PDF Trick)",
        "draw": s_step2_upload,
        "states": [0, 1],
        "narration": (
            "Step two is uploading your PDF cleanly. In NotebookLM, create a new notebook and click Add Source to upload your file. "
            "Here is a handy fix if any AI tool says it cannot read your PDF: it usually means the file is a scanned image. "
            "Just upload it to Google Drive, right-click it, and choose Open with Google Docs—Drive automatically runs free OCR "
            "and turns those scanned pages into clean, readable text."
        ),
    },
    {
        "chapter": "Step 3: Use the 3-Part Prompt Template",
        "draw": s_step3_prompt,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step three is skipping vague prompts like summarize this, and using this exact three-part template instead. "
            "Part one: ask for five concise bullet points in plain English. "
            "Part two: ask it to list every key number, date, fee, and deadline along with its exact page number. "
            "And part three is the guardrail that prevents guessing: tell it clearly—if something is unclear or missing, "
            "write not found instead of inventing an answer."
        ),
    },
    {
        "chapter": "Step 4: The 30-Second Mistake & Fact-Check Routine",
        "draw": s_step4_factcheck,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step four is the thirty-second fact-check that separates pros from beginners. "
            "First, click the small citation badge next to each takeaway in NotebookLM to verify the exact source quote. "
            "Second, open the original PDF and press Control F to spot-check the three most critical numbers or dates. "
            "And third, ask one follow-up question: what exceptions, penalties, renewal terms, or fine print did you leave out? "
            "That single question regularly catches hidden clauses."
        ),
    },
    {
        "chapter": "Step 5: Save & Reuse Your Verified Summary",
        "draw": s_step5_reuse,
        "states": [0, 1, 2],
        "narration": (
            "Step five is saving your verified summary somewhere useful instead of letting it disappear inside a chat tab. "
            "Drop the bullets into a one-page Google Doc with page numbers intact, email the five-point digest to your manager or client, "
            "or keep related PDFs together inside NotebookLM as a permanent searchable knowledge base. "
            "Bonus tip: ask AI to turn the summary into a three-column action plan table."
        ),
    },
    {
        "chapter": "Before vs. After: Live Verified Example",
        "draw": s_live_proof,
        "states": [0],
        "narration": (
            "Here is what the finished workflow looks like. An eighty-four-page contract that would normally take two and a half hours "
            "becomes five clean, plain-English takeaways—each tagged with its exact page number—ready and verified in under ninety seconds."
        ),
    },
    {
        "chapter": None,
        "draw": s_outro_bridge,
        "states": [0],
        "narration": (
            "Want to automatically collect all your PDFs from Gmail into Google Drive? Click Part Two on the left. "
            "And subscribe to AutoFlow AI for Video Five, where we build a full searchable personal knowledge base in NotebookLM in ten minutes. "
            "Comment below with the longest PDF you have had to read recently!"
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


def main():
    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    print("1/3 synthesizing Andrew voiceover (+4%, PAD=0.28s)...")
    voices = []
    for i, sc in enumerate(SCENES):
        wav = synth_voice(sc["narration"], WORK / f"voice_{i:02d}.wav")
        voices.append((wav, tts.duration(wav) + PAD))

    print("2/3 rendering 1080p PDF-themed framed walkthrough scenes...")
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

    print(f"3/3 assembling final 1080p MP4 ({t0:.1f}s) with loudnorm (-17 LUFS)...")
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

    chap_lines = "\n".join(f"{fmt_ts(t)} {name}" for t, name in chapters)
    title = "Summarize Long PDFs in Seconds with FREE AI (And Catch Mistakes!)"
    description = (
        "Stop wasting hours reading 80+ page PDFs! Learn how to summarize long contracts, reports, and textbooks "
        "in seconds using free AI tools (NotebookLM, Gemini, ChatGPT)—plus the exact 30-second fact-check routine "
        "to catch hallucinations, wrong numbers, and skipped fine print.\n\n"
        f"Chapters:\n{chap_lines}\n\n"
        "Free tools mentioned:\n"
        "- NotebookLM: https://notebooklm.google.com\n"
        "- Gemini: https://gemini.google.com\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#pdfsummary #freeaitools #notebooklm #productivity #aiautomation"
    )
    tags = [
        "summarize pdf with ai free",
        "how to summarize long pdfs",
        "notebooklm tutorial",
        "free ai tools for students",
        "check ai summary for mistakes",
        "gemini pdf summarizer",
        "productivity hacks",
        "autoflow ai",
    ]
    meta = {
        "title": title,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "long",
        "voice": VOICE,
        "style": "pdf-crimson-slate-v4",
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}.** {sc['narration']}\n" for i, sc in enumerate(SCENES)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (long — Video #4)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files: video.mp4, thumbnail.jpg\n\n"
        f"Pinned comment:\n"
        f"What is the longest PDF you had to read recently (contract, research paper, textbook, or report)?\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} ({t0:.1f}s / {t0/60:.2f} min)")


if __name__ == "__main__":
    main()
