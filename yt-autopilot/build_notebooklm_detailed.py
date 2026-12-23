"""Build COMPLETE, DETAILED ~6-minute Video #5:
'Build a FREE Second Brain in NotebookLM (Full Step-by-Step Guide)'

Combines:
- Stunning 3D glassmorphic hero intro (notebooklm_second_brain_hub)
- Deep, thorough, beginner-friendly framed UI walkthrough (12 rich scenes!)
- Covers EVERY real click, checkbox, prompt, citation check, Studio tool, Audio Overview Customize,
  Notes -> Convert to Source trick, and live end-to-end example!
- Andrew's warm creator voice (en-US-AndrewMultilingualNeural, +2%, PAD=0.32s, loudnorm -17 LUFS)
- Saves as video_detailed.mp4 + upload_checklist_detailed.txt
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
ART = Path(r"C:\Users\UshaKiranAlluri\.gemini\antigravity\brain\7f43dfc9-0501-40c2-8b55-caaa381616bb")
OUT = S.OUT_DIR / "2026-12-23_notebooklm-second-brain_long"
WORK = OUT / "work_detailed"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+2%"
PAD = 0.32

# AutoFlow AI Indigo-Cyan Second Brain Palette
BG = (9, 14, 28)
GRID = (20, 32, 54)
WIN_BG = (15, 22, 42)
WIN_BAR = (24, 34, 62)
BORDER = (52, 74, 114)
WHITE = (255, 255, 255)
SLATE = (192, 206, 228)
MUTED = (132, 152, 184)
CYAN = (34, 211, 238)
VIOLET = (139, 92, 246)
BLUE = (59, 130, 246)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
RED = (239, 68, 68)
AMBER = (245, 158, 11)
LIGHT_WIN = (245, 248, 252)
DARK_TXT = (16, 22, 40)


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
    waf = d.textlength("AUTOFLOW ", font=fnt(24))
    d.text((80 + waf, 42), "AI", font=fnt(24), fill=GOLD)
    return img, d


def pill(d, x, y, text, bg, fg=WHITE, size=22, px=20, py=9):
    f = fnt(size)
    tw = d.textlength(text, font=f)
    h = size + py * 2
    d.rounded_rectangle([x, y, x + tw + px * 2, y + h], radius=h // 2, fill=bg)
    d.text((x + px, y + py - 2), text, font=f, fill=fg)
    return x + tw + px * 2


def framed_window(d, url="notebooklm.google.com", badge="", dark=True, x1=108, y1=112, x2=1812, y2=982):
    d.rounded_rectangle([x1 + 12, y1 + 16, x2 + 12, y2 + 16], radius=28, fill=(5, 8, 16))
    body = WIN_BG if dark else LIGHT_WIN
    bar = WIN_BAR if dark else (228, 236, 246)
    border = BORDER if dark else (188, 202, 224)
    d.rounded_rectangle([x1, y1, x2, y2], radius=28, fill=body, outline=border, width=3)
    d.rounded_rectangle([x1, y1, x2, y1 + 64], radius=28, fill=bar)
    d.rectangle([x1, y1 + 36, x2, y1 + 64], fill=bar)
    for i, c in enumerate([RED, GOLD, GREEN]):
        d.ellipse([x1 + 26 + i * 28, y1 + 22, x1 + 42 + i * 28, y1 + 38], fill=c)
    d.rounded_rectangle([x1 + 130, y1 + 14, x2 - 260, y1 + 50], radius=12, fill=(9, 14, 28) if dark else WHITE)
    d.text((x1 + 154, y1 + 19), url, font=mono(21), fill=CYAN if dark else DARK_TXT)
    if badge:
        pill(d, x2 - 230, y1 + 13, badge, VIOLET, WHITE, size=18, px=16, py=6)
    return (x1 + 46, y1 + 92, x2 - 46, y2 - 34)


def chapter_chip(d, step_text, label_text):
    end_x = pill(d, 315, 34, step_text, GOLD, DARK_TXT, size=20, px=18, py=9)
    d.text((end_x + 18, 41), label_text, font=fnt(24), fill=SLATE)


def draw_check(d, cx, cy, r=18, bg=GREEN, fg=DARK_TXT):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    d.line([(cx - r // 2 + 1, cy), (cx - 2, cy + r // 2 - 2), (cx + r // 2 + 1, cy - r // 2 + 2)], fill=fg, width=4)


# ================= SCENES =================

def s_hero_3d(path, st):
    """Open with our crisp 3D glassmorphic render + clean lower-third title."""
    bg = Image.open(ART / "notebooklm_second_brain_hub_1798013487230.jpg").convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle([54, 34, 290, 80], radius=23, fill=(12, 20, 40), outline=CYAN, width=2)
    d.text((80, 42), "AUTOFLOW ", font=fnt(24), fill=WHITE)
    waf = d.textlength("AUTOFLOW ", font=fnt(24))
    d.text((80 + waf, 42), "AI", font=fnt(24), fill=GOLD)
    if st >= 1:
        pill(d, 64, H - 150, "FULL STEP-BY-STEP GUIDE  •  100% FREE", GOLD, DARK_TXT, size=26, px=28, py=12)
    bg.save(path)


def s_why_vs_chat(path, st):
    img, d = backdrop()
    chapter_chip(d, "OVERVIEW", "Why NotebookLM Beats Regular AI Chat")
    cx1, cy1, cx2, cy2 = framed_window(d, "COMPARISON  •  Regular Chat vs Source-Grounded", "WHY", dark=True)

    # Left: Regular AI chat
    d.rounded_rectangle([cx1, cy1 + 16, cx1 + 760, cy2 - 20], radius=24, fill=(26, 24, 42), outline=AMBER, width=4)
    pill(d, cx1 + 36, cy1 + 52, "REGULAR CHATGPT / GEMINI", AMBER, DARK_TXT, size=21, px=18, py=8)
    items_l = [
        "Searches open internet & training memory",
        "Mixes outside assumptions with your files",
        "Forgets earlier PDFs in long chats",
        "Hard to prove which line came from where",
        "Requires re-uploading docs constantly",
    ]
    y = cy1 + 140
    for txt in items_l:
        d.ellipse([cx1 + 40, y + 12, cx1 + 58, y + 30], fill=RED)
        d.text((cx1 + 78, y), txt, font=fnt(28, bold=False), fill=SLATE)
        y += 88

    # Right: NotebookLM
    rx = cx1 + 812
    d.rounded_rectangle([rx, cy1 + 16, cx2, cy2 - 20], radius=24, fill=(12, 34, 46), outline=CYAN, width=5)
    pill(d, rx + 36, cy1 + 52, "GOOGLE NOTEBOOKLM (FREE)", CYAN, DARK_TXT, size=21, px=18, py=8)
    items_r = [
        "Answers STRICTLY from your uploaded files",
        "Zero outside guesses — says when info is missing",
        "Up to 50 sources per notebook (free tier)",
        "Clickable [1] [2] inline citation quotes",
        "Builds Study Guides, FAQs & AI podcasts",
    ]
    y = cy1 + 140
    for i, txt in enumerate(items_r):
        hi = i <= st + 2
        draw_check(d, rx + 50, y + 18, r=16, bg=GREEN if hi else (38, 66, 82), fg=DARK_TXT)
        d.text((rx + 84, y), txt, font=fnt(28, bold=(i in (0, 3))), fill=WHITE if hi else MUTED)
        y += 88
    img.save(path)


def s_privacy_signup(path, st):
    img, d = backdrop()
    chapter_chip(d, "BEFORE YOU START", "Free Account Setup & Privacy Rules")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Free Sign-In", "SETUP", dark=False)

    d.text((cx1, cy1 + 8), "Sign in with any free Google account — no credit card, no waitlist.", font=fnt(34), fill=DARK_TXT)
    # Safe vs Never Upload split
    d.rounded_rectangle([cx1, cy1 + 84, cx1 + 760, cy2 - 16], radius=22, fill=WHITE, outline=GREEN, width=4)
    pill(d, cx1 + 32, cy1 + 116, "GREAT TO UPLOAD", GREEN, DARK_TXT, size=20, px=18, py=7)
    safes = [
        "Course textbooks, lecture slides & study PDFs",
        "Public reports, articles & YouTube talks",
        "Your own meeting notes & content outlines",
        "SOPs, playbooks & product documentation",
    ]
    y = cy1 + 200
    for s in safes:
        draw_check(d, cx1 + 48, y + 16, r=15, bg=GREEN, fg=DARK_TXT)
        d.text((cx1 + 80, y), s, font=fnt(26, bold=False), fill=DARK_TXT)
        y += 82

    rx = cx1 + 812
    d.rounded_rectangle([rx, cy1 + 84, cx2, cy2 - 16], radius=22, fill=(254, 244, 244), outline=RED, width=4)
    pill(d, rx + 32, cy1 + 116, "AVOID UPLOADING", RED, WHITE, size=20, px=18, py=7)
    nos = [
        "Passwords, API keys or recovery codes",
        "Bank statements, tax returns or card info",
        "Government IDs (Aadhaar, PAN, Passport)",
        "Private client NDAs without permission",
    ]
    y = cy1 + 200
    for n in nos:
        d.ellipse([rx + 36, y + 8, rx + 62, y + 34], fill=RED)
        d.text((rx + 80, y), n, font=fnt(26, bold=False), fill=DARK_TXT)
        y += 82
    img.save(path)


def s_step1_architect(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 1 OF 7", "Architect Focused Notebooks (Avoid the #1 Mistake)")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  My Notebooks", "STEP 1", dark=True)

    d.text((cx1, cy1 + 6), "Click  + Create New  and build 1 notebook per topic:", font=fnt(36), fill=WHITE)
    nbs = [
        ("CLIENT WORKSPACE", "2026-12_ClientA_Proposal.pdf\n2026-12_Kickoff_Notes.doc\n2026-12_Pricing_Sheet.pdf", "18 sources", CYAN),
        ("EXAM / STUDY VAULT", "Ch01_Intro_Slides.pdf\nCh02_Notes_Summary.txt\nLecture_04_YouTube.url", "24 sources", VIOLET),
        ("CAREER & CONTENT", "Resume_2026_Master.pdf\nScript_Templates.doc\nAudience_Feedback.txt", "12 sources", GREEN),
    ]
    x = cx1
    cw = (cx2 - cx1 - 60) // 3
    for i, (title, files, cnt, col) in enumerate(nbs):
        hi = i == st or st >= 3
        d.rounded_rectangle([x, cy1 + 88, x + cw, cy1 + 520], radius=24, fill=(22, 32, 56), outline=col if hi else BORDER, width=5 if hi else 2)
        pill(d, x + 28, cy1 + 122, cnt, col, DARK_TXT if col in (CYAN, GREEN) else WHITE, size=19, px=16, py=6)
        d.text((x + 28, cy1 + 186), title, font=fnt(30), fill=WHITE)
        d.line([(x + 28, cy1 + 236), (x + cw - 28, cy1 + 236)], fill=BORDER, width=2)
        d.text((x + 28, cy1 + 266), files, font=mono(20), fill=GOLD if hi else SLATE)
        x += cw + 30

    d.rounded_rectangle([cx1, cy2 - 140, cx2, cy2 - 14], radius=18, fill=(44, 18, 28), outline=RED, width=3)
    d.text((cx1 + 32, cy2 - 116), "#1 MISTAKE TO AVOID: THE 'EVERYTHING DRAWER'", font=fnt(24), fill=RED)
    d.text((cx1 + 32, cy2 - 74), "Never mix recipes, taxes, client contracts & exam notes in 1 notebook. Name files YYYY-MM_Topic for clear citations!", font=fnt(24, bold=False), fill=WHITE)
    img.save(path)


def s_step2_sources(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 2 OF 7", "Add All 4 Source Types (+ Scanned PDF & Re-Sync Tips)")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Add Sources (Up to 50 Free)", "STEP 2", dark=False)

    sources = [
        ("PDF & TXT", "Up to 500,000 words per source! Scanned PDF? Right-click in Drive -> Open with Google Docs for free OCR.", BLUE),
        ("GOOGLE DOCS & SLIDES", "Import straight from Drive. Pro tip: If you edit the Doc later, click 'Sync with Drive' to refresh it!", GREEN),
        ("YOUTUBE URLS", "Paste any public YouTube lecture or podcast with captions — NotebookLM indexes the full transcript.", RED),
        ("WEB URLS & PASTED TEXT", "Drop blog articles, emails, or raw copied notes. Great for building a permanent briefing vault.", VIOLET),
    ]
    y = cy1 + 14
    for i, (tag, body, col) in enumerate(sources):
        hi = i == st or st >= 4
        d.rounded_rectangle([cx1, y, cx2, y + 148], radius=20, fill=WHITE, outline=col if hi else (204, 214, 232), width=5 if hi else 2)
        pill(d, cx1 + 28, y + 26, tag, col, DARK_TXT if col == GREEN else WHITE, size=20, px=16, py=6)
        # Word-wrap simple 2 lines manually using font metrics
        d.text((cx1 + 28, y + 80), body, font=fnt(24, bold=False), fill=DARK_TXT if hi else MUTED)
        if hi:
            draw_check(d, cx2 - 54, y + 52, r=19, bg=GREEN, fg=DARK_TXT)
        y += 168
    img.save(path)


def s_step3_checkboxes(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 3 OF 7", "Use Source Checkboxes (Pro Feature Most Miss!)")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Left Sources Panel", "PRO TIP", dark=True)

    # Left panel: Source checkboxes
    d.rounded_rectangle([cx1, cy1 + 12, cx1 + 560, cy2 - 16], radius=22, fill=(18, 28, 52), outline=CYAN, width=4)
    d.text((cx1 + 30, cy1 + 42), "Sources (4 of 6 selected)", font=fnt(28), fill=WHITE)
    files = [
        ("Vendor_A_Quote.pdf", True),
        ("Vendor_B_Quote.pdf", True),
        ("Old_2024_Budget.pdf", False),
        ("Kickoff_Meeting.doc", True),
        ("YouTube_Review.url", False),
        ("Client_Requirements.pdf", True),
    ]
    y = cy1 + 106
    for i, (fn, checked) in enumerate(files):
        act = checked if st == 0 else (i in (0, 1))
        d.rounded_rectangle([cx1 + 26, y, cx1 + 534, y + 68], radius=12, fill=(28, 44, 76) if act else (18, 26, 46))
        if act:
            draw_check(d, cx1 + 60, y + 34, r=14, bg=CYAN, fg=DARK_TXT)
        else:
            d.rounded_rectangle([cx1 + 46, y + 20, cx1 + 74, y + 48], radius=6, outline=MUTED, width=2)
        d.text((cx1 + 92, y + 18), fn, font=mono(22), fill=WHITE if act else MUTED)
        y += 84

    # Right explanation card
    rx = cx1 + 606
    d.rounded_rectangle([rx, cy1 + 12, cx2, cy2 - 16], radius=22, fill=(22, 30, 54), outline=GOLD, width=4)
    pill(d, rx + 36, cy1 + 52, "WHY CHECKBOXES CHANGE EVERYTHING", GOLD, DARK_TXT, size=20, px=18, py=7)
    pts = [
        ("Uncheck outdated files", "Exclude Old_2024_Budget.pdf so old numbers never pollute today's answer."),
        ("Isolate 2 PDFs to compare", "Check ONLY Vendor_A & Vendor_B to get a razor-sharp head-to-head table."),
        ("Check all 50 for synthesis", "Select every source when asking for big-picture themes or a final study guide."),
    ]
    py = cy1 + 148
    for i, (h, s) in enumerate(pts):
        d.text((rx + 36, py), f"{i+1}. {h}", font=fnt(32), fill=CYAN if i == st else WHITE)
        d.text((rx + 66, py + 48), s, font=fnt(24, bold=False), fill=SLATE)
        py += 155
    img.save(path)


def s_step4_prompts(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 4 OF 7", "3 Exact Copy-Paste Prompts That Work Every Time")
    cx1, cy1, cx2, cy2 = framed_window(d, "PROMPT LIBRARY  •  Pause & Copy These", "PROMPTS", dark=True)

    prompts = [
        ("PROMPT 1 — COMPARE", '"Compare pricing, deadlines, and deliverables across all selected sources in a clean table. Cite the exact source name for every row."', BLUE),
        ("PROMPT 2 — FIND GAPS", '"Where do these documents disagree, contradict each other, or leave a requirement unclear? Quote both passages side by side."', GOLD),
        ("PROMPT 3 — ACTION PLAN", '"Turn these sources into a prioritized 7-day action checklist. If any date or owner is missing, write NOT FOUND — do not guess."', GREEN),
    ]
    y = cy1 + 24
    for i, (tag, text, col) in enumerate(prompts):
        hi = i == st or st >= 3
        d.rounded_rectangle([cx1, y, cx2, y + 206], radius=22, fill=(22, 32, 56), outline=col if hi else BORDER, width=5 if hi else 2)
        pill(d, cx1 + 32, y + 24, tag, col, DARK_TXT if col in (GOLD, GREEN) else WHITE, size=20, px=16, py=6)
        # Split into 2 clean lines so nothing clips
        words = text.split()
        mid = len(words) // 2 + 1
        d.text((cx1 + 32, y + 84), " ".join(words[:mid]), font=fnt(27, bold=hi), fill=WHITE if hi else SLATE)
        d.text((cx1 + 32, y + 128), " ".join(words[mid:]), font=fnt(27, bold=hi), fill=WHITE if hi else SLATE)
        y += 234
    img.save(path)


def s_step5_citations(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 5 OF 7", "Verify Every Answer in 1 Click Using Inline Citations")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Source Verification", "VERIFY", dark=False)

    # Left: Original Source passage highlighted
    d.rounded_rectangle([cx1, cy1 + 14, cx1 + 740, cy2 - 16], radius=20, fill=WHITE, outline=BLUE, width=4)
    pill(d, cx1 + 28, cy1 + 42, "SOURCE VIEWER  •  Vendor_A.pdf (Page 12)", BLUE, WHITE, size=18, px=14, py=6)
    lines = [
        ("Section 4.1 — Subscription & Renewal Terms", False),
        ("The annual license fee is fixed at Rs 48,000 for 12 months.", True),
        ("Client may opt out with 30 days written notice before renewal.", True),
        ("Standard onboarding SLA is 5 business days after signature.", False),
    ]
    ly = cy1 + 128
    for txt, hl in lines:
        if hl:
            d.rounded_rectangle([cx1 + 24, ly - 10, cx1 + 716, ly + 52], radius=10, fill=(254, 240, 138))
        d.text((cx1 + 34, ly + 2), txt, font=fnt(23, bold=hl), fill=DARK_TXT)
        ly += 92

    # Right: AI Answer with clickable [1] badge
    rx = cx1 + 790
    d.rounded_rectangle([rx, cy1 + 14, cx2, cy2 - 16], radius=20, fill=(16, 26, 48), outline=CYAN, width=4)
    pill(d, rx + 28, cy1 + 42, "CHAT ANSWER  •  CLICK [1]", CYAN, DARK_TXT, size=18, px=14, py=6)
    d.text((rx + 28, cy1 + 124), "Annual fee is Rs 48,000 fixed,", font=fnt(30), fill=WHITE)
    d.text((rx + 28, cy1 + 170), "with 30-day renewal notice.", font=fnt(30), fill=WHITE)
    pill(d, rx + 28, cy1 + 246, "[1] Vendor_A.pdf  •  p.12", GOLD, DARK_TXT, size=22, px=18, py=8)
    d.text((rx + 28, cy1 + 340), "Clicking [1] opens the exact", font=fnt(26, bold=False), fill=SLATE)
    d.text((rx + 28, cy1 + 382), "highlighted paragraph on the left!", font=fnt(26, bold=False), fill=GREEN)

    # Gold connector line from [1] badge to highlighted quote
    d.line([(rx + 24, cy1 + 270), (cx1 + 722, cy1 + 245)], fill=GOLD, width=8)
    img.save(path)


def s_step6_studio(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 6 OF 7", "Master the Studio Panel (+ Audio Overview Podcast!)")
    cx1, cy1, cx2, cy2 = framed_window(d, "notebooklm.google.com  •  Studio Outputs", "STUDIO", dark=True)

    cards = [
        ("STUDY GUIDE", "Auto-generates short-answer\nquestions, essay prompts &\na glossary of key terms.", CYAN),
        ("FAQ & BRIEFING DOC", "1-click executive summary\nready to copy into Google\nDocs or email to your boss.", GREEN),
        ("TIMELINE", "Pulls every date & milestone\nfrom all 50 files and sorts\nthem chronologically!", VIOLET),
        ("AUDIO OVERVIEW", "Creates a 2-host AI podcast!\nClick 'Customize' to steer\nfocus, length & audience.", GOLD),
    ]
    cw = (cx2 - cx1 - 36) // 2
    ch = 265
    coords = [(cx1, cy1 + 16), (cx1 + cw + 36, cy1 + 16), (cx1, cy1 + 308), (cx1 + cw + 36, cy1 + 308)]
    for i, ((x, y), (h, sub, c)) in enumerate(zip(coords, cards)):
        hi = i == st or st >= 4
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=24, fill=(22, 32, 56), outline=c if hi else BORDER, width=5 if hi else 2)
        pill(d, x + 32, y + 32, h, c, DARK_TXT if c in (CYAN, GREEN, GOLD) else WHITE, size=22, px=18, py=8)
        d.text((x + 32, y + 108), sub, font=fnt(28, bold=False), fill=WHITE if hi else SLATE)

    d.rounded_rectangle([cx1, cy2 - 110, cx2, cy2 - 14], radius=18, fill=(14, 24, 44), outline=GOLD, width=3)
    d.text((cx1 + 32, cy2 - 78), "Pro tip for Audio Overview: Tell 'Customize' -> 'Explain simply for a beginner in 5 minutes!'", font=fnt(26), fill=GOLD)
    img.save(path)


def s_step7_notes_upkeep(path, st):
    img, d = backdrop()
    chapter_chip(d, "STEP 7 OF 7", "Convert Best Answers Back Into Permanent Sources")
    cx1, cy1, cx2, cy2 = framed_window(d, "SECOND BRAIN WORKFLOW  •  Weekly 5-Min Habit", "STEP 7", dark=False)

    steps = [
        ("1", "Pin Best Answers as Notes", "Whenever NotebookLM gives a killer comparison table or checklist, click 'Save to note' so it never disappears."),
        ("2", "Click 'Convert to Source'", "Turns your saved summary into a clean permanent source — making your notebook smarter every week!"),
        ("3", "Pair With Part 2 (Gmail -> Drive)", "Use our Drive Attachment Saver so new PDFs land automatically in Google Drive — ready to drop in weekly."),
    ]
    y = cy1 + 34
    for i, (n, h, b) in enumerate(steps):
        hi = i <= st
        d.rounded_rectangle([cx1, y, cx2, y + 178], radius=22, fill=WHITE, outline=GREEN if hi else (204, 214, 232), width=5 if hi else 2)
        if i < st:
            draw_check(d, cx1 + 66, y + 89, r=30, bg=GREEN, fg=DARK_TXT)
        else:
            d.ellipse([cx1 + 34, y + 57, cx1 + 98, y + 121], fill=BLUE if hi else MUTED)
            d.text((cx1 + 56, y + 69), n, font=fnt(34), fill=WHITE)
        d.text((cx1 + 130, y + 32), h, font=fnt(36), fill=DARK_TXT)
        d.text((cx1 + 130, y + 92), b, font=fnt(24, bold=False), fill=(68, 78, 106))
        y += 210
    img.save(path)


def s_live_walkthrough(path, st):
    img, d = backdrop()
    chapter_chip(d, "COMPLETE EXAMPLE", "Client Research Vault: Start to Finish")
    d.rounded_rectangle([96, 148, 820, 932], radius=28, fill=WIN_BG, outline=RED, width=4)
    pill(d, 140, 192, "BEFORE  •  4 HOURS SEARCHING", RED, WHITE, size=21)
    for idx, t in enumerate(["12 Vendor quote PDFs", "8 Kickoff Google Docs", "5 YouTube competitor talks", "4 Messy email threads"]):
        d.rounded_rectangle([140, 290 + idx * 116, 770, 382 + idx * 116], radius=16, fill=(44, 22, 34))
        d.text((178, 318 + idx * 116), t, font=fnt(29, bold=False), fill=(255, 190, 196))
    d.rounded_rectangle([140, 788, 770, 868], radius=16, fill=(68, 22, 32))
    d.text((176, 810), "Hard to compare • Easy to miss fees", font=fnt(27), fill=WHITE)

    d.line([(820, 540), (930, 540)], fill=GOLD, width=14)
    d.polygon([(912, 514), (942, 540), (912, 566)], fill=GOLD)

    d.rounded_rectangle([942, 148, 1824, 932], radius=28, fill=LIGHT_WIN, outline=CYAN, width=5)
    pill(d, 988, 192, "AFTER  •  1 NOTEBOOKLM VAULT", CYAN, DARK_TXT, size=21)
    wins = [
        ("Isolated 2 vendors with checkboxes", "30 SEC"),
        ("Generated full pricing comparison table", "PROMPT 1"),
        ("Caught 1 hidden auto-renewal clause", "[1] p.12"),
        ("Exported Briefing Doc + 5-min Podcast", "STUDIO"),
    ]
    for idx, (t, b) in enumerate(wins):
        d.rounded_rectangle([988, 290 + idx * 116, 1778, 382 + idx * 116], radius=16, fill=WHITE, outline=(204, 222, 234), width=2)
        draw_check(d, 1026, 336 + idx * 116, r=17, bg=GREEN, fg=DARK_TXT)
        d.text((1062, 318 + idx * 116), t, font=fnt(27, bold=False), fill=DARK_TXT)
        pill(d, 1600, 316 + idx * 116, b, (224, 242, 254), BLUE, size=18, px=14, py=6)
    d.rounded_rectangle([988, 788, 1778, 868], radius=16, fill=GREEN)
    d.text((1175, 810), "Total cost: Rs 0 / Month Forever!", font=fnt(30), fill=DARK_TXT)
    img.save(path)


def s_outro(path, st):
    img, d = backdrop()
    title = "KEEP AUTOMATING FOR FREE WITH AUTOFLOW AI"
    tw = d.textlength(title, font=fnt(50))
    d.text(((W - tw) / 2, 125), title, font=fnt(50), fill=WHITE)
    cards = [
        (160, "WATCH PREVIOUS  •  VIDEO #4", "Summarize 84-Page PDFs FREE with AI", "30-second fact-check routine included", CYAN),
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
    cta = "LIKE  •  COMMENT YOUR NOTEBOOK IDEA  •  SUBSCRIBE"
    cw = d.textlength(cta, font=fnt(30))
    d.text(((W - cw) / 2, 852), cta, font=fnt(30), fill=DARK_TXT)
    img.save(path)


SCENES = [
    {
        "chapter": "Intro: Build a Free Second Brain in 10 Minutes",
        "draw": s_hero_3d,
        "states": [0, 1],
        "narration": (
            "PDFs sitting in your Downloads folder, meeting notes buried across Google Docs, saved YouTube lectures you never revisit—"
            "we all collect great information and lose track of it the second we actually need it. "
            "In this complete, step-by-step guide, I am going to show you how to turn up to fifty scattered files into your own free, "
            "source-grounded second brain using Google NotebookLM—including every checkbox, prompt, citation check, and Studio feature "
            "most beginners completely miss."
        ),
    },
    {
        "chapter": "Why NotebookLM Beats Regular AI Chat",
        "draw": s_why_vs_chat,
        "states": [0, 1, 2],
        "narration": (
            "First, why use NotebookLM instead of just uploading files to regular ChatGPT or Gemini? "
            "Regular AI chatbots pull from their general training memory and the open internet, which means they can quietly blend "
            "outside assumptions into your documents, forget older PDFs in long conversations, and make it hard to tell which line "
            "actually came from your files. NotebookLM works completely differently. It is source-grounded—meaning it answers strictly "
            "from the documents you upload, adds small clickable citation numbers beside every claim, and lets you connect up to fifty "
            "separate sources inside one free notebook."
        ),
    },
    {
        "chapter": "Setup & Privacy Rules (Before You Upload)",
        "draw": s_privacy_signup,
        "states": [0],
        "narration": (
            "Getting started takes ten seconds: visit notebooklm.google.com and sign in with any free Google account. "
            "No credit card, no waitlist, and no subscription required. Before you upload anything, follow one quick privacy rule. "
            "Course textbooks, lecture slides, public reports, YouTube talks, product docs, and your own meeting notes are fantastic here. "
            "Avoid uploading passwords, API keys, bank statements, government IDs, or strictly confidential client NDAs unless your company approves it."
        ),
    },
    {
        "chapter": "Step 1: Architect Focused Notebooks (Avoid #1 Mistake)",
        "draw": s_step1_architect,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step one is structuring your notebooks properly. Click Create New and make one focused notebook for each specific topic or project. "
            "For example: one notebook for Client A's proposal and research, a second for an exam or study course, and a third for your career "
            "or content playbooks. Here is the number one mistake beginners make: treating a single notebook like an everything drawer. "
            "When you mix recipes, tax PDFs, work contracts, and lecture notes in the same place, answers get noisy and unfocused. "
            "Also name your files cleanly with a year-month prefix—like 2026-12 Client Proposal—so later citations immediately tell you how recent a source is."
        ),
    },
    {
        "chapter": "Step 2: Add All 4 Source Types (+ OCR & Sync Tips)",
        "draw": s_step2_sources,
        "states": [0, 1, 2, 3, 4],
        "narration": (
            "Step two is loading all four source types inside your notebook—up to fifty sources free, and each source can hold up to "
            "five hundred thousand words. First, PDFs and plain text files: research papers, contracts, or ebooks. "
            "If you ever upload a scanned image PDF that fails to read, upload it to Google Drive, right-click it, and choose Open with Google Docs—"
            "Drive automatically runs free OCR to turn those scans into clean readable text. "
            "Second, Google Docs and Slides imported directly from Drive. Pro tip: if you edit that Google Doc later, NotebookLM does not auto-refresh "
            "it by default—just click the source and hit Sync with Google Drive. "
            "Third, public YouTube URLs with captions enabled—amazing for turning a one-hour lecture into searchable notes. "
            "And fourth, web articles or raw copied text from emails and chat threads."
        ),
    },
    {
        "chapter": "Step 3: Use Source Checkboxes (Pro Tip)",
        "draw": s_step3_checkboxes,
        "states": [0, 1],
        "narration": (
            "Step three is a hidden pro feature most beginners overlook: the checkboxes next to every file in the left Sources panel. "
            "By default, NotebookLM searches every checked source at once. That is awesome for big-picture synthesis, but what if you have "
            "an outdated 2024 budget PDF sitting beside your new 2026 plan? Just uncheck the old file so outdated numbers never pollute your answer. "
            "Or even better: uncheck everything except Vendor A and Vendor B to force a razor-sharp head-to-head comparison between exactly two documents."
        ),
    },
    {
        "chapter": "Step 4: 3 Exact Copy-Paste Prompts",
        "draw": s_step4_prompts,
        "states": [0, 1, 2, 3],
        "narration": (
            "Step four is asking smarter questions. Skip vague prompts like summarize my notes, and pause right here to copy these three prompts. "
            "Prompt one is for comparisons: compare pricing, deadlines, and deliverables across all selected sources in a clean table, "
            "and cite the exact source name for every row. "
            "Prompt two catches hidden risks: where do these documents disagree, contradict each other, or leave a requirement unclear? "
            "Quote both passages side by side. "
            "And prompt three turns knowledge into action: turn these sources into a prioritized seven-day action checklist—"
            "if any date or owner is missing, write not found instead of guessing."
        ),
    },
    {
        "chapter": "Step 5: Verify Every Claim with Inline Citations",
        "draw": s_step5_citations,
        "states": [0],
        "narration": (
            "Step five is verifying answers in literally one click. Whenever NotebookLM gives you an answer—say, the annual fee is forty-eight thousand "
            "rupees fixed with a thirty-day renewal notice—you will see a small numbered badge right next to that sentence. "
            "Click that badge, and the left source viewer immediately opens the exact PDF page and highlights the exact paragraph it pulled from. "
            "You never have to take the AI's word for it, and checking critical numbers takes seconds instead of rereading eighty pages."
        ),
    },
    {
        "chapter": "Step 6: Studio Panel & 2-Host AI Podcast",
        "draw": s_step6_studio,
        "states": [0, 1, 2, 3, 4],
        "narration": (
            "Step six is unlocking the Studio panel on the right side of the screen. With a single click, you can transform all of your "
            "selected sources into four ready-to-use assets. First, Study Guide generates practice short-answer questions, essay prompts, and a glossary "
            "of key terms—gold for students. Second, FAQ and Briefing Doc produce clean one-page executive summaries you can drop straight into an email "
            "or Google Doc. Third, Timeline extracts every important date and milestone across all fifty files and arranges them chronologically. "
            "And fourth, Audio Overview generates a remarkably natural two-host AI podcast discussing your exact documents—click Customize before generating "
            "and tell the hosts to explain things simply for a beginner or focus strictly on one specific section."
        ),
    },
    {
        "chapter": "Step 7: Convert Best Answers Into Sources",
        "draw": s_step7_notes_upkeep,
        "states": [0, 1, 2],
        "narration": (
            "Step seven is the secret habit that makes your second brain smarter over time. Whenever NotebookLM gives you an awesome comparison table, "
            "summary, or checklist, click Save to note so it never vanishes in your chat history. Then open that saved note and click Convert to source. "
            "Now your own distilled insight sits right inside the knowledge base as a permanent searchable document. "
            "Spend five minutes once a week adding any new PDFs—especially if you followed Part Two to auto-save Gmail attachments straight into Google Drive."
        ),
    },
    {
        "chapter": "Live Example: Client Research Vault",
        "draw": s_live_walkthrough,
        "states": [0],
        "narration": (
            "To put it all together, look at a real Client Research Vault. Before NotebookLM, twelve vendor PDFs, eight kickoff Docs, "
            "five competitor YouTube talks, and four messy email threads meant four hours of searching and easily missed fees. "
            "After ten minutes of setup, you uncheck everything except two vendors, run Prompt One for a pricing table, click citation badge one "
            "to catch a hidden auto-renewal clause on page twelve, and export a polished Briefing Doc plus a five-minute podcast to listen to "
            "before your meeting—all for zero rupees a month."
        ),
    },
    {
        "chapter": "Wrap-Up & Next Video",
        "draw": s_outro,
        "states": [0],
        "narration": (
            "If you have not watched Video Four yet—where we summarize eighty-four-page PDFs with a thirty-second fact-check routine—click it on the left. "
            "And subscribe to AutoFlow AI for Video Six next, where we use Google Sheets and AI to clean messy names, phone numbers, and dates in seconds. "
            "Comment below what topic you are building your first NotebookLM second brain for, and I will see you in the next one!"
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

    print("1/3 synthesizing detailed Andrew voiceover (+2%, PAD=0.32s)...")
    voices = []
    for i, sc in enumerate(SCENES):
        wav = synth_voice(sc["narration"], WORK / f"voice_{i:02d}.wav")
        d_s = tts.duration(wav) + PAD
        voices.append((wav, d_s))
        print(f"  scene {i+1:02d}: {d_s:.2f}s")

    print("2/3 rendering 12 detailed framed 1080p tutorial scenes...")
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

    print(f"3/3 assembling final 1080p MP4 ({t0:.1f}s / {t0/60:.2f} min) with loudnorm (-17 LUFS)...")
    concat_list = WORK / "list.txt"
    concat_list.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in clips))
    out_mp4 = OUT / "video_detailed.mp4"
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
    title = "Build a FREE Second Brain in NotebookLM (Full Guide)"
    description = (
        "Complete step-by-step tutorial on building a free, source-grounded personal knowledge base in Google NotebookLM! "
        "Covers notebook architecture, all 4 source types (including scanned-PDF OCR & Drive sync), source checkboxes, "
        "3 exact copy-paste prompts, inline citation checks, Studio outputs (Study Guide, FAQ, Timeline, AI Podcast Customize), "
        "and the Convert-to-Source workflow.\n\n"
        f"Chapters:\n{chap_lines}\n\n"
        "Free tool used:\n- NotebookLM: https://notebooklm.google.com\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#notebooklm #secondbrain #freeaitools #productivity #aiautomation"
    )
    tags = [
        "notebooklm tutorial", "notebooklm full guide", "build a second brain free",
        "personal knowledge base ai", "notebooklm audio overview", "notebooklm prompts",
        "free ai tools", "autoflow ai",
    ]
    checklist = (
        f"UPLOAD CHECKLIST (Video #5 — COMPLETE DETAILED GUIDE)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files:\n- video_detailed.mp4 ({t0/60:.2f} min, 1080p)\n- thumbnail.jpg (matching 3D thumbnail)\n"
    )
    (OUT / "upload_checklist_detailed.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} ({t0:.1f}s / {t0/60:.2f} min)")


if __name__ == "__main__":
    main()
