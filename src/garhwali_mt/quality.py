"""Deterministic corpus and inference quality checks."""

from __future__ import annotations

import re

from .normalization import devanagari_fraction

_NUMBER_RE = re.compile(r"[0-9०-९]+(?:[.,][0-9०-९]+)?")


def extract_numbers(text: str) -> list[str]:
    return _NUMBER_RE.findall(text)


def pair_warnings(record: dict) -> list[str]:
    source = record.get("source_text_norm", "")
    target = record.get("target_text_norm", "")
    warnings: list[str] = []

    if not source.strip() or not target.strip():
        warnings.append("empty_text")
        return warnings
    if source == target:
        warnings.append("identical_source_target")
    ratio = len(target) / max(len(source), 1)
    if ratio < 0.35 or ratio > 3.0:
        warnings.append("length_ratio")
    if extract_numbers(source) != extract_numbers(target):
        warnings.append("number_mismatch")
    if record.get("target_lang") in {"gbm", "hi"} and devanagari_fraction(target) < 0.5:
        warnings.append("low_devanagari_fraction")
    if record.get("source_lang") == record.get("target_lang"):
        warnings.append("same_language_direction")
    return warnings


def output_warnings(source: str, prediction: str, target_lang: str) -> list[str]:
    warnings: list[str] = []
    if not prediction.strip():
        warnings.append("empty_output")
    if prediction.strip() == source.strip():
        warnings.append("source_copy")
    if extract_numbers(source) != extract_numbers(prediction):
        warnings.append("numbers_changed")
    if target_lang in {"gbm", "hi"} and devanagari_fraction(prediction) < 0.5:
        warnings.append("unexpected_script")
    warnings.extend(f"grammar:{flag['rule_id']}" for flag in grammar_flags(prediction, target_lang))
    return warnings


# Flag-only checks for Hindi grammar patterns leaking into Garhwali output.
# Sourced from data/garhwali_linguistic_extraction_v1/raw_supplied_sources/grammar_rules.jsonl,
# narrowed to the subset that grammar_rules_expanded_conservative.jsonl's validator_policy
# marks as high-confidence copy signals (e.g. genitive 'का'/'की' are legitimate Garhwali
# forms too, so only 'के' is flagged; 'मत' is allowed in commands, so only 'नहीं' is flagged;
# 'क्या' is shared between the two languages, so it's excluded from the question-word check).
# That extraction is itself marked `needs_native_review`, so these are warnings only --
# nothing here rewrites model output.
#
# Devanagari word character boundary definition:
# Unicode range U+0900-U+0963, U+0966-U+096F, U+0971-U+097F and ASCII \w.
# Excludes Devanagari punctuation (danda । U+0964, double danda ॥ U+0965).
_DEV_CHAR = r"[\u0900-\u0963\u0966-\u096f\u0971-\u097f\w]"
_L = rf"(?<!{_DEV_CHAR})"
_R = rf"(?!{_DEV_CHAR})"


def _word(*alternatives: str) -> re.Pattern:
    return re.compile(_L + "(?:" + "|".join(alternatives) + ")" + _R)


_GRAMMAR_RULES: list[tuple[str, re.Pattern, str, str]] = [
    ("copula_present", _word("है", "हैं", "हूँ", "हो"), "hard",
     "Hindi copula leaked in; Garhwali uses छौं/छै/च/छन depending on person and number."),
    ("copula_past", _word("था", "थी", "थे", "थीं"), "hard",
     "Hindi past copula leaked in; Garhwali uses छौ/छी/छा."),
    ("habitual_aspect", re.compile(rf"(ता|ती|ते)\s+(है|हैं|हूँ|हो){_R}"), "hard",
     "Hindi habitual aspect leaked in; Garhwali uses -दु/-दि/-दा."),
    ("present_progressive", re.compile(rf"{_L}(रहा|रही|रहे)\s+(हूँ|है|हो|हैं){_R}"), "hard",
     "Hindi progressive '-रहा/रही/रहे + है' leaked in; Garhwali uses a -णु/-णि/-णा suffix + copula."),
    ("past_perfective", _word("गया", "गई", "गए"), "hard",
     "Possible Hindi past-tense form; Garhwali often uses a -यो/-ई/-या suffix or ग्यो/गै/ग्या."),
    ("past_perfective_transitive", _word("ने"), "hard",
     "Hindi ergative 'ने' leaked in; Garhwali attaches ergative suffix -न to the subject."),
    ("future_hindi", re.compile(rf"([ऊू][ंँ]?ग[ाी]|[ओो]ग[ेी]|[एे]ग[ाी]|[एे][ंँ]?गे){_R}"), "hard",
     "Hindi future verbal inflection leaked in; Garhwali uses -ल future markers."),
    ("conjunctive_participle", _word("करके"), "soft",
     "Hindi conjunctive 'करके' leaked in; Garhwali uses -इक participle."),
    ("postposition_genitive", _word("के"), "hard",
     "Hindi genitive 'के' leaked in; Garhwali uses कु/की/का depending on gender and number."),
    ("postposition_locative", _word("में"), "hard",
     "Hindi locative 'में' leaked in; Garhwali uses 'मा'."),
    ("postposition_dative", _word("को"), "hard",
     "Hindi dative 'को' leaked in; Garhwali uses तै/तैं."),
    ("comitative_dagad", re.compile(rf"{_L}के\s+साथ{_R}"), "hard",
     "Hindi comitative 'के साथ' leaked in; Garhwali uses दगड़/दगड़ि."),
    ("pronouns_personal", _word("मेरा", "मेरी", "मेरे", "मुझे", "तुम्हारा", "तुम्हारी", "तुम्हारे", "तुम्हें", "उसका", "उसकी", "उसके", "उसे"), "hard",
     "Hindi possessive/dative pronoun leaked in; Garhwali uses म्यार/म्यख/त्यार/तै."),
    ("negation_nahi", _word("नहीं", "नही"), "hard",
     "Hindi negation 'नहीं' leaked in; Garhwali uses pre-verbal or pre-copular 'नि'/'ना'."),
    ("prohibition_mat", _word("मत"), "hard",
     "Hindi prohibitive 'मत' leaked in; Garhwali uses 'जन'/'झनि'/'नि'/'न' before the imperative verb."),
    ("post_copular_negation", re.compile(rf"{_L}(?:च|छ|छन|छै|छौ|छा|छी|छौं)\s+नि{_R}"), "hard",
     "Post-copular negation is ungrammatical in Garhwali; 'नि' must precede the copula (e.g., 'नि च', 'नि छौ', 'नि छन')."),
    ("question_words", _word("कहाँ", "क्यों", "कितना", "कितने", "कैसे"), "hard",
     "Hindi question word leaked in; Garhwali uses कख/किलै/कति."),
]


def grammar_flags(text: str, target_lang: str) -> list[dict]:
    """Flag likely untranslated Hindi grammar patterns in Garhwali output.

    Informational only: never modifies `text`. Only applies to `target_lang == "gbm"`,
    since these forms are expected and correct in Hindi output.
    """
    if target_lang != "gbm" or not text:
        return []
    return [
        {"rule_id": rule_id, "severity": severity, "description": description}
        for rule_id, pattern, severity, description in _GRAMMAR_RULES
        if pattern.search(text)
    ]

