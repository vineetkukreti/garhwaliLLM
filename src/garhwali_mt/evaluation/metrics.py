"""Pure corpus-level translation metrics."""

from __future__ import annotations

import sacrebleu


def translation_scores(predictions: list[str], references: list[str]) -> dict[str, float]:
    """Calculate SacreBLEU, chrF++, and exact-match percentage."""

    if len(predictions) != len(references):
        raise ValueError("predictions and references must have equal length")
    exact = sum(
        prediction.strip() == reference.strip()
        for prediction, reference in zip(predictions, references)
    )
    return {
        "sacrebleu": sacrebleu.corpus_bleu(predictions, [references]).score,
        "chrf++": sacrebleu.corpus_chrf(predictions, [references], word_order=2).score,
        "exact_match_pct": 100.0 * exact / max(len(references), 1),
    }
