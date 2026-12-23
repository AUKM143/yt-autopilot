"""Build a UNIQUE, custom-designed companion Short for Video #3:
'Google Sheets to Gmail at 8 AM — Automatically! (FREE, No Coding)'

Every scene has a distinct, video-related background design (NO repetitive flat black!):
1. Hook: Deep forest emerald spreadsheet-cell grid (#061811) with column letters A-E
2. The Fix: Sunrise dawn navy-to-plum gradient with golden 8 AM horizon glow
3. Step 1: Slate-teal blueprint grid with highlighted 5-column table
4. Step 2: Midnight violet-tinted code studio (Extensions -> Apps Script)
5. Step 3: Warm amber-gold radial clock-dial studio (8:00 AM daily trigger)
6. Compare: Dynamic two-tone vertical split (muted slate vs vibrant emerald)
7. CTA: Royal navy spotlight with golden beam + Related Video hook

Trained audio & captions:
- Voice: en-US-AndrewMultilingualNeural (+16%, PAD=0.06s, loudnorm -16 LUFS)
- Word-by-word bright yellow (#FFE600) karaoke ASS captions
- Exports BOTH video.mp4 and video_with_pip.mp4 (audio-reactive presenter bubble)
- Zero emoji glyphs (100% crisp geometric vector graphics)
"""
import asyncio
import json
import math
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
OUT = S.OUT_DIR / "2026-12-21_sheets-to-gmail-8am-unique_short"
WORK = OUT / "work_unique"

VOICE = "en-US-AndrewMultilingualNeural"
VOICE_RATE = "+16%"
PAD = 0.06

WHITE = (255, 255, 255)
SLATE = (196, 210, 232)
MUTED = (145, 162, 186)
YELLOW = (255, 230, 0)
GOLD = (250, 204, 21)
GREEN = (34, 197, 94)
SHEET_GREEN = (15, 157, 88)
BLUE = (59, 130, 246)
VIOLET = (139, 92, 246)
AMBER = (245, 158, 11)
RED = (239, 68, 68)
DARK = (14, 20, 34)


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


def v_gradient(c_top, c_bot):
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(0, H, 4):
        t = y / H
        col = tuple(int(c_top[i] + (c_bot[i] - c_top[i]) * t) for i in range(3))
        d.rectangle([0, y, W, y + 4], fill=col)
    return img


def soft_glow(img, cx, cy, r, col, alpha=120):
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


