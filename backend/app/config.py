"""Unified Backend Configuration for Garhwali MT Platform."""

from __future__ import annotations
import os
from pathlib import Path
from pydantic import BaseModel

PROJECT_ROOT = Path(__file__).resolve().parents[2]

try:
    from dotenv import load_dotenv
    load_dotenv(PROJECT_ROOT / ".env")
except ImportError:
    pass

class Settings(BaseModel):
    app_name: str = "Garhwali MT Unified Backend API"
    version: str = "1.0.0"
    environment: str = os.getenv("ENV", "development")
    
    # Model Configuration
    model_path: str = os.getenv("GARHWALI_MODEL_PATH", str(PROJECT_ROOT / "artifacts" / "outputs" / "mt5-small-v4-production" / "best"))
    device: str = os.getenv("DEVICE", "auto")
    default_num_beams: int = int(os.getenv("DEFAULT_NUM_BEAMS", "4"))
    
    # Sarvam AI Speech API
    sarvam_api_key: str = os.getenv("SARVAM_API_KEY", "")
    sarvam_stt_url: str = os.getenv("SARVAM_STT_URL", "https://api.sarvam.ai/speech-to-text")
    sarvam_tts_url: str = os.getenv("SARVAM_TTS_URL", "https://api.sarvam.ai/text-to-speech")
    
    # Database / Persistence
    mongo_uri: str = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    mongo_db_name: str = os.getenv("MONGO_DATABASE", "garhwali_mt_platform")
    annotations_file: Path = PROJECT_ROOT / "data" / "staging" / "annotations.jsonl"
    
    # CORS
    allowed_origins: list[str] = ["*"]

settings = Settings()
