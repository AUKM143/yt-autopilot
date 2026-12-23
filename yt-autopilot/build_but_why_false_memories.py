"""Build But_Why? (@worldneedswhy) Comeback Episode #1 (1080p standalone documentary):
'Why Your Brain Invents Memories You Swear Are Real'

Style & Architecture:
- Channel: But_Why? (@worldneedswhy) — eerie, intelligent psychology & science storytelling
- Standalone 4.5-5.5 min episode (NO Part 1 / Part 2)
- Voice: en-US-BrianMultilingualNeural (-3%, PAD=0.45s, loudnorm -16.5 LUFS)
- Soundscape: Procedural low dark-mystery ambient drone bed (100% copyright-free, zero downloads)
- Visuals: Generated cinematic widescreen artwork (Ken Burns slow push-in) blended with
  minimalist obsidian-slate psychology diagrams, progressive reveal states, and clean bottom captions
- Thumbnails: Generates BOTH thumbnail.jpg ("NOT A REAL MEMORY") and thumbnail_alt.jpg
  ("YOUR BRAIN LIED TO YOU") for YouTube Studio Test & Compare A/B testing
"""
import asyncio
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from autopilot import topics, tts
from autopilot.config import S, load_channel

load_channel("but_why")

W, H = 1920, 1080
OUT = S.OUT_DIR / "2026-12-22_false-memories-you-swear-are-real_long"
ART = ROOT / "channels" / "but_why" / "assets" / "false_memories"
WORK = OUT / "work_bw"

VOICE = "en-US-BrianMultilingualNeural"
VOICE_RATE = "-3%"
PAD = 0.45

# But_Why? Dark Documentary Palette
BG = (7, 9, 16)
BG_DEEP = (4, 5, 10)
CARD_BG = (14, 17, 28)
CARD_ALT = (20, 24, 40)
BORDER = (50, 58, 84)
GRID = (18, 22, 36)
WHITE = (248, 250, 255)
SLATE = (188, 198, 218)
MUTED = (122, 134, 162)
CYAN = (123, 227, 255)       # icy mystery accent (#7BE3FF)
CORAL = (255, 94, 77)        # high-contrast alert/fear accent (#FF5E4D)
AMBER = (245, 196, 107)      # warm memory/nostalgia accent (#F5C46B)
MINT = (118, 232, 192)       # science/clarity accent
INDIGO = (110, 128, 255)

TITLE = "Why Your Brain Invents Memories You Swear Are Real"
ALT_TITLES = [
    "Your Brain Is Lying About Your Past (False Memories Explained)",
    "Why You Remember Things That Never Actually Happened",
]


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


def wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def dark_canvas():
    img = Image.new("RGB", (W, H), BG)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    # Soft atmospheric radial glows (blurred so zero hard edges)
    gd.ellipse([-260, -240, 620, 480], fill=(22, 48, 86, 175))
    gd.ellipse([W - 600, H - 520, W + 240, H + 200], fill=(64, 22, 34, 155))
    glow = glow.filter(ImageFilter.GaussianBlur(130))
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(img)
    # Minimal subtle dot matrix
    for x in range(48, W, 64):
        for y in range(48, H, 64):
            d.point((x, y), fill=(30, 36, 56))
    return img, d


def brand_badge(d, x=56, y=38):
    d.rounded_rectangle([x, y, x + 210, y + 44], radius=22, fill=(10, 12, 20), outline=(56, 68, 96), width=2)
    f = fnt(21)
    d.text((x + 24, y + 9), "BUT_", font=f, fill=WHITE)
    w1 = d.textlength("BUT_", font=f)
    d.text((x + 24 + w1, y + 9), "WHY?", font=f, fill=CYAN)


def kicker(d, x, y, text, color=CYAN):
    d.text((x, y), text.upper(), font=mono(21), fill=color)


def art_backdrop(filename, darken=0.22, left_vignette=False):
    p = ART / filename
    if not p.exists():
        img, _ = dark_canvas()
        return img
    img = ImageOps.fit(Image.open(p).convert("RGB"), (W, H), method=Image.Resampling.LANCZOS)
    img = ImageEnhance.Brightness(img).enhance(1.0 - darken)
    if left_vignette:
        # 255 on LEFT (darkens behind text card) -> 0 on RIGHT (keeps hero art bright & crisp)
        grad = Image.linear_gradient("L").rotate(-90).resize((W, H))
        mask = grad.point(lambda v: int(min(220, max(0, (v - 75) * 1.45))))
        dark = Image.new("RGB", (W, H), BG_DEEP)
        img = Image.composite(dark, img, mask)
    # Soft bottom strip darkening so captions remain ultra legible
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for i in range(210):
        alpha = int(190 * (i / 210) ** 1.4)
        od.line([(0, H - 210 + i), (W, H - 210 + i)], fill=(5, 6, 12, alpha))
    img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    return img


def glass_card(img, box, border=BORDER, radius=24, fill=(10, 13, 22, 215)):
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rounded_rectangle(box, radius=radius, fill=fill, outline=border + (235,), width=2)
    return Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")


