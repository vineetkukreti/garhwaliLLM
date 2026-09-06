"""Pydantic schemas for the Garhwali MT REST API."""

from __future__ import annotations

from pydantic import BaseModel, Field, model_validator


class TranslationRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000, description="Source text to translate")
    source_lang: str = Field(pattern="^(gbm|hi|en)$", description="ISO language code: gbm, hi, or en")
    target_lang: str = Field(pattern="^(gbm|hi|en)$", description="Target ISO language code")
    dialect: str | None = Field(default=None, description="Optional dialect variant (e.g., srinagariya)")
    num_beams: int = Field(default=4, ge=1, le=8, description="Beam search width (1 for greedy, 4 standard)")

    @model_validator(mode="after")
    def different_languages(self):
        if self.source_lang == self.target_lang:
            raise ValueError("source_lang and target_lang must differ")
        return self


class TTSRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2500, description="Text to synthesize to speech")
    language: str = Field(pattern="^(gbm|hi)$", description="Language code (gbm or hi)")
    speaker: str = Field(default="shubh", max_length=40, description="Sarvam bulbul:v3 voice identifier")


class FeedbackRequest(BaseModel):
    """User-submitted correction for a translation."""

    source_text: str = Field(min_length=1, max_length=4000)
    source_lang: str = Field(pattern="^(gbm|hi|en)$")
    target_lang: str = Field(pattern="^(gbm|hi|en)$")
    model_translation: str = Field(min_length=1, max_length=4000)
    corrected_translation: str = Field(min_length=1, max_length=4000)
    note: str | None = Field(default=None, max_length=2000)

    @model_validator(mode="after")
    def different_languages(self):
        if self.source_lang == self.target_lang:
            raise ValueError("source_lang and target_lang must differ")
        return self
