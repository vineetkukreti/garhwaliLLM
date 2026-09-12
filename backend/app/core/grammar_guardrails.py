"""Rule-based Hindi leakage detection and linguistic guardrails."""

from __future__ import annotations
import re
from typing import NamedTuple
from ..models.schemas import GrammarFlag

class RuleSpec(NamedTuple):
    id: str
    title: str
    severity: str
    regex: str
    explanation: str

GRAMMAR_RULES: list[RuleSpec] = [
    RuleSpec(
        id="copula_present_leakage",
        title="Present Copula Leakage",
        severity="hard",
        regex=r"(?<![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])(है|हैं|हूँ|हो)(?![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])",
        explanation="Hindi present copula (है/हूँ/हो/हैं) leaked. Standard Garhwali uses छौं (1sg), छै (2sg), च/छ (3sg), छन (3pl)."
    ),
    RuleSpec(
        id="copula_past_leakage",
        title="Past Copula Leakage",
        severity="hard",
        regex=r"(?<![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])(था|थी|थे|थीं)(?![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])",
        explanation="Hindi past copula (था/थी/थे) leaked. Garhwali uses छौ (masc.sg), छी (fem.sg), छा (pl)."
    ),
    RuleSpec(
        id="progressive_aspect_leakage",
        title="Progressive Aspect Leakage",
        severity="hard",
        regex=r"(?<![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])(रहा|रही|रहे)\s+(हूँ|है|हो|हैं|था|थी|थे)(?![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])",
        explanation="Hindi progressive auxiliary (रहा है) leaked. Garhwali requires -णु (masc), -णि (fem), -णा (pl) + copula."
    ),
    RuleSpec(
        id="habitual_aspect_leakage",
        title="Habitual Aspect Leakage",
        severity="hard",
        regex=r"(ता|ती|ते)\s+(है|हैं|हूँ|हो)(?![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])",
        explanation="Hindi habitual form (-ता है) leaked. Garhwali uses -दु/-दि/-दा + copula."
    ),
    RuleSpec(
        id="locative_postposition_leakage",
        title="Locative Postposition Leakage",
        severity="hard",
        regex=r"(?<![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])में(?![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])",
        explanation="Hindi locative 'में' leaked. Garhwali strictly uses 'मा'."
    ),
    RuleSpec(
        id="comitative_postposition_leakage",
        title="Comitative Postposition Leakage",
        severity="hard",
        regex=r"(?<![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])के\s+साथ(?![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])",
        explanation="Hindi 'के साथ' leaked. Garhwali uses 'दगड़'."
    ),
    RuleSpec(
        id="dative_postposition_leakage",
        title="Dative Marker Leakage",
        severity="hard",
        regex=r"(?<![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])को(?![\u0900-\u0963\u0966-\u096f\u0971-\u097f\w])",
        explanation="Hindi 'को' leaked. Garhwali uses 'तैं' / 'तै'."
    )
]

def check_grammar_leakage(text: str) -> list[GrammarFlag]:
    """Inspect output string for rule violations."""
    flags: list[GrammarFlag] = []
    for rule in GRAMMAR_RULES:
        try:
            m = re.search(rule.regex, text)
            if m:
                flags.append(
                    GrammarFlag(
                        id=rule.id,
                        title=rule.title,
                        description=rule.explanation,
                        severity=rule.severity, # type: ignore
                        matched_text=m.group(0)
                    )
                )
        except Exception:
            continue
    return flags