def draw_centered_text(d, y, text, font, fill=WHITE, max_w=1500, line_h=None):
    lh = line_h or int(font.size * 1.25)
    lines = wrap(d, text, font, max_w)
    for ln in lines:
        tw = d.textlength(ln, font=font)
        d.text(((W - tw) / 2, y), ln, font=font, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------------------
# Scene Visual Renderers (each supports progressive reveal states)
# ---------------------------------------------------------------------------

def s01_hook(out_png, st):
    img = art_backdrop("scene_polaroids.png", darken=0.14, left_vignette=True)
    if st >= 1:
        img = glass_card(img, [96, 280, 980, 640], border=CORAL if st == 2 else CYAN, fill=(8, 10, 18, 185))
    d = ImageDraw.Draw(img)
    brand_badge(d)
    if st == 0:
        kicker(d, 112, 340, "CLOSE YOUR EYES", CYAN)
        d.text((112, 392), "Picture your", font=fnt(74), fill=WHITE)
        d.text((112, 480), "earliest memory.", font=fnt(74), fill=AMBER)
    elif st == 1:
        kicker(d, 136, 330, "THE UNCOMFORTABLE TRUTH", CYAN)
        d.text((136, 382), "You can see the room.", font=fnt(52), fill=WHITE)
        d.text((136, 456), "You remember the light.", font=fnt(52), fill=SLATE)
        d.text((136, 536), "You swear it happened.", font=fnt(52), fill=AMBER)
    else:
        kicker(d, 136, 330, "BUT WHY?", CORAL)
        d.text((136, 386), "What if your brain", font=fnt(62), fill=WHITE)
        d.text((136, 466), "invented parts of it?", font=fnt(62), fill=CORAL)
    img.save(out_png)


def s02_not_camera(out_png, st):
    img, d = dark_canvas()
    brand_badge(d)
    kicker(d, 120, 130, "MEMORY MYTH VS REALITY", CYAN)
    d.text((120, 174), "Your brain is not a video camera.", font=fnt(62), fill=WHITE)

    # Left Card: Myth (crossed out when st >= 1)
    c_l = CORAL if st >= 1 else BORDER
    d.rounded_rectangle([120, 310, 910, 790], radius=28, fill=CARD_BG, outline=c_l, width=3)
    d.text((170, 360), "WHAT IT FEELS LIKE", font=mono(22), fill=CORAL if st >= 1 else MUTED)
    d.text((170, 412), "Replay File", font=fnt(54), fill=WHITE if st == 0 else MUTED)
    # Simple geometric camera/play icon
    d.rounded_rectangle([170, 505, 390, 645], radius=18, outline=SLATE if st == 0 else (70, 74, 90), width=4)
    d.polygon([(256, 540), (256, 610), (318, 575)], fill=CYAN if st == 0 else (70, 74, 90))
    d.text((170, 682), "Press play -> exact original moment", font=fnt(28, False), fill=SLATE if st == 0 else MUTED)
    if st >= 1:
        d.line([(160, 420), (860, 720)], fill=CORAL, width=10)
        d.rounded_rectangle([690, 355, 865, 405], radius=25, fill=CORAL)
        d.text((738, 366), "FALSE", font=fnt(24), fill=WHITE)

    # Right Card: Reality
    c_r = CYAN if st >= 1 else BORDER
    d.rounded_rectangle([1010, 310, 1800, 790], radius=28, fill=CARD_ALT if st >= 1 else CARD_BG, outline=c_r, width=3)
    d.text((1060, 360), "WHAT ACTUALLY HAPPENS", font=mono(22), fill=CYAN if st >= 1 else MUTED)
    d.text((1060, 412), "Live Rebuild", font=fnt(54), fill=WHITE if st >= 1 else MUTED)
    # Fragment puzzle blocks
    blocks = [
        ([1060, 508, 1210, 572], "Images", CYAN),
        ([1230, 508, 1380, 572], "Mood", AMBER),
        ([1400, 508, 1550, 572], "Facts", MINT),
        ([1060, 592, 1280, 656], "Later stories", CORAL),
        ([1300, 592, 1550, 656], "Best guesses", INDIGO),
    ]
    for box, label, col in blocks:
        active = st >= 2 or (st == 1 and col in (CYAN, AMBER, MINT))
        d.rounded_rectangle(box, radius=14, fill=(18, 24, 38) if active else (14, 16, 26),
                            outline=col if active else (46, 52, 74), width=2)
        d.text((box[0] + 20, box[1] + 16), label, font=fnt(24, False), fill=WHITE if active else MUTED)
    d.text((1060, 682), "Assembled fresh every single time", font=fnt(28, False), fill=SLATE if st >= 1 else MUTED)
    img.save(out_png)


def s03_reconsolidation(out_png, st):
    img, d = dark_canvas()
    brand_badge(d)
    kicker(d, 120, 130, "MEMORY RECONSOLIDATION", AMBER)
    d.text((120, 174), "Every time you remember, you rewrite it.", font=fnt(58), fill=WHITE)

    steps = [
        ("01", "EXPERIENCE", "The moment happens\nand leaves fragments.", CYAN),
        ("02", "STORE", "Brain files pieces\nacross different regions.", INDIGO),
        ("03", "RECALL", "Memory becomes\ntemporarily editable.", AMBER),
        ("04", "RE-SAVE", "New version overwrites\nthe original trace.", CORAL),
    ]
    bw = 365
    gap = 45
    sx = 160
    for idx, (num, title, desc, col) in enumerate(steps):
        x1 = sx + idx * (bw + gap)
        x2 = x1 + bw
        y1, y2 = 360, 690
        active = idx <= st
        focus = idx == st
        d.rounded_rectangle([x1, y1, x2, y2], radius=26,
                            fill=CARD_ALT if focus else CARD_BG,
                            outline=col if focus else ((70, 82, 110) if active else (32, 36, 54)),
                            width=4 if focus else 2)
        d.text((x1 + 30, y1 + 30), num, font=mono(30), fill=col if active else (54, 60, 82))
        d.text((x1 + 30, y1 + 92), title, font=fnt(34), fill=WHITE if active else MUTED)
        d.text((x1 + 30, y1 + 165), desc, font=fnt(25, False), fill=SLATE if active else (72, 80, 102))
        if idx < 3:
            ax = x2 + 8
            ay = (y1 + y2) // 2
            line_col = col if idx < st else (42, 48, 70)
            d.line([(ax, ay), (ax + gap - 18, ay)], fill=line_col, width=4)
            d.polygon([(ax + gap - 22, ay - 9), (ax + gap - 6, ay), (ax + gap - 22, ay + 9)], fill=line_col)

    # Bottom takeaway strip when fully revealed
    if st >= 3:
        d.rounded_rectangle([160, 760, 1760, 855], radius=20, fill=(36, 16, 20), outline=CORAL, width=2)
        tw = d.textlength("Memory isn't the original event — it's a copy of the last time you remembered it.", font=fnt(31))
        d.text(((W - tw) / 2, 788),
               "Memory isn't the original event — it's a copy of the last time you remembered it.",
               font=fnt(31), fill=WHITE)
    img.save(out_png)


def s04_drm_test(out_png, st):
    img, d = dark_canvas()
    brand_badge(d)
    kicker(d, 120, 130, "LIVE MIND TEST  •  10 SECONDS", CYAN)

    groups = [
        ["BED", "REST", "AWAKE", "TIRED"],
        ["DREAM", "SNOOZE", "BLANKET", "YAWN"],
        ["PILLOW", "NIGHT", "DOZE", "SLUMBER"],
    ]

    if st <= 2:
        d.text((120, 178), "Just listen closely to these words.", font=fnt(52), fill=WHITE)
        words = groups[st]
        bx = 160
        for w in words:
            d.rounded_rectangle([bx, 390, bx + 360, 560], radius=24, fill=CARD_ALT, outline=CYAN, width=2)
            tw = d.textlength(w, font=fnt(52))
            d.text((bx + (360 - tw) / 2, 444), w, font=fnt(52), fill=WHITE)
            bx += 410
        # subtle progress dots
        for p in range(3):
            col = CYAN if p <= st else (42, 48, 70)
            d.ellipse([900 + p * 48, 660, 922 + p * 48, 682], fill=col)
    elif st == 3:
        draw_centered_text(d, 340, "Quick honesty check.", fnt(44, False), fill=SLATE)
        draw_centered_text(d, 425, "Did you hear the word...", fnt(62), fill=WHITE)
        draw_centered_text(d, 535, "“SLEEP”?", fnt(126), fill=AMBER)
    else:
        draw_centered_text(d, 270, "Check the list again.", fnt(38, False), fill=SLATE)
        draw_centered_text(d, 345, "SLEEP", fnt(132), fill=CORAL)
        d.rounded_rectangle([620, 520, 1300, 610], radius=45, fill=(44, 16, 20), outline=CORAL, width=3)
        tw = d.textlength("WAS NEVER ON THE LIST.", font=fnt(38))
        d.text(((W - tw) / 2, 543), "WAS NEVER ON THE LIST.", font=fnt(38), fill=WHITE)
        draw_centered_text(d, 670,
                           "bed • rest • awake • tired • dream • snooze • blanket • yawn • pillow • night • doze • slumber",
                           fnt(24, False), fill=MUTED, max_w=1500)
        draw_centered_text(d, 745, "Your brain silently injected the missing center of the cluster.",
                           fnt(31, False), fill=CYAN)
    img.save(out_png)


def s05_misinformation(out_png, st):
    img, d = dark_canvas()
    brand_badge(d)
    kicker(d, 120, 130, "THE MISINFORMATION EFFECT", CORAL)
    d.text((120, 174), "One changed word can rewrite what you saw.", font=fnt(56), fill=WHITE)

    # Two question cards
    d.rounded_rectangle([140, 320, 880, 640], radius=26, fill=CARD_BG,
                        outline=CYAN if st == 0 else BORDER, width=3)
    kicker(d, 190, 370, "GROUP A  •  QUESTION", CYAN)
    d.text((190, 428), "“How fast were the cars", font=fnt(36, False), fill=SLATE)
    d.text((190, 478), "going when they", font=fnt(36, False), fill=SLATE)
    d.text((190, 535), "BUMPED?", font=fnt(56), fill=CYAN)

    d.rounded_rectangle([1040, 320, 1780, 640], radius=26, fill=CARD_ALT if st >= 1 else CARD_BG,
                        outline=CORAL if st >= 1 else BORDER, width=3)
    kicker(d, 1090, 370, "GROUP B  •  QUESTION", CORAL)
    d.text((1090, 428), "“How fast were the cars", font=fnt(36, False), fill=SLATE)
    d.text((1090, 478), "going when they", font=fnt(36, False), fill=SLATE)
    d.text((1090, 535), "SMASHED?", font=fnt(56), fill=CORAL)

    if st >= 2:
        d.rounded_rectangle([140, 700, 1780, 845], radius=22, fill=(32, 16, 22), outline=CORAL, width=2)
        d.text((195, 730), "A WEEK LATER:", font=mono(23), fill=AMBER)
        d.text((195, 768),
               "Many people who heard “smashed” remembered broken glass — even though there wasn't any.",
               font=fnt(31), fill=WHITE)
    img.save(out_png)


def s06_source_monitoring(out_png, st):
    img = art_backdrop("scene_hallway.png", darken=0.10, left_vignette=True)
    img = glass_card(img, [72, 200, 900, 760], border=CYAN if st == 0 else CORAL, fill=(8, 10, 18, 212))
    d = ImageDraw.Draw(img)
    brand_badge(d)
    kicker(d, 114, 248, "SOURCE MONITORING ERROR", CYAN)
    d.text((114, 294), "When the brain loses", font=fnt(48), fill=WHITE)
    d.text((114, 356), "the receipt for a memory.", font=fnt(48), fill=CYAN)

    tags = [
        ("DREAM", "Vivid face or scene at 3 AM", INDIGO),
        ("STORY", "Something a friend described", AMBER),
        ("PHOTO", "An image glanced at years ago", MINT),
    ]
    y = 458
    for i, (tag, desc, col) in enumerate(tags):
        show = i <= st
        d.rounded_rectangle([114, y, 858, y + 68], radius=16,
                            fill=(18, 22, 36) if show else (12, 14, 24),
                            outline=col if show else (40, 46, 66), width=2)
        d.text((142, y + 20), tag, font=mono(24), fill=col if show else MUTED)
        if st >= 2:
            d.text((290, y + 18), "→ tag fades → filed as REAL", font=fnt(25, False), fill=CORAL)
        else:
            d.text((290, y + 19), desc, font=fnt(24, False), fill=SLATE if show else MUTED)
        y += 88
    img.save(out_png)


def s07_planted_memory(out_png, st):
    img, d = dark_canvas()
    brand_badge(d)
    kicker(d, 120, 130, "HOW FALSE CHILDHOOD MEMORIES FORM", AMBER)
    d.text((120, 174), "The “Lost in the Mall” effect.", font=fnt(58), fill=WHITE)

    cards = [
        ("1", "Start with real details", "Your actual hometown, real family\nmembers, a mall you really visited.", CYAN),
        ("2", "Slip in one false event", "“Remember getting lost at age five\nuntil a stranger brought you back?”", AMBER),
        ("3", "Imagination fills the gaps", "Your brain invents the lighting, the\nvoices, the panic — and locks it in.", CORAL),
    ]
    x = 130
    for i, (n, head, body, col) in enumerate(cards):
        active = i <= st
        d.rounded_rectangle([x, 340, x + 520, 725], radius=26,
                            fill=CARD_ALT if i == st else CARD_BG,
                            outline=col if active else (36, 42, 62), width=3 if i == st else 2)
        d.ellipse([x + 36, 382, x + 100, 446], fill=col if active else (36, 42, 62))
        d.text((x + 59, 396), n, font=fnt(30), fill=BG_DEEP if active else MUTED)
        d.text((x + 36, 478), head, font=fnt(34), fill=WHITE if active else MUTED)
        d.text((x + 36, 545), body, font=fnt(26, False), fill=SLATE if active else (72, 78, 98))
        x += 565

    if st >= 2:
        draw_centered_text(d, 775, "Familiar details borrow credibility from truth and lend it to fiction.",
                           fnt(32), fill=AMBER)
    img.save(out_png)


def s08_confidence_trap(out_png, st):
    img, d = dark_canvas()
    brand_badge(d)
    kicker(d, 120, 130, "THE SCARIEST PART", CORAL)
    d.text((120, 174), "Confidence is not accuracy.", font=fnt(64), fill=WHITE)

    bars = [
        ("How vivid it feels", 0.91, CYAN, "HIGH"),
        ("Emotional certainty", 0.87, AMBER, "HIGH"),
        ("Actual factual accuracy", 0.42 if st >= 1 else 0.90, CORAL if st >= 1 else MINT,
         "UNRELIABLE" if st >= 1 else "ASSUMED"),
    ]
    y = 355
    for idx, (label, ratio, col, tag) in enumerate(bars):
        d.text((140, y), label, font=fnt(34), fill=WHITE)
        d.text((1520, y + 6), tag, font=mono(26), fill=col)
        # Track
        d.rounded_rectangle([140, y + 58, 1780, y + 106], radius=24, fill=CARD_BG, outline=BORDER, width=2)
        fw = int((1780 - 140) * ratio)
        d.rounded_rectangle([140, y + 58, 140 + fw, y + 106], radius=24, fill=col)
        y += 155

    if st >= 2:
        d.rounded_rectangle([140, 815, 1780, 895], radius=18, fill=(24, 16, 30), outline=CYAN, width=2)
        tw = d.textlength("Feeling 100% sure only measures how smoothly your brain built the story.", font=fnt(30))
        d.text(((W - tw) / 2, 836),
               "Feeling 100% sure only measures how smoothly your brain built the story.",
               font=fnt(30), fill=WHITE)
    img.save(out_png)


def s09_why_evolution(out_png, st):
    img = art_backdrop("scene_brain_future.png", darken=0.10, left_vignette=True)
    img = glass_card(img, [96, 250, 1020, 720], border=MINT if st >= 1 else CYAN, fill=(7, 9, 18, 195))
    d = ImageDraw.Draw(img)
    brand_badge(d)
    kicker(d, 140, 298, "THE TWIST  •  BUT WHY?", MINT)
    if st == 0:
        d.text((140, 355), "Why would evolution", font=fnt(58), fill=WHITE)
        d.text((140, 432), "leave such a huge flaw", font=fnt(58), fill=WHITE)
        d.text((140, 509), "inside our minds?", font=fnt(58), fill=CORAL)
    else:
        d.text((140, 348), "Memory wasn't built", font=fnt(54), fill=SLATE)
        d.text((140, 418), "to archive the past.", font=fnt(54), fill=SLATE)
        d.text((140, 515), "It was built to", font=fnt(56), fill=WHITE)
        d.text((140, 588), "predict the future.", font=fnt(64), fill=CYAN)
    img.save(out_png)


def s10_outro(out_png, st):
    img = art_backdrop("scene_polaroids.png", darken=0.62, left_vignette=False)
    d = ImageDraw.Draw(img)
    brand_badge(d)
    kicker(d, 120, 185, "FINAL THOUGHT", CYAN)
    draw_centered_text(d, 285,
                       "Your memory isn't a perfect record\nof who you were.",
                       fnt(58), fill=SLATE, max_w=1560)
    draw_centered_text(d, 460,
                       "It's a living story your brain keeps\nediting to keep you ready for tomorrow.",
                       fnt(58), fill=WHITE, max_w=1560)
    d.rounded_rectangle([240, 675, 1680, 815], radius=24, fill=(14, 18, 30), outline=AMBER, width=2)
    draw_centered_text(d, 705,
                       "DID YOUR BRAIN ADD “SLEEP” TO THE LIST?",
                       fnt(34), fill=AMBER)
    draw_centered_text(d, 756,
                       "Tell me in the comments — and share a memory you learned happened differently.",
                       fnt(27, False), fill=SLATE)
    img.save(out_png)


# ---------------------------------------------------------------------------
# Full Standalone 4.5-5.5 Minute Script (10 scenes, zero Part 1 / Part 2)
# ---------------------------------------------------------------------------

SCENES = [
    {
        "chapter": "The Memory You Swear Is Real",
        "draw": s01_hook,
        "states": [0, 1, 2],
        "narration": (
            "Close your eyes for one second and picture your earliest memory. "
            "Maybe it is a birthday room, a voice down the hallway, or a rainy street from when you were five. "
            "You can still see the light in the corner. You can almost hear the background noise. "
            "You would bet anything that it happened exactly that way. "
            "Now here is the unsettling truth: psychology shows that some of your clearest memories "
            "were quietly rewritten—or partly invented—by your own brain."
        ),
    },
    {
        "chapter": "Why Memory Is Not a Video Camera",
        "draw": s02_not_camera,
        "states": [0, 1, 2],
        "narration": (
            "Most of us imagine memory works like a video camera tucked behind our eyes. "
            "You live through an event, your brain saves a clean recording, and years later you press play. "
            "That feels intuitive—but neuroscience tells a completely different story. "
            "Your brain does not store intact video clips. It breaks an experience apart into loose pieces: "
            "visual flashes, emotions, rough facts, and meaning. "
            "When you recall a moment later, your brain rebuilds the scene from scratch—and silently fills every missing gap "
            "with whatever makes the most sense right now."
        ),
    },
    {
        "chapter": "Every Recall Rewrites the Past",
        "draw": s03_reconsolidation,
        "states": [0, 1, 2, 3],
        "narration": (
            "And it gets stranger. Cognitive researchers call the next step memory reconsolidation. "
            "Every time you pull a memory back into your mind, it doesn't stay locked inside a vault. "
            "It becomes temporarily fragile and editable—almost like opening an old document you can accidentally save over. "
            "Your current mood, a story you heard last week, or even the way a friend corrects one tiny detail "
            "gets blended right back into the file. "
            "In other words, you aren't remembering the original event anymore. "
            "You are remembering the last time you remembered it."
        ),
    },
    {
        "chapter": "Live Mind Test: The Missing Word",
        "draw": s04_drm_test,
        "states": [0, 1, 2, 3, 4],
        "narration": (
            "Want to feel this happen inside your own head right now? Just listen to these twelve words. "
            "Bed. Rest. Awake. Tired. "
            "Dream. Snooze. Blanket. Yawn. "
            "Pillow. Night. Doze. Slumber. "
            "Okay, quick honesty check. Did you just hear me say the word... sleep? "
            "If your brain instantly nodded yes, pause for a second. "
            "The word sleep was never on the list. "
            "That is a classic lab illusion known as the D R M effect. "
            "Because every word circled the same hidden theme, your brain automatically stamped the missing word in the center "
            "and handed it back to you as a real memory."
        ),
    },
    {
        "chapter": "How One Word Changes What You Saw",
        "draw": s05_misinformation,
        "states": [0, 1, 2],
        "narration": (
            "Now imagine what happens outside a word list, in real life. "
            "Psychologist Elizabeth Loftus became famous for exploring what is called the misinformation effect. "
            "In classic experiments, people watched the exact same film of a car crash. "
            "Some were asked how fast the cars were going when they bumped. "
            "Others were asked how fast they were going when they smashed. "
            "A week later, people who heard the stronger word were far more likely to remember seeing broken glass "
            "on the road—even though there was no broken glass in the video at all. "
            "One tiny verb changed the witness's memory after the fact."
        ),
    },
    {
        "chapter": "Dreams vs. Reality: Source Monitoring",
        "draw": s06_source_monitoring,
        "states": [0, 1, 2],
        "narration": (
            "That ties directly into something eerie many of us have felt—like waking up and swearing you recognize "
            "a stranger's face from a dream, or wondering whether a moment really happened. "
            "Psychologists call this a source monitoring error. "
            "Every mental image is supposed to carry an invisible receipt telling your brain where it came from: "
            "real life, a dream, a story someone told you, or a movie you half-watched years ago. "
            "When that source tag fades, the image stays behind. "
            "And your brain often files a vivid secondhand scene straight into the real memory drawer."
        ),
    },
    {
        "chapter": "How False Childhood Memories Are Planted",
        "draw": s07_planted_memory,
        "states": [0, 1, 2],
        "narration": (
            "This is also how entire childhood stories can take root out of nowhere. "
            "In the famous lost in the mall paradigm, researchers combined real facts about a person's childhood—a real town, "
            "real relatives, a mall they actually visited—with one completely fictional story about getting lost until a stranger helped them. "
            "When asked to picture it, some participants did not just accept the story. "
            "Their brains began painting in colors, sounds, and feelings that were never there. "
            "Because familiar real details borrow credibility from truth, they lend that same certainty to pure fiction."
        ),
    },
    {
        "chapter": "Why False Memories Feel 100% Real",
        "draw": s08_confidence_trap,
        "states": [0, 1, 2],
        "narration": (
            "And here is the part that genuinely unsettles people: confidence has almost nothing to do with accuracy. "
            "A false memory does not show up blurry with a warning label saying, maybe this didn't happen. "
            "Once your brain stitches together enough vivid detail and emotional weight, it feels indistinguishable from truth. "
            "Feeling one hundred percent sure only measures how smoothly your mind assembled the story—"
            "not whether the story ever happened."
        ),
    },
    {
        "chapter": "The Twist: Why Evolution Built Us This Way",
        "draw": s09_why_evolution,
        "states": [0, 1],
        "narration": (
            "So... but why? If memory is this fragile, why would evolution leave a flaw this massive inside our heads? "
            "Because your brain was never trying to build a perfect museum of the past. "
            "Memory evolved as a flexible prediction engine. "
            "By breaking old experiences into reusable pieces, your mind can mix them together "
            "to imagine new situations, spot danger faster, and prepare for a future that hasn't happened yet. "
            "The exact same creative machinery that occasionally invents a false memory "
            "is the machinery that lets you imagine tomorrow."
        ),
    },
    {
        "chapter": "Final Thought",
        "draw": s10_outro,
        "states": [0],
        "narration": (
            "Your memory isn't a flawless recording of who you were. "
            "It's a living story your brain keeps editing so you're ready for what comes next. "
            "Be honest in the comments: did your brain sneak the word sleep into that list earlier? "
            "And what is one memory you later found out happened completely differently from the way you remembered it?"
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


def _ass_ts(t):
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def write_captions(timeline, path):
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Segoe UI,44,&H00F8FAFF,&H00F8FAFF,&H00080A12,&H80000000,-1,0,0,0,100,100,0,0,1,3,2,2,110,110,48,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    chunk = 8
    for sc in timeline:
        words = sc["narration"].split()
        speech = max(0.5, sc["dur"] - PAD)
        groups = [words[i:i + chunk] for i in range(0, len(words), chunk)]
        weights = [sum(len(w) + 1 for w in g) for g in groups]
        tot = sum(weights) or 1
        t = sc["start"]
        for g, wt in zip(groups, weights):
            seg = speech * wt / tot
            txt = " ".join(g).replace("{", "(").replace("}", ")")
            ev.append(f"Dialogue: 0,{_ass_ts(t)},{_ass_ts(t + seg)},Cap,,0,0,0,,{txt}")
            t += seg
    Path(path).write_text(hdr + "\n".join(ev) + "\n", encoding="utf-8")


def build_ambient_drone(total_secs, out_wav):
    """Generate a subtle, warm, eerie dark-mystery ambient drone bed (100% copyright-free)."""
    expr = (
        "0.28*sin(2*PI*55*t)*(0.75+0.25*sin(2*PI*0.07*t))"
        "+0.18*sin(2*PI*82.41*t)*(0.7+0.3*sin(2*PI*0.05*t+1.2))"
        "+0.09*sin(2*PI*110.2*t)*(0.6+0.4*sin(2*PI*0.11*t+2.1))"
    )
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "lavfi", "-i", f"aevalsrc='{expr}':s=44100:d={total_secs + 2:.2f}",
            "-af", f"lowpass=f=240,afade=t=in:st=0:d=3,afade=t=out:st={max(1, total_secs - 4):.2f}:d=4,volume=0.14",
            str(out_wav),
        ],
        check=True,
    )
    return out_wav


def make_thumbnail(out_jpg, line1, line2, line3, accent_rgb, badge_text="BUT_WHY?"):
    p = ART / "thumb_bg.png"
    tw, th = 1280, 720
    if p.exists():
        img = ImageOps.fit(Image.open(p).convert("RGB"), (tw, th), method=Image.Resampling.LANCZOS)
        img = ImageEnhance.Contrast(img).enhance(1.22)
        img = ImageEnhance.Brightness(img).enhance(1.16)
        img = ImageEnhance.Color(img).enhance(1.18)
    else:
        img = Image.new("RGB", (tw, th), BG_DEEP)

    # Darken ONLY the LEFT third behind typography so the shattering head & shards glow brightly on the right
    grad = Image.linear_gradient("L").rotate(-90).resize((tw, th))
    mask = grad.point(lambda v: int(min(235, max(0, (v - 115) * 2.1))))
    img = Image.composite(Image.new("RGB", (tw, th), (6, 7, 13)), img, mask)

    # Subtle colored edge vignette glow
    glow = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-140, 260, 420, 820], fill=accent_rgb + (58,))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB")

    d = ImageDraw.Draw(img)

    # Tiny brand tag top-left
    d.rounded_rectangle([46, 36, 224, 78], radius=21, fill=(10, 12, 20), outline=CYAN, width=2)
    d.text((69, 45), badge_text[:4], font=fnt(20), fill=WHITE)
    bw = d.textlength(badge_text[:4], font=fnt(20))
    d.text((69 + bw, 45), badge_text[4:], font=fnt(20), fill=CYAN)

    # High-CTR bold 3-line stack (mobile-tested contrast & stroke)
    f_big = fnt(128)
    lines = [(line1, WHITE), (line2, WHITE), (line3, accent_rgb)]
    y = 148
    for txt, col in lines:
        # Soft drop shadow + crisp dark outline
        d.text((54, y + 6), txt, font=f_big, fill=(0, 0, 0), stroke_width=14, stroke_fill=(0, 0, 0))
        d.text((48, y), txt, font=f_big, fill=col, stroke_width=10, stroke_fill=(6, 7, 12))
        y += 146

    # Minimal thin accent bar under text
    d.rounded_rectangle([50, y + 18, 290, y + 29], radius=5, fill=accent_rgb)

    img.save(out_jpg, quality=94)
    return out_jpg


