"""Copyright-safe footage: Pexels API, Pixabay API (both free commercial use),
plus your own clips dropped into assets/footage/."""
import random
from pathlib import Path

import requests

from .config import S


def _pexels(query, fmt, need_secs, used):
    if S.MOCK or not S.PEXELS_API_KEY:
        return None
    try:
        r = requests.get(
            "https://api.pexels.com/v1/videos/search",
            headers={"Authorization": S.PEXELS_API_KEY},
            params={"query": query, "orientation": "portrait" if fmt == "short" else "landscape", "per_page": 15},
            timeout=30,
        )
        r.raise_for_status()
        vids = r.json().get("videos", [])
    except Exception as e:
        print(f"  pexels search failed for '{query}': {e}")
        return None
    random.shuffle(vids)
    target_w = 1080 if fmt == "short" else 1920
    for v in vids:
        name = f"pexels_{v['id']}.mp4"
        if name in used:
            continue
        files = [f for f in v.get("video_files", []) if f.get("file_type") == "video/mp4" and f.get("width")]
        if not files:
            continue
        files.sort(key=lambda f: (f["width"] < 1280, abs(f["width"] - target_w)))
        dest = S.CACHE_DIR / name
        if not dest.exists():
            try:
                S.CACHE_DIR.mkdir(parents=True, exist_ok=True)
                with requests.get(files[0]["link"], stream=True, timeout=120) as resp:
                    resp.raise_for_status()
                    with open(dest, "wb") as fh:
                        for chunk in resp.iter_content(1 << 20):
                            fh.write(chunk)
            except Exception as e:
                print(f"  download failed: {e}")
                dest.unlink(missing_ok=True)
                continue
        used.add(name)
        return dest
    return None


def _pixabay(query, fmt, need_secs, used):
    if S.MOCK or not S.PIXABAY_API_KEY:
        return None
    try:
        r = requests.get(
            "https://pixabay.com/api/videos/",
            params={
                "key": S.PIXABAY_API_KEY,
                "q": query,
                "video_type": "film",
                "per_page": 15,
            },
            timeout=30,
        )
        r.raise_for_status()
        hits = r.json().get("hits", [])
    except Exception as e:
        print(f"  pixabay search failed for '{query}': {e}")
        return None
    random.shuffle(hits)
    target_w = 1080 if fmt == "short" else 1920
    want_portrait = fmt == "short"
    # Prefer matching orientation first, then any clip
    def _best_file(videos):
        candidates = [
            f for f in (videos.get("large"), videos.get("medium"), videos.get("small"))
            if isinstance(f, dict) and f.get("url") and f.get("width")
        ]
        if not candidates:
            return None
        candidates.sort(key=lambda f: (f["width"] < 1280, abs(f["width"] - target_w)))
        return candidates[0]

    ordered = []
    for h in hits:
        bf = _best_file(h.get("videos") or {})
        if not bf:
            continue
        is_portrait = (bf.get("height") or 0) > (bf.get("width") or 0)
        ordered.append((0 if is_portrait == want_portrait else 1, h, bf))
    ordered.sort(key=lambda x: x[0])

    for _, h, bf in ordered:
        name = f"pixabay_{h['id']}.mp4"
        if name in used:
            continue
        dest = S.CACHE_DIR / name
        if not dest.exists():
            try:
                S.CACHE_DIR.mkdir(parents=True, exist_ok=True)
                with requests.get(bf["url"], stream=True, timeout=120) as resp:
                    resp.raise_for_status()
                    with open(dest, "wb") as fh:
                        for chunk in resp.iter_content(1 << 20):
                            fh.write(chunk)
            except Exception as e:
                print(f"  download failed: {e}")
                dest.unlink(missing_ok=True)
                continue
        used.add(name)
        return dest
    return None


def _local(used):
    files = [p for p in S.FOOTAGE_DIR.glob("*") if p.suffix.lower() in (".mp4", ".mov", ".mkv", ".webm")]
    files = [p for p in files if f"local_{p.name}" not in used] or files
    if not files:
        return None
    p = random.choice(files)
    used.add(f"local_{p.name}")
    return p


def get_clip(query, fmt, need_secs, used):
    """Return a Path to a video file, or None (the caller then renders a text card instead)."""
    return _pexels(query, fmt, need_secs, used) or _pixabay(query, fmt, need_secs, used) or _local(used)
