"""Build Video #5 (1080p framed tutorial):
'Build a Second Brain with NotebookLM in 10 Minutes (FREE)'

Fresh NotebookLM visual identity (deep indigo-teal + luminous cyan + violet + gold + verified green)
distinct from Gmail, Drive, Sheets, and PDF while staying 100% AutoFlow AI:
- Voice: en-US-AndrewMultilingualNeural (+4%, PAD=0.28s, loudnorm -17 LUFS)
- Act 1 Cold Open: Scattered notes/PDFs chaos -> 50 Docs to 1 Second Brain -> Zero-guess citations -> Privacy note
- Act 2 Practical walkthrough: Topic notebooks, mixed sources, cross-doc cited Q&A, Studio outputs + Audio Overview, weekly upkeep
- Act 3 Live proof (50 scattered files -> 1 cited answer) + End Screen bridge to Video #4 & Video #6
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
OUT = S.OUT_DIR / "2026-12-23_notebooklm-second-brain_long"
WORK = OUT / "work_nb"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+4%"
PAD = 0.28

# Fresh Indigo-Teal "Second Brain" Palette
BG = (9, 14, 28)
GRID = (20, 32, 54)
WIN_BG = (15, 22, 42)
WIN_BAR = (24, 34, 62)
BORDER = (52, 74, 114)
WHITE = (255, 255, 255)
SLATE = (188, 204, 228)
MUTED = (130, 150, 182)
CYAN = (34, 211, 238)
VIOLET = (139, 92, 246)
BLUE = (59, 130, 246)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
RED = (239, 68, 68)
AMBER = (245, 158, 11)
LIGHT_WIN = (245, 248, 252)
DARK_TXT = (16, 22, 40)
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
    d.ellipse([-240, -220, 580, 440], fill=(14, 38, 56))
    d.ellipse([W - 560, H - 440, W + 240, H + 220], fill=(34, 20, 62))
    for x in range(0, W, 48):
        d.line([(x, 0), (x, H)], fill=GRID, width=1)
    for y in range(0, H, 48):
        d.line([(0, y), (W, y)], fill=GRID, width=1)
    d.rounded_rectangle([54, 34, 290, 80], radius=23, fill=(16, 28, 50), outline=CYAN, width=2)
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
    d.rounded_rectangle([x1 + 12, y1 + 16, x2 + 12, y2 + 16], radius=28, fill=(5, 8, 16))
    body = WIN_BG if dark else LIGHT_WIN
    bar = WIN_BAR if dark else (228, 236, 246)
    border = BORDER if dark else (188, 202, 224)
    d.rounded_rectangle([x1, y1, x2, y2], radius=28, fill=body, outline=border, width=3)
    d.rounded_rectangle([x1, y1, x2, y1 + 66], radius=28, fill=bar)
    d.rectangle([x1, y1 + 38, x2, y1 + 66], fill=bar)
    for i, c in enumerate([RED, GOLD, GREEN]):
        d.ellipse([x1 + 26 + i * 28, y1 + 23, x1 + 42 + i * 28, y1 + 39], fill=c)
    d.rounded_rectangle([x1 + 130, y1 + 14, x2 - 260, y1 + 52], radius=12, fill=(9, 14, 28) if dark else WHITE)
    d.text((x1 + 154, y1 + 20), url, font=mono(22), fill=CYAN if dark else DARK_TXT)
    if badge:
        pill(d, x2 - 230, y1 + 14, badge, VIOLET, WHITE, size=18, px=16, py=6)
    return (x1 + 48, y1 + 98, x2 - 48, y2 - 36)


def chapter_chip(d, step_text, label_text):
    end_x = pill(d, 315, 34, step_text, GOLD, DARK_TXT, size=20, px=18, py=9)
    d.text((end_x + 18, 41), label_text, font=fnt(24), fill=SLATE)


def draw_check(d, cx, cy, r=18, bg=GREEN, fg=DARK_TXT):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    d.line([(cx - r // 2 + 1, cy), (cx - 2, cy + r // 2 - 2), (cx + r // 2 + 1, cy - r // 2 + 2)], fill=fg, width=4)


def progress_bar(d, x, y, w, pct, color=CYAN, label=""):
    if label:
        d.text((x, y - 34), label, font=fnt(22, bold=False), fill=SLATE)
        pt = f"{int(pct)}%"
        tw = d.textlength(pt, font=fnt(24))
        d.text((x + w - tw, y - 36), pt, font=fnt(24), fill=WHITE)
    d.rounded_rectangle([x, y, x + w, y + 20], radius=10, fill=(30, 44, 72))
    fw = max(20, int(w * pct / 100.0))
    d.rounded_rectangle([x, y, x + fw, y + 20], radius=10, fill=color)


# ================= ACT 1: COLD OPEN =================

def s_cold_pain(path, st):
    img, d = backdrop()
    d.text((170, 145), "YOUR NOTES ARE SCATTERED EVERYWHERE...", font=fnt(50), fill=WHITE)
    cx1, cy1, cx2, cy2 = framed_window(d, "where-did-i-save-that.local", "CHAOS", dark=True, x1=170, y1=235, x2=1750, y2=880)

    cards = [
        (cx1 + 10, cy1 + 20, "14 PDFs in Downloads", "Which version had the quote?", RED),
        (cx1 + 520, cy1 + 20, "22 Google Docs", "Buried across 6 folders", AMBER),
        (cx1 + 1030, cy1 + 20, "9 YouTube Links", "Never re-watched again", VIOLET),
        (cx1 + 10, cy1 + 250, "Random Phone Notes", "Zero search context", BLUE),
        (cx1 + 520, cy1 + 250, "Old Meeting Recaps", "Action items forgotten", CYAN),
        (cx1 + 1030, cy1 + 250, "Saved Web Articles", "50 open browser tabs", RED),
    ]
    for x, y, h, s, col in cards:
        d.rounded_rectangle([x, y, x + 465, y + 185], radius=20, fill=(22, 32, 56), outline=col, width=3)
        d.text((x + 28, y + 40), h, font=fnt(30), fill=WHITE)
        d.text((x + 28, y + 98), s, font=fnt(24, bold=False), fill=SLATE)

    progress_bar(d, cx1, cy2 - 46, cx2 - cx1, 18 if st == 0 else 0, color=RED, label="KNOWLEDGE YOU CAN ACTUALLY FIND")
    if st >= 1:
        d.line([(540, 770), (1380, 320)], fill=RED, width=18)
        d.rounded_rectangle([470, 760, 1450, 862], radius=51, fill=RED)
        txt = "STOP DIGGING THROUGH 50 FILES"
        tw = d.textlength(txt, font=fnt(40))
        d.text(((W - tw) / 2, 787), txt, font=fnt(40), fill=WHITE)
    img.save(path)


def s_cold_fix(path, st):
    img, d = backdrop()
    pill(d, 710, 115, "THE 100% FREE SECOND BRAIN", CYAN, DARK_TXT, size=25, px=28, py=12)
    title = "50 SOURCES  ->  1 SMART BRAIN"
    tw = d.textlength(title, font=fnt(62))
    d.text(((W - tw) / 2, 195), title, font=fnt(62), fill=WHITE)

    nodes = [
        (190, "YOUR FILES", "PDFs, Docs, notes,\nYouTube & web URLs", BLUE),
        (730, "NOTEBOOKLM", "Connects only YOUR\nverified sources", VIOLET),
        (1270, "INSTANT BRAIN", "Cited answers, FAQs\n& Audio Overviews", GREEN),
    ]
    for i, (nx, lbl, sub, col) in enumerate(nodes):
        if i <= st:
            d.rounded_rectangle([nx, 360, nx + 460, 700], radius=32, fill=WIN_BG, outline=col, width=5)
            d.rounded_rectangle([nx + 36, 400, nx + 300, 456], radius=16, fill=col)
            d.text((nx + 58, 412), lbl, font=fnt(24), fill=DARK_TXT if col == GREEN else WHITE)
            d.text((nx + 38, 498), sub, font=fnt(40), fill=WHITE)
            if i > 0:
                px = nx - 80
                d.line([(px, 530), (nx, 530)], fill=GOLD, width=10)
                d.polygon([(nx - 18, 508), (nx + 4, 530), (nx - 18, 552)], fill=GOLD)

    progress_bar(d, 190, 820, 1540, 35 if st == 0 else (72 if st == 1 else 100), color=GREEN, label="ALL YOUR KNOWLEDGE SEARCHABLE IN 10 MINUTES")
    img.save(path)


def s_cold_why_better(path, st):
    img, d = backdrop()
    d.rounded_rectangle([240, 200, 880, 850], radius=36, fill=WIN_BG, outline=BORDER, width=4)
    pill(d, 300, 255, "GENERIC AI CHAT", AMBER, DARK_TXT, size=24, px=22, py=10)
    d.text((300, 345), "GUESSES", font=fnt(72), fill=SLATE)
    d.text((300, 430), "FROM THE WEB", font=fnt(52), fill=MUTED)
    d.text((300, 565), "- Mixes in outside rumors", font=fnt(29, bold=False), fill=SLATE)
    d.text((300, 620), "- Forgets older uploaded docs", font=fnt(29, bold=False), fill=SLATE)
    d.text((300, 675), "- Hard to verify claims", font=fnt(29, bold=False), fill=SLATE)

    d.rounded_rectangle([1040, 200, 1680, 850], radius=36, fill=(14, 34, 44), outline=CYAN, width=6)
    pill(d, 1100, 255, "GOOGLE NOTEBOOKLM", CYAN, DARK_TXT, size=24, px=22, py=10)
    d.text((1100, 345), "100% FREE", font=fnt(76), fill=GOLD)
    d.text((1100, 440), "SOURCE-GROUNDED", font=fnt(48), fill=WHITE)
    d.text((1100, 565), "+ Answers ONLY from your files", font=fnt(29, bold=False), fill=WHITE)
    d.text((1100, 620), "+ Clickable [1] [2] citations", font=fnt(29, bold=False), fill=CYAN)
    d.text((1100, 675), "+ Up to 50 sources per notebook", font=fnt(29, bold=False), fill=GREEN)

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
        "NotebookLM uses your Google account. Still avoid uploading passwords,",
        "government IDs, bank credentials, or restricted company files.",
        "Always check inline source citations for critical decisions.",
    ]
    y = 400
    for ln in lines:
        lw = d.textlength(ln, font=fnt(34, bold=False))
        d.text(((W - lw) / 2, y), ln, font=fnt(34, bold=False), fill=(195, 195, 195))
        y += 66
    img.save(path)


# ================= ACT 2: PRACTICAL WALKTHROUGH =================

def s_step1_create(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 1 OF 5", "Create One Focused Notebook Per Topic")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  My Notebooks", "CREATE", dark=True)

    d.text((cx1, cy1 + 10), "One topic per notebook = sharper answers, zero noise:", font=fnt(36), fill=WHITE)
    nbs = [
        ("CLIENT RESEARCH", "Proposals, call notes, PDFs", "18 sources", CYAN),
        ("EXAM / STUDY VAULT", "Chapters, slides, past papers", "24 sources", VIOLET),
        ("CAREER & PROJECTS", "Resumes, playbooks, SOPs", "12 sources", GREEN),
    ]
    x = cx1
    cw = (cx2 - cx1 - 60) // 3
    for i, (name, sub, cnt, col) in enumerate(nbs):
        hi = i == st or st >= 3
        d.rounded_rectangle([x, cy1 + 115, x + cw, cy1 + 490], radius=26, fill=(22, 32, 56), outline=col if hi else BORDER, width=5 if hi else 2)
        pill(d, x + 32, cy1 + 158, cnt, col, DARK_TXT if col in (CYAN, GREEN) else WHITE, size=20, px=16, py=7)
        d.text((x + 32, cy1 + 245), name, font=fnt(34), fill=WHITE)
        d.text((x + 32, cy1 + 312), sub, font=fnt(26, bold=False), fill=SLATE)
        x += cw + 30

    d.rounded_rectangle([cx1, cy2 - 115, cx2, cy2 - 18], radius=18, fill=(10, 20, 38), outline=RED, width=3)
    d.text((cx1 + 36, cy2 - 82), "Mistake to avoid: Do NOT dump unrelated work, personal & study files into one notebook!", font=fnt(26), fill=GOLD)
    img.save(path)


def s_step2_sources(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 2 OF 5", "Add Mixed Sources (Up to 50 Free!)")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Add Sources", "SOURCES", dark=False)
    d.text((cx1, cy1 + 6), "Combine every format inside one searchable hub:", font=fnt(36), fill=DARK_TXT)

    sources = [
        ("PDF & TXT", "Research papers, books, contracts", BLUE),
        ("GOOGLE DOCS / SLIDES", "Import straight from Google Drive", GREEN),
        ("YOUTUBE URLS", "Indexes video transcripts automatically", RED),
        ("COPIED NOTES & WEBSITES", "Paste emails, briefs, or article links", VIOLET),
    ]
    y = cy1 + 88
    for i, (tag, desc, col) in enumerate(sources):
        hi = i <= st
        d.rounded_rectangle([cx1, y, cx2, y + 114], radius=20, fill=WHITE, outline=col if hi else (204, 214, 232), width=5 if hi else 2)
        pill(d, cx1 + 28, y + 31, tag, col, DARK_TXT if col == GREEN else WHITE, size=21, px=18, py=8)
        d.text((cx1 + 420, y + 38), desc, font=fnt(28, bold=False), fill=DARK_TXT if hi else MUTED)
        if hi:
            draw_check(d, cx2 - 58, y + 57, r=20, bg=GREEN, fg=DARK_TXT)
        y += 136
    img.save(path)


def s_step3_query(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 3 OF 5", "Ask Cross-Document Questions with Citations")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Chat", "CITED Q&A", dark=True)

    # Prompt bar
    d.rounded_rectangle([cx1, cy1 + 12, cx2, cy1 + 128], radius=20, fill=(24, 36, 66), outline=GOLD, width=4)
    pill(d, cx1 + 24, cy1 + 42, "YOU ASK", GOLD, DARK_TXT, size=20, px=16, py=6)
    d.text((cx1 + 175, cy1 + 48), '"Compare deadlines and pricing across ALL my uploaded PDFs & meeting notes."', font=fnt(28), fill=WHITE)

    # Cited AI answer card
    d.rounded_rectangle([cx1, cy1 + 165, cx2, cy2 - 20], radius=24, fill=(12, 26, 40), outline=CYAN, width=4)
    pill(d, cx1 + 32, cy1 + 198, "GROUNDED ANSWER  •  CLICK ANY BADGE", CYAN, DARK_TXT, size=20, px=16, py=7)

    answers = [
        ("Vendor A quoted Rs 48,000/yr with 30-day renewal notice.", "[1] Contract.pdf"),
        ("Team meeting moved launch deadline to Jan 18, 2027.", "[2] Notes_Dec.doc"),
        ("Client approved phase-1 budget during kickoff call.", "[3] Call_YT.url"),
    ]
    ay = cy1 + 278
    for i, (txt, badge) in enumerate(answers):
        hi = i <= st
        d.rounded_rectangle([cx1 + 32, ay, cx2 - 32, ay + 96], radius=16, fill=(20, 38, 60), outline=GREEN if hi else BORDER, width=3 if hi else 2)
        d.text((cx1 + 60, ay + 30), txt, font=fnt(27, bold=False), fill=WHITE if hi else MUTED)
        pill(d, cx2 - 290, ay + 24, badge, BLUE if hi else (42, 56, 86), WHITE, size=19, px=14, py=7)
        ay += 118
    img.save(path)


def s_step4_studio(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 4 OF 5", "One-Click Studio Outputs (+ AI Podcast!)")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Studio Panel", "STUDIO", dark=True)

    d.text((cx1, cy1 + 12), "Generate finished study & work assets in a single click:", font=fnt(36), fill=WHITE)
    tools = [
        ("AUDIO OVERVIEW", "Turns all your notes into\na realistic 2-host podcast\nyou can listen to anywhere!", GOLD),
        ("STUDY GUIDE & FAQ", "Auto-builds Q&A cards,\nkey terms & review quizzes\nfrom your exact sources.", CYAN),
        ("BRIEFING DOC", "Exports a polished 1-page\nexecutive summary ready\nto share with your team.", GREEN),
    ]
    x = cx1
    cw = (cx2 - cx1 - 60) // 3
    for i, (h, sub, c) in enumerate(tools):
        hi = i == st or st >= 3
        d.rounded_rectangle([x, cy1 + 115, x + cw, cy1 + 505], radius=26, fill=(22, 32, 56), outline=c if hi else BORDER, width=5 if hi else 2)
        pill(d, x + 32, cy1 + 158, h, c, DARK_TXT, size=22, px=18, py=8)
        d.text((x + 32, cy1 + 258), sub, font=fnt(29, bold=False), fill=WHITE if hi else SLATE)
        x += cw + 30

    d.rounded_rectangle([cx1, cy2 - 115, cx2, cy2 - 18], radius=18, fill=(14, 24, 44), outline=VIOLET, width=3)
    d.text((cx1 + 36, cy2 - 82), "Pro tip: Use 'Customize' on Audio Overview to focus on a specific chapter or interview!", font=fnt(26), fill=SLATE)
    img.save(path)


def s_step5_upkeep(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 5 OF 5", "Keep Your Second Brain Clean & Updated")
    cx1, cy1, cx2, cy2 = framed_window(d, "SECOND BRAIN HABITS  •  5 Minutes / Week", "HABITS", dark=False)

    habits = [
        ("1", "Name Files Clearly", "Use YYYY-MM_Topic_Name.pdf so inline citations immediately tell you which file & date won."),
        ("2", "Pin Your Best Answers", "Save high-value AI summaries as Notes inside NotebookLM — then convert them back into a source."),
        ("3", "Drop New Files Weekly", "Pair with Part 2 (Auto-Save Gmail Attachments to Drive) so fresh PDFs are always ready to add."),
    ]
    y = cy1 + 34
    for i, (n, h, b) in enumerate(habits):
        hi = i <= st
        d.rounded_rectangle([cx1, y, cx2, y + 176], radius=22, fill=WHITE, outline=CYAN if hi else (204, 214, 232), width=5 if hi else 2)
        if i < st:
            draw_check(d, cx1 + 66, y + 88, r=30, bg=GREEN, fg=DARK_TXT)
        else:
            d.ellipse([cx1 + 34, y + 56, cx1 + 98, y + 120], fill=BLUE if hi else MUTED)
            d.text((cx1 + 56, y + 68), n, font=fnt(34), fill=WHITE)
        d.text((cx1 + 130, y + 32), h, font=fnt(38), fill=DARK_TXT)
        d.text((cx1 + 130, y + 92), b, font=fnt(25, bold=False), fill=(68, 78, 106))
        y += 206
    img.save(path)


# ================= ACT 3: LIVE PROOF & BRIDGE =================

def s_live_proof(path, st):
    img, d = backdrop()
    chapter_chip(d, "LIVE RESULT", "50 Scattered Files -> 1 Instant Second Brain")

    d.rounded_rectangle([96, 155, 820, 920], radius=28, fill=WIN_BG, outline=RED, width=4)
    pill(d, 140, 198, "BEFORE  •  SCATTERED", RED, WHITE, size=22)
    items = ["14 PDFs in Downloads", "22 Docs across folders", "9 unsaved YouTube links", "5 messy meeting notes"]
    y = 305
    for it in items:
        d.rounded_rectangle([140, y, 770, y + 92], radius=16, fill=(44, 22, 34))
        d.text((178, y + 28), it, font=fnt(30, bold=False), fill=(255, 190, 196))
        y += 116
    d.rounded_rectangle([140, 790, 770, 864], radius=16, fill=(64, 22, 30))
    d.text((178, 810), "Search time: Hours every week", font=fnt(30), fill=WHITE)

    d.line([(820, 540), (930, 540)], fill=GOLD, width=14)
    d.polygon([(912, 514), (942, 540), (912, 566)], fill=GOLD)

    d.rounded_rectangle([942, 155, 1824, 920], radius=28, fill=LIGHT_WIN, outline=CYAN, width=5)
    pill(d, 988, 196, "AFTER  •  NOTEBOOKLM", CYAN, DARK_TXT, size=22)
    wins = [
        ("Ask across ALL 50 sources at once", "[1][2][3]"),
        ("Click citations to verify exact quotes", "EXACT"),
        ("1-click Study Guide, FAQ & Briefing", "STUDIO"),
        ("2-host Audio Overview podcast", "AUDIO"),
    ]
    by = 305
    for txt, badge in wins:
        d.rounded_rectangle([988, by, 1778, by + 92], radius=16, fill=WHITE, outline=(204, 222, 234), width=2)
        draw_check(d, 1026, by + 46, r=17, bg=GREEN, fg=DARK_TXT)
        d.text((1062, by + 28), txt, font=fnt(27, bold=False), fill=DARK_TXT)
        pill(d, 1608, by + 25, badge, (224, 242, 254), BLUE, size=18, px=14, py=6)
        by += 116
    d.rounded_rectangle([988, 790, 1778, 864], radius=16, fill=GREEN)
    d.text((1175, 810), "Cost: Rs 0 / Month Forever!", font=fnt(30), fill=DARK_TXT)
    img.save(path)


def s_outro_bridge(path, st):
    img, d = backdrop()
    title = "KEEP BUILDING YOUR FREE AI WORKFLOW"
    tw = d.textlength(title, font=fnt(52))
    d.text(((W - tw) / 2, 125), title, font=fnt(52), fill=WHITE)

    cards = [
        (160, "WATCH PREVIOUS  •  VIDEO #4", "Summarize 84-Page PDFs FREE with AI", "Includes 30-second fact-check routine", CYAN),
        (1000, "COMING NEXT  •  VIDEO #6", "Clean Messy Google Sheets with AI", "Fix names, phone numbers & dates fast", VIOLET),
    ]
    for x, kicker, head, sub, col in cards:
        d.rounded_rectangle([x, 255, x + 760, 735], radius=32, fill=WIN_BG, outline=col, width=5)
        pill(d, x + 44, 305, kicker, col, DARK_TXT if col == CYAN else WHITE, size=22, px=22, py=10)
        d.text((x + 44, 405), head, font=fnt(34), fill=WHITE)
        d.text((x + 44, 476), sub, font=fnt(28, bold=False), fill=SLATE)
        d.rounded_rectangle([x + 44, 590, x + 310, 660], radius=35, fill=GOLD)
        d.text((x + 86, 609), "AutoFlow AI", font=fnt(26), fill=DARK_TXT)

    d.rounded_rectangle([430, 815, 1490, 925], radius=55, fill=GREEN)
    cta = "LIKE  •  COMMENT YOUR NOTEBOOK TOPIC  •  SUBSCRIBE"
    cw = d.textlength(cta, font=fnt(30))
    d.text(((W - cw) / 2, 852), cta, font=fnt(30), fill=DARK_TXT)
    img.save(path)


SCENES = [
    {
        "chapter": "Intro: Stop Digging Through Scattered Files",
        "draw": s_cold_pain,
        "states": [0, 1],
        "narration": (
            "PDFs buried in Downloads, meeting notes spread across Google Docs, saved YouTube links you never revisit—"
            "finding one exact detail can eat half an hour. What if you could connect all fifty of those files into one "
            "free personal AI brain that answers only from your own notes, with clickable proof?"
        ),
    },
    {
        "chapter": None,
        "draw": s_cold_fix,
        "states": [0, 1, 2],
        "narration": (
            "That is exactly what Google NotebookLM lets you build in under ten minutes for zero rupees. "
            "Drop in your PDFs, Docs, links, and notes—and turn them into instant cited answers, study guides, "
            "and even a two-host audio podcast."
        ),
    },
    {
        "chapter": None,
        "draw": s_cold_why_better,
        "states": [0],
        "narration": (
            "Unlike regular AI chat that guesses from the open web, NotebookLM stays strictly grounded in your uploaded sources "
            "and cites the exact passage for every answer—holding up to fifty sources per notebook on the free plan."
        ),
    },
    {
        "chapter": None,
        "draw": s_disclaimer,
        "states": [0],
        "narration": (
            "Quick privacy reminder: avoid uploading passwords, government IDs, bank details, or restricted confidential files, "
            "and always click citations to verify important facts."
        ),
    },
    {
        "chapter": "Step 1: Create One Focused Notebook Per Topic",
        "draw": s_step1_create,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step one is creating one focused notebook for each topic—like Client Research, Exam Prep, or Career Vault. "
            "Here is the biggest beginner mistake to avoid: do not dump unrelated personal, work, and study files into one giant notebook. "
            "Tighter topics give you dramatically cleaner, more accurate answers."
        ),
    },
    {
        "chapter": "Step 2: Add Up to 50 Mixed Sources (Free)",
        "draw": s_step2_sources,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step two is loading up your sources. Inside one notebook, you can freely mix PDFs and text files, "
            "Google Docs and Slides pulled straight from Drive, YouTube video links whose transcripts are indexed automatically, "
            "and copied notes or web articles—up to fifty sources completely free."
        ),
    },
    {
        "chapter": "Step 3: Ask Cross-Document Questions with Citations",
        "draw": s_step3_query,
        "states": [0, 1, 2],
        "narration": (
            "Step three is asking questions that connect across all your files at once. For example: "
            "compare deadlines and pricing across every uploaded PDF and meeting note. "
            "NotebookLM replies with small clickable number badges—click any badge to jump directly to the exact highlighted line "
            "in the original source file."
        ),
    },
    {
        "chapter": "Step 4: One-Click Studio Outputs (+ AI Podcast!)",
        "draw": s_step4_studio,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step four is opening the Studio panel to generate finished assets in one click. "
            "Turn all your sources into a structured Study Guide, FAQ, or one-page Briefing Doc—or generate an Audio Overview, "
            "which turns your dry notes into a realistic two-host podcast you can listen to while commuting. "
            "Use Customize to focus the hosts on one specific topic."
        ),
    },
    {
        "chapter": "Step 5: Weekly 5-Minute Upkeep Habits",
        "draw": s_step5_upkeep,
        "states": [0, 1, 2],
        "narration": (
            "Step five keeps your second brain sharp long term. First, name files clearly with a date prefix so citations stay obvious. "
            "Second, pin your best answers as saved notes inside NotebookLM so you never lose great insights. "
            "And third, drop fresh PDFs in once a week—especially if you set up Part Two to auto-save Gmail attachments straight to Drive."
        ),
    },
    {
        "chapter": "Live Result: 50 Scattered Files -> 1 Second Brain",
        "draw": s_live_proof,
        "states": [0],
        "narration": (
            "Here is the transformation. Fifty scattered PDFs, docs, YouTube links, and notes become one fast, cited second brain "
            "with instant cross-document search, study guides, briefing docs, and audio overviews—all for zero rupees a month."
        ),
    },
    {
        "chapter": None,
        "draw": s_outro_bridge,
        "states": [0],
        "narration": (
            "If you missed Video Four on summarizing eighty-page PDFs with a thirty-second fact-check routine, click it on the left. "
            "Subscribe to AutoFlow AI for Video Six next, where we use Google Sheets and AI to clean messy names, phone numbers, and dates fast. "
            "Comment below what topic you are building your first NotebookLM brain for!"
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

    print("2/3 rendering 1080p NotebookLM-themed framed scenes...")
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
    title = "Build a FREE Second Brain in NotebookLM (10 Min)"
    description = (
        "Stop digging through scattered PDFs, Google Docs, YouTube links, and meeting notes! "
        "Learn how to build a free, source-grounded personal knowledge base in Google NotebookLM in 10 minutes—"
        "with clickable citations, study guides, briefing docs, and 2-host AI podcasts.\n\n"
        f"Chapters:\n{chap_lines}\n\n"
        "Free tool used:\n"
        "- NotebookLM: https://notebooklm.google.com\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#notebooklm #secondbrain #freeaitools #productivity #aiautomation"
    )
    tags = [
        "notebooklm tutorial", "build a second brain free", "personal knowledge base ai",
        "google notebooklm guide", "notebooklm audio overview", "free ai tools",
        "productivity hacks", "autoflow ai",
    ]
    meta = {
        "title": title,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "long",
        "voice": VOICE,
        "style": "notebooklm-indigo-cyan-v5",
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}.** {sc['narration']}\n" for i, sc in enumerate(SCENES)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (long — Video #5)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files: video.mp4, thumbnail.jpg\n\n"
        f"End Screen (last 20s):\n"
        f"- Link Video #4 (Summarize Long PDFs FREE with AI)\n\n"
        f"Pinned comment:\n"
        f"What topic are you building your first NotebookLM second brain for — work, study, research, or content ideas?\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} ({t0:.1f}s / {t0/60:.2f} min)")


if __name__ == "__main__":
    main()