def main():
    if "--thumbs-only" in sys.argv:
        make_thumbnail(OUT / "thumbnail.jpg", "NOT A", "REAL", "MEMORY", CORAL)
        make_thumbnail(OUT / "thumbnail_alt.jpg", "BRAIN", "LIED TO", "YOU?", CYAN)
        print("Thumbnails regenerated.")
        return

    tts_only = "--tts-only" in sys.argv
    skip_clean = "--use-cached-tts" in sys.argv
    if WORK.exists() and not tts_only and not skip_clean:
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)

    print("1/5 synthesizing But_Why? narrator voiceover (Brian -3%, PAD=0.45s)...")
    voices = []
    for i, sc in enumerate(SCENES):
        wav = WORK / f"voice_{i:02d}.wav"
        if not wav.exists():
            synth_voice(sc["narration"], wav)
        voices.append((wav, tts.duration(wav) + PAD))
    if tts_only:
        print(f"TTS cached for {len(voices)} scenes -> {WORK}")
        return

    print("2/5 rendering 1080p cinematic & editorial scenes...")
    clips = []
    chapters = []
    timeline = []
    t0 = 0.0
    sub_idx = 0
    for i, (sc, (wav, dur)) in enumerate(zip(SCENES, voices)):
        chapters.append((t0, sc["chapter"]))
        timeline.append({"start": t0, "dur": dur, "narration": sc["narration"]})
        states = sc["states"]
        # Give extra breath to the final reveal in the DRM test (scene 4)
        if i == 3 and len(states) == 5:
            weights = [0.16, 0.16, 0.16, 0.19, 0.33]
        else:
            weights = [1.0 / len(states)] * len(states)
        sub_files = []
        for s_i, (st, wt) in enumerate(zip(states, weights)):
            st_dur = dur * wt
            png = WORK / f"s{i:02d}_b{s_i:02d}.png"
            sc["draw"](png, st)
            sub_mkv = WORK / f"sub_{sub_idx:03d}.mkv"
            # Subtle slow Ken Burns zoom on artwork-heavy scenes (hook, source monitoring, evolution)
            if i in (0, 5, 8):
                vf = (
                    f"zoompan=z='min(zoom+0.00028,1.045)':x='iw/2-(iw/zoom/2)'"
                    f":y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,setsar=1"
                )
            else:
                vf = f"scale={W}:{H},setsar=1"
            subprocess.run(
                [
                    "ffmpeg", "-y", "-loglevel", "error",
                    "-loop", "1", "-framerate", "30", "-i", str(png),
                    "-vf", vf,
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

    print(f"3/5 building ambient mystery drone + captions ({t0:.1f}s / {t0/60:.2f} min)...")
    write_captions(timeline, WORK / "cap.ass")
    drone_wav = build_ambient_drone(t0, WORK / "drone.wav")

    print("4/5 assembling final 1080p MP4 with loudnorm (-16.5 LUFS)...")
    (WORK / "list.txt").write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in clips))
    out_mp4 = OUT / "video.mp4"
    subprocess.run(
        [
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "concat", "-safe", "0", "-i", "list.txt",
            "-i", str(drone_wav),
            "-filter_complex",
            "[0:v]subtitles=cap.ass[v];"
            "[0:a][1:a]amix=inputs=2:duration=first:dropout_transition=0,"
            "loudnorm=I=-16.5:TP=-1:LRA=11[a]",
            "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
            str(out_mp4.resolve()),
        ],
        cwd=WORK,
        check=True,
    )

    print("5/5 generating high-CTR thumbnails + upload package...")
    thumb_main = make_thumbnail(OUT / "thumbnail.jpg", "NOT A", "REAL", "MEMORY", CORAL)
    thumb_alt = make_thumbnail(OUT / "thumbnail_alt.jpg", "BRAIN", "LIED TO", "YOU?", CYAN)

    chap_lines = "\n".join(f"{fmt_ts(t)} {name}" for t, name in chapters)
    description = (
        "Have you ever remembered something vividly—only to realize later it never actually happened that way?\n\n"
        "In this standalone deep dive, we break down why your brain isn't a video camera, how every recall quietly "
        "rewrites the past (reconsolidation), the live word-list mind trap you can feel in 10 seconds, how one word "
        "changes eyewitness memory, and why evolution built our minds to predict the future instead of archiving the past.\n\n"
        f"Chapters:\n{chap_lines}\n\n"
        "Did your brain sneak the word 'sleep' into the list? Drop your answer—and one memory you discovered happened "
        "differently—in the comments.\n\n"
        "Credits: narration is AI-generated; background ambient soundscape generated procedurally.\n\n"
        "#psychology #falsememories #brainscience #butwhy #humanmind"
    )
    tags = [
        "false memories explained",
        "why brains create false memories",
        "memory reconsolidation",
        "drm effect test",
        "misinformation effect elizabeth loftus",
        "source monitoring error",
        "human psychology documentary",
        "mind tricks psychology",
        "but why",
        "worldneedswhy",
    ]
    meta = {
        "channel": "but_why",
        "channel_name": "But_Why?",
        "channel_handle": "@worldneedswhy",
        "title": TITLE,
        "alt_titles": ALT_TITLES,
        "description": description,
        "tags": tags,
        "duration_seconds": round(t0, 1),
        "format": "long",
        "voice": VOICE,
        "thumbnails": [thumb_main.name, thumb_alt.name],
    }
    (OUT / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")

    md = [f"# {TITLE}\n"] + [f"**{i + 1}. {sc['chapter']}**\n{sc['narration']}\n" for i, sc in enumerate(SCENES)]
    (OUT / "script.md").write_text("\n".join(md), encoding="utf-8")

    checklist = (
        f"CHANNEL: But_Why? (@worldneedswhy)\n"
        f"UPLOAD CHECKLIST (long — Comeback Episode #1)\n\n"
        f"Primary Title (High CTR):\n{TITLE}\n\n"
        f"A/B Test Title Alternatives:\n- {ALT_TITLES[0]}\n- {ALT_TITLES[1]}\n\n"
        f"Thumbnails (Use YouTube Studio 'Test & Compare'):\n"
        f"- thumbnail.jpg      (\"NOT A / REAL / MEMORY\" — Coral accent)\n"
        f"- thumbnail_alt.jpg  (\"BRAIN / LIED TO / YOU?\" — Cyan accent)\n\n"
        f"Description:\n{description}\n\n"
        f"Tags: {', '.join(tags)}\n\n"
        f"Pinned Comment:\n"
        f"Be honest — did your brain hear the word 'sleep' in that list? And what's one memory you later found out "
        f"didn't happen quite the way you remembered it?\n\n"
        f"Before publishing:\n"
        f"- Skim script.md once before uploading.\n"
        f"- Answer YouTube's 'altered or synthetic content' question honestly.\n"
        f"- Set Video category to Education or Science & Technology.\n"
    )
    (OUT / "upload_checklist.txt").write_text(checklist, encoding="utf-8")

    topics.mark("Why Our Brains Create False Memories You Swear Are Real", "done", str(OUT))
    shutil.rmtree(WORK, ignore_errors=True)
    print(f"DONE -> {out_mp4} ({t0:.1f}s / {t0/60:.2f} min)")


if __name__ == "__main__":
    main()
