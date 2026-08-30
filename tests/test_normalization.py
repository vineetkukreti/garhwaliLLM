import pytest

from garhwali_mt.normalization import (
    devanagari_fraction,
    nllb_lang_code,
    normalize_text,
    task_prefix,
)


def test_normalization_is_idempotent():
    text = "  नमस्ते\tदुनिया…  \r\n"
    once = normalize_text(text)
    assert normalize_text(once) == once
    assert once == "नमस्ते दुनिया..."


def test_preserves_retroflex_lateral():
    assert "ळ" in normalize_text("गढ़वळि")


def test_devanagari_fraction():
    assert devanagari_fraction("नमस्ते") == 1.0
    assert devanagari_fraction("hello") == 0.0


def test_prefix():
    assert task_prefix("gbm", "hi") == "translate Garhwali to Hindi: "


def test_nllb_lang_code_hindi_proxy():
    # Garhwali has no NLLB code; hin_Deva is the documented proxy for gbm.
    assert nllb_lang_code("gbm") == "hin_Deva"
    assert nllb_lang_code("hi") == "hin_Deva"
    assert nllb_lang_code("en") == "eng_Latn"


def test_nllb_lang_code_rejects_unknown():
    with pytest.raises(ValueError):
        nllb_lang_code("fr")

