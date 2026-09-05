"""Conservative Unicode normalization for Garhwali/Hindi translation data."""

from __future__ import annotations

import re
import unicodedata

_SPACE_RE = re.compile(r"[ \t\f\v]+")
_MULTI_NEWLINE_RE = re.compile(r"\n{3,}")
_ZERO_WIDTH = {"\u200b", "\u200c", "\u200d", "\ufeff"}
_PUNCT_MAP = str.maketrans(
    {
        "“": '"',
        "”": '"',
        "‘": "'",
        "’": "'",
        "…": "...",
    }
)


def normalize_text(text: str, *, remove_zero_width: bool = False) -> str:
    """Normalize without erasing Garhwali orthographic distinctions.

    The raw field must always be retained separately. NFC is intentional; NFKC
    is avoided because compatibility normalization can merge distinctions.
    """

    if not isinstance(text, str):
        raise TypeError("text must be a string")

    value = text.replace("\r\n", "\n").replace("\r", "\n")
    value = unicodedata.normalize("NFC", value).translate(_PUNCT_MAP)
    if remove_zero_width:
        value = "".join(ch for ch in value if ch not in _ZERO_WIDTH)
    value = "\n".join(_SPACE_RE.sub(" ", line).strip() for line in value.split("\n"))
    value = _MULTI_NEWLINE_RE.sub("\n\n", value)
    return value.strip()


def devanagari_fraction(text: str) -> float:
    """Return fraction of alphabetic characters that are Devanagari."""

    letters = [ch for ch in text if ch.isalpha()]
    if not letters:
        return 0.0
    devanagari = sum("\u0900" <= ch <= "\u097f" for ch in letters)
    return devanagari / len(letters)


# NLLB-200 has no Garhwali code; Hindi (hin_Deva) is used as the closest proxy.
# This mirrors NLLB_LANG_CODES in scripts/evaluate_model.py and is a documented
# limitation: for gbm the request degenerates to a Hindi approximation.
NLLB_LANG_CODES = {"gbm": "hin_Deva", "hi": "hin_Deva", "en": "eng_Latn"}


def nllb_lang_code(lang: str) -> str:
    """Return the NLLB-200 FLORES language code for a corpus language code.

    Garhwali (``gbm``) has no NLLB code and is mapped to the Hindi proxy
    ``hin_Deva`` by repo convention. Raises ``ValueError`` for unknown codes.
    """

    try:
        return NLLB_LANG_CODES[lang]
    except KeyError as exc:
        raise ValueError(f"Unsupported language code: {exc.args[0]}") from exc


def task_prefix(source_lang: str, target_lang: str) -> str:
    names = {"gbm": "Garhwali", "hi": "Hindi", "en": "English"}
    try:
        return f"translate {names[source_lang]} to {names[target_lang]}: "
    except KeyError as exc:
        raise ValueError(f"Unsupported language code: {exc.args[0]}") from exc

