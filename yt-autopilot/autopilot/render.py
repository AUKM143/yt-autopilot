"""Rendering: text cards, per-scene clips, burned-in captions, final assembly, thumbnail."""
import random
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

from .config import S

_FONTS = ["DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf", "Helvetica.ttc",
          "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
          "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
          "C:/Windows/Fonts/arialbd.ttf"]
_PALETTES = [((14, 22, 44), (30, 58, 110), (255, 196, 0)),
             ((28, 14, 44), (70, 34, 110), (255, 120, 160)),
             ((8, 38, 36), (18, 84, 78), (120, 255, 200)),
             ((40, 18, 18), (100, 40, 36), (255, 170, 80))]


def _run(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("ffmpeg failed:\n" + " ".join(map(str, cmd)) + "\n" + r.stderr[-1500:])


def _font(size):
    for f in _FONTS:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def _wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _gradient(W, H, c1, c2):
    g = Image.linear_gradient("L").resize((W, H))
    return ImageOps.colorize(g, black=c1, white=c2)


def card_png(heading, lines, W, H, path, idx=0):
    palettes = S.CARD_PALETTES or _PALETTES
    c1, c2, accent = palettes[idx % len(palettes)]
    img = _gradient(W, H, c1, c2)
    d = ImageDraw.Draw(img)
    mx = int(W * 0.08)
    hf, lf = _font(84), _font(54)
    hl = _wrap(d, heading, hf, W - 2 * mx - 30)
    ll = []
    for ln in lines:
        ll += [("• " if i == 0 else "   ") + t for i, t in enumerate(_wrap(d, ln, lf, W - 2 * mx - 30))]
    total = len(hl) * 100 + 40 + len(ll) * 72
    y = max(int(H * 0.08), int((H * 0.72 - total) / 2))
    d.rectangle([mx - 28, y, mx - 14, y + total - 20], fill=accent)
    for t in hl:
        d.text((mx, y), t, font=hf, fill=(255, 255, 255))
        y += 100
    y += 40
    for t in ll:
        d.text((mx, y), t, font=lf, fill=(225, 232, 245))
        y += 72
    img.save(path)
    return path


def scene_clip(idx, source, dur, wav, W, H, work):
    """source = ('video', path) or ('image', path). Returns an .mkv with video + padded audio."""
    out = work / f"scene_{idx:02d}.mkv"
    kind, path = source
    if kind == "video":
        pre = ["-stream_loop", "-1", "-i", str(path)]
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1"
    else:
        pre = ["-loop", "1", "-framerate", "30", "-i", str(path)]
        vf = (f"zoompan=z='min(zoom+0.0003,1.06)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
              f":d=1:s={W}x{H}:fps=30,setsar=1")
    cmd = (["ffmpeg", "-y", "-loglevel", "error"] + pre + ["-i", str(wav),
           "-map", "0:v:0", "-map", "1:a:0", "-vf", vf, "-af", f"apad=whole_dur={dur:.3f}",
           "-t", f"{dur:.3f}", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
           "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", "-ar", "44100", "-ac", "1", str(out)])
    _run(cmd)
    return out


def _ts(t):
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def write_ass(timeline, path, W, H, fmt):
    """timeline: list of dicts {start, dur, narration, on_screen_text}."""
    short = fmt == "short"
    cap_size, top_size = (78, 84) if short else (58, 64)
    cap_mv, top_mv = (420, 260) if short else (80, 70)
    chunk = 3 if short else 7
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{S.CAPTION_FONT},{cap_size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,4,0,2,60,60,{cap_mv},1
Style: Top,{S.CAPTION_FONT},{top_size},{S.TOP_TEXT_COLOR},{S.TOP_TEXT_COLOR},&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,5,0,8,60,60,{top_mv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    ev = []
    for sc in timeline:
        words = sc["narration"].split()
        speech = max(0.5, sc["dur"] - S.PAD)
        groups = [words[i:i + chunk] for i in range(0, len(words), chunk)]
        weights = [sum(len(w) + 1 for w in g) for g in groups]
        tot = sum(weights) or 1
        t = sc["start"]
        for g, wt in zip(groups, weights):
            seg = speech * wt / tot
            txt = " ".join(g).replace("{", "(").replace("}", ")")
            ev.append(f"Dialogue: 0,{_ts(t)},{_ts(t + seg)},Cap,,0,0,0,,{txt}")
            t += seg
        if sc.get("on_screen_text"):
            ev.append(f"Dialogue: 1,{_ts(sc['start'] + 0.2)},{_ts(sc['start'] + min(3.5, sc['dur']))},Top,,0,0,0,,"
                      f"{sc['on_screen_text']}")
    Path(path).write_text(hdr + "\n".join(ev) + "\n", encoding="utf-8")


def _pick_music():
    if not S.MUSIC_DIR.exists():
        return None
    files = [p for p in S.MUSIC_DIR.glob("*") if p.suffix.lower() in (".mp3", ".wav", ".m4a", ".ogg")]
    return random.choice(files) if files else None


def assemble(clips, ass_name, out_mp4, work):
    (work / "list.txt").write_text("".join(f"file '{c.resolve().as_posix()}'\n" for c in clips))
    music = _pick_music()
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "list.txt"]
    if music:
        cmd += ["-stream_loop", "-1", "-i", str(music), "-filter_complex",
                f"[0:v]subtitles={ass_name}[v];[1:a]volume=0.07[m];"
                "[0:a][m]amix=inputs=2:duration=first:dropout_transition=0,volume=2[a]",
                "-map", "[v]", "-map", "[a]"]
    else:
        cmd += ["-vf", f"subtitles={ass_name}"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(Path(out_mp4).resolve())]
    _run(cmd, cwd=work)
    return music


def thumbnail(video, text, out_jpg, work):
    frame = work / "thumb_frame.jpg"
    # take the frame from the first scene clip (no burned-in captions)
    _run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1", "-i", str(video), "-frames:v", "1", str(frame)])
    W, H = 1280, 720
    img = ImageOps.fit(Image.open(frame).convert("RGB"), (W, H))
    shade = Image.linear_gradient("L").rotate(90).resize((W, H))  # dark on left
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, shade.point(lambda v: int(v * 0.8)))
    d = ImageDraw.Draw(img)
    f = _font(130)
    lines = _wrap(d, (text or "").upper(), f, int(W * 0.62))[:3]
    y = (H - len(lines) * 150) // 2
    for i, t in enumerate(lines):
        d.text((60, y), t, font=f, fill=S.THUMB_ACCENT_COLOR if i == len(lines) - 1 else (255, 255, 255),
               stroke_width=8, stroke_fill=(0, 0, 0))
        y += 150
    img.save(out_jpg, quality=92)
    return out_jpg