def draw_check(d, cx, cy, r=18, bg=GREEN, fg=DARK):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=bg)
    d.line([(cx - r // 2 + 1, cy), (cx - 2, cy + r // 2 - 2), (cx + r // 2 + 1, cy - r // 2 + 2)], fill=fg, width=4)


# ---------- 7 UNIQUE VIDEO-THEMED SCENE BACKGROUNDS ----------

def scene_1_hook(path, state):
    """Deep forest-emerald spreadsheet cell grid backdrop."""
    img = v_gradient((6, 26, 18), (4, 14, 11))
    img = soft_glow(img, 820, 460, 320, (16, 185, 129), alpha=75)
    d = ImageDraw.Draw(img)
    # Real spreadsheet grid lines & subtle A-E headers
    for i, letter in enumerate(["A", "B", "C", "D", "E"]):
        x = i * (W // 5)
        d.line([(x, 0), (x, H)], fill=(18, 52, 38), width=2)
        d.text((x + 92, 62), letter, font=fnt(24, bold=False), fill=(36, 98, 72))
    for y in range(110, H, 110):
        d.line([(0, y), (W, y)], fill=(16, 46, 34), width=1)

    pill(d, 76, 190, "EVERY MORNING?", RED, WHITE, size=28)
    d.text((76, 286), "STILL OPENING", font=fnt(74), fill=WHITE)
    d.text((76, 374), "GOOGLE SHEETS", font=fnt(74), fill=GOLD)
    d.text((76, 462), "AT 8 AM?", font=fnt(74), fill=WHITE)

    # Floating white mini-sheet card
    d.rounded_rectangle([76, 610, W - 76, 1080], radius=30, fill=(246, 250, 248), outline=SHEET_GREEN, width=5)
    d.rounded_rectangle([76, 610, W - 76, 686], radius=30, fill=SHEET_GREEN)
    d.rectangle([76, 656, W - 76, 686], fill=SHEET_GREEN)
    d.text((118, 630), "Daily_Tracker.xlsx  •  Manually checking...", font=fnt(29), fill=WHITE)

    rows = [("Sales Total", "Rs 49,200", SHEET_GREEN), ("Pending Tasks", "2 overdue", RED), ("Ad Spend", "Rs 8,400", DARK)]
    ry = 720
    for i, (k, v, c) in enumerate(rows):
        d.rounded_rectangle([114, ry, W - 114, ry + 88], radius=16, fill=WHITE, outline=(206, 224, 214), width=2)
        d.text((146, ry + 26), k, font=fnt(30, bold=False), fill=DARK)
        vw = d.textlength(v, font=fnt(30))
        d.text((W - 146 - vw, ry + 26), v, font=fnt(30), fill=c)
        ry += 108

    if state >= 1:
        d.line([(120, 1020), (W - 120, 650)], fill=RED, width=16)
        d.rounded_rectangle([160, 1130, W - 160, 1218], radius=44, fill=RED)
        txt = "TIME LOST CHECKING TABS: 82%"
        tw = d.textlength(txt, font=fnt(32))
        d.text(((W - tw) / 2, 1154), txt, font=fnt(32), fill=WHITE)
    img.save(path)


def scene_2_sunrise(path, state):
    """Warm sunrise dawn gradient (8:00 AM vibe!) with glowing golden horizon orb."""
    img = v_gradient((14, 24, 52), (56, 30, 56))
    img = soft_glow(img, W // 2, 920, 400, (250, 180, 30), alpha=95)
    img = soft_glow(img, 200, 300, 260, (59, 130, 246), alpha=65)
    d = ImageDraw.Draw(img)

    pill(d, 76, 190, "8:00 AM AUTO-BRIEFING", GOLD, DARK, size=28)
    d.text((76, 286), "LET SHEETS", font=fnt(78), fill=WHITE)
    d.text((76, 376), "EMAIL YOU!", font=fnt(78), fill=GOLD)

    cards = [
        (540, "GOOGLE SHEETS", "Totals & pending rows", SHEET_GREEN),
        (780, "APPS SCRIPT", "Builds clean HTML digest", VIOLET),
        (1020, "GMAIL AT 8 AM", "Ready with morning coffee", BLUE),
    ]
    for i, (cy, head, sub, col) in enumerate(cards):
        if i <= state:
            hi = i == state
            d.rounded_rectangle([76, cy, W - 76, cy + 162], radius=28, fill=(20, 26, 48), outline=GOLD if hi else col, width=5 if hi else 3)
            d.rounded_rectangle([114, cy + 34, 132, cy + 128], radius=9, fill=col)
            d.text((160, cy + 34), head, font=fnt(38), fill=WHITE)
            d.text((160, cy + 88), sub, font=fnt(28, bold=False), fill=SLATE)
            if i > 0:
                d.line([(W // 2, cy - 78), (W // 2, cy)], fill=GOLD, width=6)
                d.polygon([(W // 2 - 14, cy - 16), (W // 2, cy + 2), (W // 2 + 14, cy - 16)], fill=GOLD)
    img.save(path)


def scene_3_blueprint(path, state):
    """Slate-teal architectural blueprint grid showcasing clean 5-column table."""
    img = v_gradient((7, 28, 36), (5, 16, 24))
    img = soft_glow(img, 240, 820, 280, (20, 184, 166), alpha=65)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 64):
        d.line([(x, 0), (x, H)], fill=(15, 48, 60), width=1)
    for y in range(0, H, 64):
        d.line([(0, y), (W, y)], fill=(15, 48, 60), width=1)

    pill(d, 76, 190, "STEP 1 OF 3", (20, 184, 166), DARK, size=28)
    d.text((76, 286), "CLEAN 5-COLUMN", font=fnt(72), fill=WHITE)
    d.text((76, 372), "SHEET HEADERS", font=fnt(72), fill=GOLD)

    cols = [
        ("A", "Date", "2026-12-21", (45, 70, 92)),
        ("B", "Item", "Acme Proposal", (45, 70, 92)),
        ("C", "Category", "Sales", (45, 70, 92)),
        ("D", "Amount", "49200  (SUMMED!)", SHEET_GREEN),
        ("E", "Status", "PENDING  (FLAGGED!)", AMBER),
    ]
    y = 530
    for i, (letter, name, ex, accent) in enumerate(cols):
        hi = (state == 0 and i <= 2) or (state == 1 and i == 3) or (state >= 2 and i == 4)
        d.rounded_rectangle([76, y, W - 76, y + 114], radius=20, fill=(14, 34, 44), outline=GOLD if hi else accent, width=5 if hi else 2)
        d.rounded_rectangle([104, y + 24, 168, y + 90], radius=14, fill=accent if hi else (28, 56, 70))
        d.text((124, y + 36), letter, font=fnt(34), fill=WHITE if accent != AMBER else DARK)
        d.text((196, y + 18), name, font=fnt(32), fill=WHITE)
        d.text((196, y + 60), ex, font=mono(26), fill=GOLD if hi else SLATE)
        y += 134
    img.save(path)


def scene_4_code_studio(path, state):
    """Deep midnight-violet developer studio backdrop."""
    img = v_gradient((12, 10, 32), (8, 12, 26))
    img = soft_glow(img, 860, 420, 300, (139, 92, 246), alpha=80)
    d = ImageDraw.Draw(img)
    # Subtle diagonal ambient stripe lines
    for i in range(-H, W + H, 180):
        d.line([(i, 0), (i - 420, H)], fill=(22, 20, 48), width=2)

    pill(d, 76, 190, "STEP 2 OF 3", VIOLET, WHITE, size=28)
    d.text((76, 286), "EXTENSIONS  ->", font=fnt(66), fill=WHITE)
    d.text((76, 368), "APPS SCRIPT", font=fnt(74), fill=GOLD)

    d.rounded_rectangle([76, 515, W - 76, 1135], radius=30, fill=(15, 19, 38), outline=VIOLET, width=4)
    d.rounded_rectangle([76, 515, W - 76, 595], radius=30, fill=(28, 30, 62))
    d.rectangle([76, 560, W - 76, 595], fill=(28, 30, 62))
    for i, c in enumerate([RED, GOLD, GREEN]):
        d.ellipse([112 + i * 32, 544, 130 + i * 32, 562], fill=c)
    d.text((228, 540), "DailyDigest.gs", font=mono(28), fill=SLATE)

    code = [
        ('const TO = "you@gmail.com";', 0),
        ('const rows = sheet.getValues();', 0),
        ("", -1),
        ("let total = 0, pending = [];", 1),
        ("rows.forEach(r => {", 1),
        ("  total += Number(r[3]) || 0;", 1),
        ('  if (r[4]=="PENDING") pending.push(r[1]);', 1),
        ("});", 1),
        ('MailApp.sendEmail(TO, "8 AM", html);', 2),
    ]
    cy = 638
    for ln, grp in code:
        if grp == state and ln:
            d.rounded_rectangle([96, cy - 6, W - 96, cy + 40], radius=10, fill=(44, 36, 92))
        col = GOLD if grp == state else (GREEN if "MailApp" in ln else (WHITE if grp <= state else (112, 122, 152)))
        d.text((118, cy), ln, font=mono(26), fill=col)
        cy += 52
    img.save(path)


def scene_5_clock_amber(path, state):
    """Warm amber-gold clock-dial studio backdrop representing 8:00 AM trigger."""
    img = v_gradient((30, 20, 8), (14, 10, 6))
    img = soft_glow(img, W // 2, 760, 380, (245, 158, 11), alpha=85)
    d = ImageDraw.Draw(img)

    # Large subtle architectural clock rings in background
    cx, cy = W // 2, 780
    for r in [470, 380, 290]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(68, 48, 18), width=2)
    for hr in range(12):
        ang = math.radians(hr * 30 - 90)
        x0, y0 = cx + int(435 * math.cos(ang)), cy + int(435 * math.sin(ang))
        x1, y1 = cx + int(468 * math.cos(ang)), cy + int(468 * math.sin(ang))
        d.line([(x0, y0), (x1, y1)], fill=(120, 84, 24), width=5 if hr % 3 == 0 else 2)

    pill(d, 76, 190, "STEP 3 OF 3", AMBER, DARK, size=28)
    d.text((76, 286), "SCHEDULE", font=fnt(76), fill=WHITE)
    d.text((76, 376), "8 AM TRIGGER", font=fnt(76), fill=GOLD)

    # Big sleek 8:00 AM clock badge card
    d.rounded_rectangle([76, 560, W - 76, 860], radius=34, fill=(28, 20, 10), outline=GOLD, width=5)
    t_big = "08:00 AM"
    tw = d.textlength(t_big, font=fnt(128))
    d.text(((W - tw) / 2, 608), t_big, font=fnt(128), fill=GOLD)
    sub = "TIME-DRIVEN  •  DAY TIMER  •  EVERY MORNING"
    sw = d.textlength(sub, font=fnt(25))
    d.text(((W - sw) / 2, 784), sub, font=fnt(25), fill=WHITE)

    # Status pill lights up on state >= 1
    bar_bg = GREEN if state >= 1 else (62, 46, 22)
    d.rounded_rectangle([140, 930, W - 140, 1040], radius=55, fill=bar_bg)
    lbl = "LIVE 24/7 — EVEN WHEN PC IS OFF" if state >= 1 else "CLICK SAVE TO ACTIVATE"
    lw = d.textlength(lbl, font=fnt(32))
    d.text(((W - lw) / 2, 964), lbl, font=fnt(32), fill=DARK if state >= 1 else SLATE)
    img.save(path)


def scene_6_split_compare(path, state):
    """Dynamic two-tone vertical split canvas: muted slate vs bright emerald."""
    img = Image.new("RGB", (W, H), (22, 26, 34))
    d = ImageDraw.Draw(img)
    # Right half vibrant deep emerald
    d.rectangle([W // 2, 0, W, H], fill=(8, 46, 30))
    d.line([(W // 2, 0), (W // 2, H)], fill=GOLD, width=6)

    # Top title banner across split
    d.rounded_rectangle([96, 195, W - 96, 315], radius=30, fill=(12, 16, 26), outline=GOLD, width=3)
    h = "OLD WAY  vs  AUTOFLOW AI"
    hw = d.textlength(h, font=fnt(44))
    d.text(((W - hw) / 2, 226), h, font=fnt(44), fill=WHITE)

    # Left panel: Old Way
    d.text((76, 420), "MANUAL", font=fnt(52), fill=(170, 180, 196))
    d.text((76, 488), "ROUTINE", font=fnt(52), fill=(170, 180, 196))
    olds = ["Open 4 tabs", "Sum rows manually", "Miss pending items", "Or pay $25+/mo"]
    y = 620
    for txt in olds:
        d.ellipse([76, y + 14, 96, y + 34], fill=RED)
        d.text((118, y), txt, font=fnt(32, bold=False), fill=(184, 192, 206))
        y += 90

    # Right panel: 8 AM Digest
    d.text((W // 2 + 52, 420), "8:00 AM", font=fnt(52), fill=GOLD)
    d.text((W // 2 + 52, 488), "AUTOPILOT", font=fnt(52), fill=WHITE)
    news = ["Rs 49K total ready", "2 pending flagged", "1-tap Sheet link", "Rs 0 forever!"]
    y = 620
    for i, txt in enumerate(news):
        draw_check(d, W // 2 + 68, y + 22, r=16, bg=GREEN if i <= state + 2 else (40, 86, 62), fg=DARK)
        d.text((W // 2 + 104, y), txt, font=fnt(32, bold=(i == 3)), fill=GOLD if i == 3 else WHITE)
        y += 90
    img.save(path)


def scene_7_cta(path, state):
    """Royal navy spotlight backdrop pointing down to Related Video link."""
    img = v_gradient((8, 18, 46), (16, 12, 34))
    img = soft_glow(img, W // 2, 620, 420, (37, 99, 235), alpha=95)
    d = ImageDraw.Draw(img)

    pill(d, 76, 195, "FULL 4:34 WALKTHROUGH", GOLD, DARK, size=28)
    d.text((76, 290), "GET THE FULL", font=fnt(78), fill=WHITE)
    d.text((76, 380), "COPY-PASTE CODE", font=fnt(74), fill=GOLD)

    d.rounded_rectangle([76, 530, W - 76, 975], radius=32, fill=(16, 24, 52), outline=BLUE, width=5)
    d.text((126, 582), "INSIDE THE FULL VIDEO:", font=fnt(30), fill=GOLD)
    bullets = [
        "Complete working Apps Script code",
        "Team emails & quiet-day filter tips",
        "Live Sheet -> 8 AM Digest demo",
    ]
    y = 668
    for i, b in enumerate(bullets):
        draw_check(d, 146, y + 22, r=18, bg=GREEN if i <= state else (42, 64, 108), fg=DARK)
        d.text((192, y), b, font=fnt(34, bold=(i == state)), fill=WHITE if i <= state else SLATE)
        y += 92

    d.rounded_rectangle([76, 1055, W - 76, 1195], radius=70, fill=YELLOW)
    cta = "TAP RELATED VIDEO BELOW"
    tw = d.textlength(cta, font=fnt(40))
    d.text(((W - tw) / 2, 1102), cta, font=fnt(40), fill=DARK)
    img.save(path)


BEATS = [
    {
        "narration": "Still opening Google Sheets every morning just to check totals and pending tasks?",
        "draw": scene_1_hook,
        "states": [0, 1],
    },
    {
        "narration": "Let Sheets email you a clean eight AM briefing automatically, for free.",
        "draw": scene_2_sunrise,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step one: keep five clean headers—amount in column D, status in column E.",
        "draw": scene_3_blueprint,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step two: click Extensions, open Apps Script, and paste the short summary function.",
        "draw": scene_4_code_studio,
        "states": [0, 1, 2],
    },
    {
        "narration": "Step three: set a daily trigger for eight AM—it sends even with your laptop off.",
        "draw": scene_5_clock_amber,
        "states": [0, 1],
    },
    {
        "narration": "Skip the manual tab hunt and paid tools. Get your numbers ready over coffee for zero rupees.",
        "draw": scene_6_split_compare,
        "states": [0, 1],
    },
    {
        "narration": "Want the full code and pro upgrades? Tap the related video below, and subscribe to AutoFlow AI!",
        "draw": scene_7_cta,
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

    print("2/5 rendering 7 unique themed scene backgrounds...")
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
    title = "Google Sheets Emails You at 8 AM — FREE! (Full Setup Below)"
    description = (
        "Stop opening Google Sheets every morning just to check totals and pending tasks! "
        "Here's the exact 3-step free workflow using Google Sheets + Apps Script to send yourself "
        "a clean 8:00 AM daily briefing straight to Gmail.\n\n"
        "Watch the full 4:34 step-by-step tutorial linked in the Related Video right below!\n\n"
        "Credits: narration is AI-generated.\n\n"
        "#googlesheets #googleappsscript #gmailautomation #shorts #aiautomation"
    )
    tags = [
        "google sheets to gmail", "google sheets daily email summary", "google apps script",
        "free productivity tools", "ai automation", "autoflow ai", "shorts",
    ]
    meta = {
        "title": title,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "short",
        "voice": VOICE,
        "style": "unique-7-theme-scenes-v3",
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    md = [f"# {title}\n"] + [f"**{i+1}.** {b['narration']}\n" for i, b in enumerate(BEATS)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")
    checklist = (
        f"UPLOAD CHECKLIST (short — Video #3 companion, unique 7-scene designs)\n\n"
        f"Title:\n{title}\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Files:\n- video.mp4 (clean)\n- video_with_pip.mp4 (with glowing presenter bubble)\n\n"
        f"IMPORTANT for driving views to Video #3:\n"
        f"- In YouTube Studio, set 'Related video' to: 'Google Sheets to Gmail at 8 AM — Automatically! (FREE, No Coding)'.\n"
        f"- Pin a comment: 'Tap the Related video above for the full 4:34 code walkthrough + pro tips!'\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} & {out_pip} ({t0:.1f}s)")


if __name__ == "__main__":
    main()
