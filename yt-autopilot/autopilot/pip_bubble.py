"""Reusable audio-reactive circular presenter PiP bubble overlay.

Reads the video's real audio RMS envelope at 30 fps and renders a crisp,
smoothly pulsing electric-blue -> gold glowing ring around the circular avatar
in the bottom-right corner. Zero external APIs, ₹0, fast CPU rendering.
"""
import array
import json
import math
import subprocess
import tempfile
import wave
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

DEFAULT_AVATAR = Path(r"c:\Users\UshaKiranAlluri\Downloads\yt-autopilot\branding\presenter_avatar.png")


def _probe_video(video_path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-show_entries", "format=duration",
         "-of", "json", str(video_path)],
        capture_output=True, text=True, check=True,
    )
    info = json.loads(r.stdout)
    s = info["streams"][0]
    return int(s["width"]), int(s["height"]), float(info["format"]["duration"])


def _audio_envelope(video_path, fps, total_frames):
    """Return smoothed 0..1 amplitude envelope for each video frame."""
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
        wav_path = Path(tmp.name)
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-i", str(video_path),
             "-ar", "16000", "-ac", "1", "-c:a", "pcm_s16le", str(wav_path)],
            check=True,
        )
        with wave.open(str(wav_path), "rb") as wf:
            sr = wf.getframerate()
            raw = wf.readframes(wf.getnframes())
    finally:
        wav_path.unlink(missing_ok=True)

    samples = array.array("h")
    samples.frombytes(raw)
    win = max(1, int(sr / fps))
    raw_rms = []
    for i in range(total_frames):
        s0 = i * win
        s1 = min(len(samples), s0 + win)
        if s0 >= len(samples) or s1 <= s0:
            raw_rms.append(0.0)
            continue
        acc = 0.0
        for v in samples[s0:s1]:
            acc += v * v
        raw_rms.append(math.sqrt(acc / (s1 - s0)))

    # Normalize robustly to 95th percentile so voice peaks hit ~1.0 cleanly
    nz = sorted(x for x in raw_rms if x > 150)
    ref = nz[int(len(nz) * 0.92)] if nz else 1.0
    env = []
    cur = 0.0
    for x in raw_rms:
        target = max(0.0, min(1.0, (x - 180.0) / max(1.0, ref - 180.0)))
        # Fast attack, smooth natural decay
        alpha = 0.45 if target > cur else 0.16
        cur = cur + (target - cur) * alpha
        env.append(cur)
    return env


def apply_pip_bubble(
    video_in,
    video_out,
    avatar_png=DEFAULT_AVATAR,
    fps=30,
    diameter=None,
    margin_x=None,
    margin_y=None,
):
    """Overlay an audio-reactive circular presenter bubble in the bottom-right corner."""
    video_in = Path(video_in)
    video_out = Path(video_out)
    W, H, dur = _probe_video(video_in)
    total_frames = int(math.ceil(dur * fps))

    # Smart defaults for Short (9:16) vs Long (16:9)
    is_short = H > W
    if diameter is None:
        diameter = 230 if is_short else 250
    if margin_x is None:
        margin_x = 56 if is_short else 48
    if margin_y is None:
        margin_y = 70 if is_short else 44

    # Square overlay canvas large enough for outer glow pulse
    pad = 42
    box = diameter + pad * 2
    px = W - box - margin_x + pad
    py = H - box - margin_y + pad

    av = Image.open(avatar_png).convert("RGBA").resize((diameter, diameter), Image.Resampling.LANCZOS)
    env = _audio_envelope(video_in, fps, total_frames)

    # Pre-render 12 quantized pulse frames (0..11) for ultra-fast compositing!
    # Looks identical to continuous animation while rendering 10x faster on CPU.
    levels = 12
    cache = []
    cx = cy = box // 2
    r_base = diameter // 2
    for lv in range(levels):
        a = lv / (levels - 1)  # 0.0 -> 1.0
        frame = Image.new("RGBA", (box, box), (0, 0, 0, 0))

        # Soft outer glow ring (electric blue -> bright gold at speech peaks)
        glow_r = r_base + 5 + int(a * 16)
        glow_col = (
            int(37 + (250 - 37) * a),
            int(99 + (204 - 99) * a),
            int(235 + (21 - 235) * a),
            int(95 + 150 * a),
        )
        glow_layer = Image.new("RGBA", (box, box), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow_layer)
        gd.ellipse(
            [cx - glow_r, cy - glow_r, cx + glow_r, cy + glow_r],
            outline=glow_col,
            width=4 + int(a * 8),
        )
        glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(7 + int(a * 6)))
        frame.alpha_composite(glow_layer)

        # Subtle dark backing shadow
        d = ImageDraw.Draw(frame)
        ring_r = r_base + 3 + int(a * 5)
        ring_col = (
            int(56 + (250 - 56) * a),
            int(128 + (204 - 128) * a),
            int(248 + (21 - 248) * a),
            255,
        )
        d.ellipse(
            [cx - ring_r, cy - ring_r, cx + ring_r, cy + ring_r],
            fill=(10, 14, 28, 255),
            outline=ring_col,
            width=3 + int(a * 4),
        )

        # Paste circular avatar dead center
        frame.alpha_composite(av, (pad, pad))

        # Crisp thin inner border
        d = ImageDraw.Draw(frame)
        d.ellipse([pad, pad, pad + diameter, pad + diameter], outline=(255, 255, 255, 45), width=2)
        cache.append(frame.tobytes())

    # Stream RGBA frames into ffmpeg overlay filter
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", str(video_in),
        "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{box}x{box}", "-r", str(fps), "-i", "-",
        "-filter_complex", f"[0:v][1:v]overlay={px}:{py}:shortest=1[v]",
        "-map", "[v]", "-map", "0:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart",
        str(video_out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    try:
        for i in range(total_frames):
            lv = int(round(env[i] * (levels - 1)))
            lv = max(0, min(levels - 1, lv))
            proc.stdin.write(cache[lv])
    except BrokenPipeError:
        pass
    finally:
        proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg PiP overlay failed with exit code {rc}")
    return video_out
