"""Sarvam AI speech-to-text client.

The API key is read server-side from the environment (or `.env`) and never
reaches the browser: the page posts raw audio bytes to this service, and this
module is the only thing that talks to Sarvam.
"""

from __future__ import annotations

import os
import base64
import shutil
import subprocess
import tempfile
from pathlib import Path

import httpx

SARVAM_STT_URL = "https://api.sarvam.ai/speech-to-text"
SARVAM_TTS_URL = "https://api.sarvam.ai/text-to-speech"
DEFAULT_MODEL = "saaras:v3"
DEFAULT_TTS_MODEL = "bulbul:v3"
DEFAULT_TTS_SPEAKER = "shubh"
MAX_AUDIO_BYTES = 12 * 1024 * 1024  # Sarvam's REST path is for clips under ~30s
MAX_TTS_CHARS = 2500

# Browser MediaRecorder usually emits WebM/Opus, but Sarvam's STT endpoint
# accepts WAV/MP3-style uploads. Unsupported browser formats are transcoded to
# WAV on the server before being sent to Sarvam.
_SARVAM_EXT_BY_MIME = {
    "audio/mpeg": "mp3",
    "audio/mp3": "mp3",
    "audio/mpeg3": "mp3",
    "audio/x-mpeg-3": "mp3",
    "audio/x-mp3": "mp3",
    "audio/wav": "wav",
    "audio/x-wav": "wav",
    "audio/wave": "wav",
    "audio/pcm": "wav",
    "audio/pcm_s16le": "wav",
    "audio/flac": "flac",
}


def load_dotenv(path: Path = Path(".env")) -> None:
    """Load simple KEY=VALUE lines without overriding the process environment."""

    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def api_key() -> str | None:
    """Sarvam key, accepting either the `.env` spelling or the conventional one."""

    load_dotenv()
    for name in ("SARVAM_API_KEY", "sarvam_api", "SARVAM_API"):
        value = os.getenv(name)
        if value:
            return value.strip()
    return None


def extension_for(content_type: str | None) -> str:
    base = (content_type or "").split(";")[0].strip().lower()
    return _SARVAM_EXT_BY_MIME.get(base, "wav")


def sarvam_accepts(content_type: str | None) -> bool:
    base = (content_type or "").split(";")[0].strip().lower()
    return base in _SARVAM_EXT_BY_MIME


def convert_to_wav(audio: bytes, content_type: str | None) -> bytes:
    """Transcode browser-recorded audio to mono 16 kHz WAV for Sarvam."""
    if shutil.which("ffmpeg") is None:
        raise RuntimeError(
            "Server recorded browser audio, but ffmpeg is not installed to convert it to WAV"
        )

    suffix = "." + (content_type or "webm").split(";")[0].split("/")[-1].replace("x-", "")
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / f"input{suffix}"
        dst = Path(tmp) / "speech.wav"
        src.write_bytes(audio)
        proc = subprocess.run(
            [
                "ffmpeg",
                "-hide_banner",
                "-loglevel",
                "error",
                "-y",
                "-i",
                str(src),
                "-ac",
                "1",
                "-ar",
                "16000",
                "-c:a",
                "pcm_s16le",
                str(dst),
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if proc.returncode != 0 or not dst.exists() or dst.stat().st_size == 0:
            error = proc.stderr.decode("utf-8", "replace").strip()
            raise RuntimeError(f"Could not convert microphone audio to WAV: {error[:200]}")
        return dst.read_bytes()


async def transcribe(
    audio: bytes,
    *,
    content_type: str | None = None,
    language_code: str = "hi-IN",
    model: str = DEFAULT_MODEL,
    timeout: float = 60.0,
) -> dict:
    """Send one audio clip to Sarvam and return its transcript.

    Raises RuntimeError with a caller-safe message; the API key is never
    included in any raised text.
    """

    key = api_key()
    if not key:
        raise RuntimeError(
            "No Sarvam API key. Set SARVAM_API_KEY in the environment or `sarvam_api` in .env"
        )
    if not audio:
        raise ValueError("Empty audio")
    if len(audio) > MAX_AUDIO_BYTES:
        raise ValueError(f"Audio too large ({len(audio) // 1024} KB); keep clips under ~30 seconds")

    upload_audio = audio
    upload_type = (content_type or "audio/webm").split(";")[0].strip().lower()
    if not sarvam_accepts(upload_type):
        upload_audio = convert_to_wav(audio, content_type)
        upload_type = "audio/wav"

    files = {"file": (f"speech.{extension_for(upload_type)}", upload_audio, upload_type)}
    data = {"model": model, "language_code": language_code}

    async with httpx.AsyncClient(timeout=timeout) as client:
        response = await client.post(
            SARVAM_STT_URL, headers={"api-subscription-key": key}, files=files, data=data
        )

    if response.status_code == 401:
        raise RuntimeError("Sarvam rejected the API key (401)")
    if response.status_code == 429:
        raise RuntimeError("Sarvam rate limit reached (429) — wait a moment and retry")
    if response.status_code >= 400:
        raise RuntimeError(f"Sarvam error {response.status_code}: {response.text[:200]}")

    payload = response.json()
    return {
        "transcript": (payload.get("transcript") or "").strip(),
        "language_code": payload.get("language_code"),
        "request_id": payload.get("request_id"),
    }


async def text_to_speech(
    text: str,
    *,
    language_code: str = "hi-IN",
    speaker: str = DEFAULT_TTS_SPEAKER,
    model: str = DEFAULT_TTS_MODEL,
    pace: float = 0.95,
    temperature: float = 0.35,
    timeout: float = 60.0,
) -> dict:
    """Convert text to WAV audio using Sarvam TTS."""

    key = api_key()
    if not key:
        raise RuntimeError(
            "No Sarvam API key. Set SARVAM_API_KEY in the environment or `sarvam_api` in .env"
        )

    text = text.strip()
    if not text:
        raise ValueError("Text must not be empty")
    if len(text) > MAX_TTS_CHARS:
        raise ValueError(f"Text too long for TTS ({len(text)} chars); keep it under {MAX_TTS_CHARS}")

    payload = {
        "text": text,
        "language_code": language_code,
        "speaker": speaker,
        "model": model,
        "pace": pace,
        "temperature": temperature,
        "speech_sample_rate": 24000,
        "output_audio_codec": "wav",
    }

    async with httpx.AsyncClient(timeout=timeout) as client:
        response = await client.post(
            SARVAM_TTS_URL,
            headers={"api-subscription-key": key, "Content-Type": "application/json"},
            json=payload,
        )

    if response.status_code == 401:
        raise RuntimeError("Sarvam rejected the API key (401)")
    if response.status_code == 429:
        raise RuntimeError("Sarvam rate limit reached (429) — wait a moment and retry")
    if response.status_code >= 400:
        raise RuntimeError(f"Sarvam TTS error {response.status_code}: {response.text[:200]}")

    data = response.json()
    audios = data.get("audios") or []
    if not audios:
        raise RuntimeError("Sarvam TTS returned no audio")

    try:
        audio_bytes = base64.b64decode(audios[0], validate=True)
    except (ValueError, TypeError) as exc:
        raise RuntimeError("Sarvam TTS returned invalid audio") from exc

    return {
        "audio_base64": base64.b64encode(audio_bytes).decode("ascii"),
        "mime_type": "audio/wav",
        "language_code": language_code,
        "speaker": speaker,
        "model": model,
        "request_id": data.get("request_id"),
    }
