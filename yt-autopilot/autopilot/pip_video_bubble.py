"""Composite a real lip-synced talking-head video into a circular bottom-right PiP bubble
with our signature AutoFlow AI electric-blue -> gold ring border.

Usage:
    python autopilot/pip_video_bubble.py <main_video.mp4> <lipsync_output.mp4> <output.mp4>
"""
import json
import os
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

WINGET_FFMPEG_BIN = Path(
    r"C:\Users\UshaKiranAlluri\AppData\Local\Microsoft\WinGet\Packages"
    r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
)
if WINGET_FFMPEG_BIN.exists() and str(WINGET_FFMPEG_BIN) not in os.environ.get("PATH", ""):
    os.environ["PATH"] = str(WINGET_FFMPEG_BIN) + os.pathsep + os.environ.get("PATH", "")


def _probe_dims(video_path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-of", "json", str(video_path)],
        capture_output=True, text=True, check=True,
    )
    s = json.loads(r.stdout)["streams"][0]
    return int(s["width"]), int(s["height"])


def _make_mask_and_ring(diameter, mask_png, ring_png):
    # Supersampled circular alpha mask
    ms = diameter * 4
    m = Image.new("L", (ms, ms), 0)
    ImageDraw.Draw(m).ellipse([4, 4, ms - 4, ms - 4], fill=255)
    m.resize((diameter, diameter), Image.Resampling.LANCZOS).save(mask_png)

    # Outer glowing ring overlay
    pad = 24
    box = diameter + pad * 2
    ring = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    glow = Image.new("RGBA", (box, box), (0, 0, 0, 0))
    cx = cy = box // 2
    r = diameter // 2 + 4
    ImageDraw.Draw(glow).ellipse([cx - r, cy - r, cx + r, cy + r], outline=(37, 99, 235, 220), width=8)
    glow = glow.filter(ImageFilter.GaussianBlur(8))
    ring.alpha_composite(glow)
    ImageDraw.Draw(ring).ellipse([cx - r, cy - r, cx + r, cy + r], outline=(250, 204, 21, 255), width=5)
    ring.save(ring_png)
    return pad, box


def composite_talking_bubble(main_video, lipsync_video, out_video, diameter=None, margin_x=None, margin_y=None):
    main_video = Path(main_video)
    lipsync_video = Path(lipsync_video)
    out_video = Path(out_video)
    W, H = _probe_dims(main_video)
    is_short = H > W
    diameter = diameter or (240 if is_short else 260)
    margin_x = margin_x or (56 if is_short else 48)
    margin_y = margin_y or (72 if is_short else 48)

    work = out_video.parent / "_pip_tmp"
    work.mkdir(parents=True, exist_ok=True)
    mask_png = work / "mask.png"
    ring_png = work / "ring.png"
    pad, box = _make_mask_and_ring(diameter, mask_png, ring_png)

    rx = W - box - margin_x
    ry = H - box - margin_y
    cx = rx + pad
    cy = ry + pad

    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", str(main_video),
        "-i", str(lipsync_video),
        "-loop", "1", "-i", str(mask_png),
        "-loop", "1", "-i", str(ring_png),
        "-filter_complex",
        (
            f"[1:v]scale={diameter}:{diameter}:force_original_aspect_ratio=increase,"
            f"crop={diameter}:{diameter},format=rgba[pip_rgb];"
            f"[2:v]format=gray[m];"
            f"[pip_rgb][m]alphamerge[pip_circle];"
            f"[0:v][pip_circle]overlay={cx}:{cy}:shortest=1[v1];"
            f"[v1][3:v]overlay={rx}:{ry}:shortest=1[v]"
        ),
        "-map", "[v]", "-map", "0:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "copy", "-movflags", "+faststart",
        str(out_video),
    ]
    subprocess.run(cmd, check=True)
    for f in (mask_png, ring_png):
        f.unlink(missing_ok=True)
    work.rmdir()
    print(f"DONE -> {out_video}")
    return out_video


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("Usage: python autopilot/pip_video_bubble.py <main_video.mp4> <lipsync_output.mp4> <output.mp4>")
        sys.exit(1)
    composite_talking_bubble(sys.argv[1], sys.argv[2], sys.argv[3])
