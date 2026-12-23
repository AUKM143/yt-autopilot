"""Settings and multi-channel profile loader.

Shared API keys come from environment variables / .env.
Per-channel identity, voice, style, topic queue, assets, and output live in
channels/<channel_id>/profile.json (selected via --channel or ACTIVE_CHANNEL).
"""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_dotenv():
    p = ROOT / ".env"
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_dotenv()


def _b(name, default="0"):
    return os.environ.get(name, default).strip().lower() in ("1", "true", "yes", "on")


def _resolve_path(val, default):
    if not val:
        return default
    p = Path(val)
    return p if p.is_absolute() else (ROOT / p)


DEFAULT_PALETTES = [
    ((14, 22, 44), (30, 58, 110), (255, 196, 0)),
    ((28, 14, 44), (70, 34, 110), (255, 120, 160)),
    ((8, 38, 36), (18, 84, 78), (120, 255, 200)),
    ((40, 18, 18), (100, 40, 36), (255, 170, 80)),
]

_BASE = {
    "CHANNEL": os.environ.get("ACTIVE_CHANNEL", "autoflow").strip().lower() or "autoflow",
    "CHANNEL_NAME": os.environ.get("CHANNEL_NAME", "My Channel"),
    "CHANNEL_HANDLE": os.environ.get("CHANNEL_HANDLE", ""),
    "NICHE": os.environ.get(
        "NICHE",
        "practical AI tools and automation for beginners in India "
        "(free tools, step-by-step, no coding background assumed)",
    ),
    "TARGET_AUDIENCE": "beginners in India looking for practical free tools",
    "LANGUAGE": os.environ.get("LANGUAGE", "English"),
    "SCRIPT_STYLE": os.environ.get("SCRIPT_STYLE", "tutorial").strip().lower(),
    "SCRIPT_INSTRUCTIONS": "",
    "IDEA_INSTRUCTIONS": "",
    "TRENDING_QUERY_HINT": "what beginners in India are asking about and searching for right now in this niche",
    "LONG_WORDS": (520, 720),
    "LONG_SCENES": (9, 13),
    "LONG_DURATION_RANGE": (150, 330),
    "SHORT_WORDS": (85, 135),
    "SHORT_SCENES": (5, 7),
    "CARD_PALETTES": DEFAULT_PALETTES,
    "TOP_TEXT_COLOR": "&H0000D7FF",
    "THUMB_ACCENT_COLOR": (255, 215, 0),
    "TTS_PROVIDER": os.environ.get("TTS_PROVIDER", "edge").strip().lower(),
    "GEMINI_TTS_MODEL": os.environ.get("GEMINI_TTS_MODEL", "gemini-2.5-flash-preview-tts"),
    "GEMINI_TTS_VOICE": os.environ.get("GEMINI_TTS_VOICE", "Charon"),
    "GEMINI_TTS_STYLE": os.environ.get(
        "GEMINI_TTS_STYLE",
        "Speak warmly, naturally, and clearly like a helpful YouTube tech creator. Natural pacing, crisp articulation.",
    ),
    "VOICE": os.environ.get("VOICE", "en-US-AndrewMultilingualNeural"),
    "VOICE_RATE": os.environ.get("VOICE_RATE", "+4%"),
    "CAPTION_FONT": os.environ.get("CAPTION_FONT", "Arial"),
    "OUT_DIR": Path(os.environ.get("OUT_DIR", str(ROOT / "output"))),
    "ASSETS": ROOT / "assets",
    "MUSIC_DIR": ROOT / "assets" / "music",
    "FOOTAGE_DIR": ROOT / "assets" / "footage",
    "TOPICS_CSV": ROOT / "topics.csv",
    "PAD": 0.35,  # seconds of silence after each scene's narration
}


class S:
    # Shared API keys (free to create)
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
    PEXELS_API_KEY = os.environ.get("PEXELS_API_KEY", "")
    PIXABAY_API_KEY = os.environ.get("PIXABAY_API_KEY", "")
    GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")

    MOCK = _b("MOCK")
    CHANNELS_DIR = ROOT / "channels"
    CACHE_DIR = ROOT / ".cache"

    # Populated by load_channel()
    CHANNEL = _BASE["CHANNEL"]
    CHANNEL_NAME = _BASE["CHANNEL_NAME"]
    CHANNEL_HANDLE = _BASE["CHANNEL_HANDLE"]
    NICHE = _BASE["NICHE"]
    TARGET_AUDIENCE = _BASE["TARGET_AUDIENCE"]
    LANGUAGE = _BASE["LANGUAGE"]
    SCRIPT_STYLE = _BASE["SCRIPT_STYLE"]
    SCRIPT_INSTRUCTIONS = _BASE["SCRIPT_INSTRUCTIONS"]
    IDEA_INSTRUCTIONS = _BASE["IDEA_INSTRUCTIONS"]
    TRENDING_QUERY_HINT = _BASE["TRENDING_QUERY_HINT"]
    LONG_WORDS = _BASE["LONG_WORDS"]
    LONG_SCENES = _BASE["LONG_SCENES"]
    LONG_DURATION_RANGE = _BASE["LONG_DURATION_RANGE"]
    SHORT_WORDS = _BASE["SHORT_WORDS"]
    SHORT_SCENES = _BASE["SHORT_SCENES"]
    CARD_PALETTES = _BASE["CARD_PALETTES"]
    TOP_TEXT_COLOR = _BASE["TOP_TEXT_COLOR"]
    THUMB_ACCENT_COLOR = _BASE["THUMB_ACCENT_COLOR"]
    TTS_PROVIDER = _BASE["TTS_PROVIDER"]
    GEMINI_TTS_MODEL = _BASE["GEMINI_TTS_MODEL"]
    GEMINI_TTS_VOICE = _BASE["GEMINI_TTS_VOICE"]
    GEMINI_TTS_STYLE = _BASE["GEMINI_TTS_STYLE"]
    VOICE = _BASE["VOICE"]
    VOICE_RATE = _BASE["VOICE_RATE"]
    CAPTION_FONT = _BASE["CAPTION_FONT"]
    OUT_DIR = _BASE["OUT_DIR"]
    ASSETS = _BASE["ASSETS"]
    MUSIC_DIR = _BASE["MUSIC_DIR"]
    FOOTAGE_DIR = _BASE["FOOTAGE_DIR"]
    TOPICS_CSV = _BASE["TOPICS_CSV"]
    PAD = _BASE["PAD"]


