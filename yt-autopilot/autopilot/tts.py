"""Text to speech: Gemini TTS (natural creator voice, free tier) with automatic fallback to edge-tts."""
import asyncio
import base64
import subprocess
import wave
from pathlib import Path

import requests

from .config import S

GEMINI_API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def duration(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True,
    )
    return float(r.stdout.strip())


async def _edge(text, mp3, voice=None, rate=None):
    import edge_tts
    await edge_tts.Communicate(text, voice or S.VOICE, rate=rate or S.VOICE_RATE).save(str(mp3))


def _to_wav(src, dst):
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-ar", "44100", "-ac", "1", str(dst)],
        check=True,
    )


def _gemini_tts(text, out_wav, voice=None, style=None):
    """Synthesize speech using Gemini TTS (returns raw 24kHz 16-bit mono PCM)."""
    if not S.GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing")
    prompt = f"{style or S.GEMINI_TTS_STYLE}\n\n{text}"
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {
                    "prebuiltVoiceConfig": {
                        "voiceName": voice or S.GEMINI_TTS_VOICE,
                    }
                }
            },
        },
    }
    r = requests.post(
        GEMINI_API.format(model=S.GEMINI_TTS_MODEL),
        params={"key": S.GEMINI_API_KEY},
        json=body,
        timeout=90,
    )
    if r.status_code != 200:
        raise RuntimeError(f"Gemini TTS HTTP {r.status_code}: {r.text[:250]}")
    data = r.json()
    inline = data["candidates"][0]["content"]["parts"][0]["inlineData"]
    pcm = base64.b64decode(inline["data"])
    raw_wav = out_wav.with_suffix(".gemini_raw.wav")
    with wave.open(str(raw_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(24000)
        wf.writeframes(pcm)
    _to_wav(raw_wav, out_wav)
    raw_wav.unlink(missing_ok=True)
    return out_wav


def synth(text, out_wav, voice=None, rate=None):
    out_wav = Path(out_wav)
    if S.MOCK:  # silent audio, length based on word count
        secs = max(1.5, len(text.split()) / 2.6)
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
             "anullsrc=r=44100:cl=mono", "-t", f"{secs:.2f}", str(out_wav)],
            check=True,
        )
        return out_wav

    # 1. Try Gemini TTS first if selected and API key is present
    if S.TTS_PROVIDER == "gemini" and S.GEMINI_API_KEY:
        try:
            return _gemini_tts(text, out_wav)
        except Exception as e:
            print(f"  [tts] Gemini TTS unavailable ({e}); falling back to edge-tts ({voice or S.VOICE})")

    # 2. Fallback (or primary when TTS_PROVIDER=edge): edge-tts with warm Andrew voice
    mp3 = out_wav.with_suffix(".mp3")
    last = None
    for _ in range(3):
        try:
            asyncio.run(_edge(text, mp3, voice=voice, rate=rate))
            _to_wav(mp3, out_wav)
            return out_wav
        except Exception as e:  # network hiccup, retry
            last = e
    raise RuntimeError(f"TTS failed: {last}")
