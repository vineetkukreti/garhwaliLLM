"""FastAPI translation service."""

from __future__ import annotations

import asyncio
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, model_validator

from garhwali_mt.inference import Translator


class TranslationRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    source_lang: str = Field(pattern="^(gbm|hi|en)$")
    target_lang: str = Field(pattern="^(gbm|hi|en)$")
    dialect: str | None = None
    num_beams: int = Field(default=4, ge=1, le=8)

    @model_validator(mode="after")
    def different_languages(self):
        if self.source_lang == self.target_lang:
            raise ValueError("source_lang and target_lang must differ")
        return self


translator: Translator | None = None
generation_lock = asyncio.Lock()


@asynccontextmanager
async def lifespan(_: FastAPI):
    global translator
    model_path = os.getenv("GARHWALI_MODEL_PATH")
    if model_path:
        translator = await asyncio.to_thread(Translator, model_path)
    yield
    translator = None


app = FastAPI(title="Garhwali Translation API", version="0.1.0", lifespan=lifespan)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/ready")
def ready() -> dict:
    if translator is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    return {"status": "ready", "model": translator.model_path}


@app.post("/v1/translate")
async def translate(request: TranslationRequest) -> dict:
    if translator is None:
        raise HTTPException(status_code=503, detail="Model is not loaded")
    async with generation_lock:
        try:
            return await asyncio.wait_for(
                asyncio.to_thread(
                    translator.translate,
                    request.text,
                    request.source_lang,
                    request.target_lang,
                    num_beams=request.num_beams,
                ),
                timeout=60,
            )
        except asyncio.TimeoutError as exc:
            raise HTTPException(status_code=504, detail="Translation timed out") from exc
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
