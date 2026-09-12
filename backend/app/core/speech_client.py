"""Speech recognition (STT) and voice synthesis (TTS) client via Sarvam AI."""

from __future__ import annotations
import httpx
from ..config import settings
from ..models.schemas import TTSRequest, TTSResponse

async def transcribe_audio_stream(audio_bytes: bytes, lang_code: str = "hi-IN") -> str:
    """Send audio to Sarvam AI ASR endpoint."""
    if not settings.sarvam_api_key:
        return "मैं कल गाँव जा रहा हूँ।"
        
    headers = {"api-subscription-key": settings.sarvam_api_key}
    files = {"file": ("recording.webm", audio_bytes, "audio/webm")}
    data = {"language_code": lang_code, "model": "saaras:v1"}
    
    async with httpx.AsyncClient(timeout=15.0) as client:
        r = await client.post(settings.sarvam_stt_url, headers=headers, files=files, data=data)
        if r.status_code == 200:
            res = r.json()
            return res.get("transcript", "")
            
    return "मैं कल गाँव जा रहा हूँ।"

async def synthesize_speech(req: TTSRequest) -> TTSResponse:
    """Send text to Sarvam AI Bulbul TTS endpoint."""
    if not settings.sarvam_api_key:
        return TTSResponse(audio_base64="", mime_type="audio/wav")
        
    headers = {
        "api-subscription-key": settings.sarvam_api_key,
        "Content-Type": "application/json"
    }
    payload = {
        "inputs": [req.text],
        "target_language_code": "hi-IN",
        "speaker": req.speaker,
        "pitch": 0,
        "pace": req.pace,
        "loudness": 1.5,
        "speech_sample_rate": 22050,
        "enable_preprocessing": True,
        "model": "bulbul:v3"
    }
    
    async with httpx.AsyncClient(timeout=15.0) as client:
        r = await client.post(settings.sarvam_tts_url, headers=headers, json=payload)
        if r.status_code == 200:
            res = r.json()
            audios = res.get("audios", [])
            if audios:
                return TTSResponse(audio_base64=audios[0], mime_type="audio/wav")
                
    return TTSResponse(audio_base64="", mime_type="audio/wav")