def list_channels():
    """Return sorted list of channel dicts discovered under channels/*/profile.json."""
    out = []
    if not S.CHANNELS_DIR.exists():
        return out
    for pf in sorted(S.CHANNELS_DIR.glob("*/profile.json")):
        try:
            data = json.loads(pf.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        cid = pf.parent.name
        out.append({
            "id": cid,
            "name": data.get("channel_name") or _BASE["CHANNEL_NAME"] if cid == "autoflow" else (data.get("channel_name") or cid),
            "handle": data.get("handle", ""),
            "style": data.get("script_style", "tutorial"),
            "topics_csv": str(_resolve_path(data.get("topics_csv"), pf.parent / "topics.csv")),
            "out_dir": str(_resolve_path(data.get("out_dir"), pf.parent / "output")),
        })
    return out


def load_channel(channel_id=None):
    """Apply channels/<channel_id>/profile.json onto S, falling back to .env defaults."""
    for k, v in _BASE.items():
        setattr(S, k, v)

    cid = (channel_id or _BASE["CHANNEL"]).strip().lower()
    S.CHANNEL = cid
    cdir = S.CHANNELS_DIR / cid
    pf = cdir / "profile.json"
    if not pf.exists():
        avail = [c["id"] for c in list_channels()]
        if channel_id:
            raise ValueError(f"Unknown channel '{cid}'. Available channels: {', '.join(avail) or 'none'}")
        return S

    data = json.loads(pf.read_text(encoding="utf-8"))

    str_map = {
        "channel_name": "CHANNEL_NAME",
        "handle": "CHANNEL_HANDLE",
        "niche": "NICHE",
        "target_audience": "TARGET_AUDIENCE",
        "language": "LANGUAGE",
        "script_style": "SCRIPT_STYLE",
        "script_instructions": "SCRIPT_INSTRUCTIONS",
        "idea_instructions": "IDEA_INSTRUCTIONS",
        "trending_query_hint": "TRENDING_QUERY_HINT",
        "tts_provider": "TTS_PROVIDER",
        "gemini_tts_model": "GEMINI_TTS_MODEL",
        "gemini_tts_voice": "GEMINI_TTS_VOICE",
        "gemini_tts_style": "GEMINI_TTS_STYLE",
        "voice": "VOICE",
        "voice_rate": "VOICE_RATE",
        "caption_font": "CAPTION_FONT",
        "top_text_color": "TOP_TEXT_COLOR",
    }
    for jk, sk in str_map.items():
        if jk in data and data[jk] not in (None, ""):
            val = str(data[jk])
            if jk in ("script_style", "tts_provider"):
                val = val.strip().lower()
            setattr(S, sk, val)

    if "pad" in data and data["pad"] is not None:
        S.PAD = float(data["pad"])
    if "long_words" in data and len(data["long_words"]) == 2:
        S.LONG_WORDS = tuple(int(x) for x in data["long_words"])
    if "long_scenes" in data and len(data["long_scenes"]) == 2:
        S.LONG_SCENES = tuple(int(x) for x in data["long_scenes"])
    if "long_duration_range" in data and len(data["long_duration_range"]) == 2:
        S.LONG_DURATION_RANGE = tuple(int(x) for x in data["long_duration_range"])
    if "short_words" in data and len(data["short_words"]) == 2:
        S.SHORT_WORDS = tuple(int(x) for x in data["short_words"])
    if "short_scenes" in data and len(data["short_scenes"]) == 2:
        S.SHORT_SCENES = tuple(int(x) for x in data["short_scenes"])
    if "card_palettes" in data and data["card_palettes"]:
        S.CARD_PALETTES = [tuple(tuple(int(c) for c in col) for col in pal) for pal in data["card_palettes"]]
    if "thumb_accent_color" in data and len(data["thumb_accent_color"]) == 3:
        S.THUMB_ACCENT_COLOR = tuple(int(c) for c in data["thumb_accent_color"])

    S.OUT_DIR = _resolve_path(data.get("out_dir"), cdir / "output")
    S.ASSETS = _resolve_path(data.get("assets_dir"), cdir / "assets")
    S.MUSIC_DIR = _resolve_path(data.get("music_dir"), S.ASSETS / "music")
    S.FOOTAGE_DIR = _resolve_path(data.get("footage_dir"), S.ASSETS / "footage")
    S.TOPICS_CSV = _resolve_path(data.get("topics_csv"), cdir / "topics.csv")
    return S


load_channel()


def dims(fmt):
    return (1080, 1920) if fmt == "short" else (1920, 1080)
