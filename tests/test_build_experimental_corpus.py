import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "build_experimental_corpus",
    Path(__file__).resolve().parents[1] / "workflows" / "data_generation" / "build_experimental_corpus.py",
)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
pair_split_group = _mod.pair_split_group
remove_ambiguous_training_rows = _mod.remove_ambiguous_training_rows


HI = "आज बहुत ठंड है।"
GBM = "आज ठंड ज्यादा च।"


def _record(pair_id, source, target, direction="hi-gbm"):
    return {
        "pair_id": pair_id,
        "direction": direction,
        "source_text_norm": source,
        "target_text_norm": target,
    }


def test_both_directions_share_one_split_group():
    """The hi-gbm row and its gbm-hi twin must not be splittable apart."""
    forward = _record("ai-seed-gh-00010-hi-gbm", HI, GBM)
    reverse = _record("ai-seed-gh-00010-gbm-hi", GBM, HI)
    assert pair_split_group(forward) == pair_split_group(reverse)


def test_distinct_pairs_get_distinct_groups():
    other = _record("ai-seed-gh-00011-hi-gbm", "मैं ठीक हूँ।", "मैं ठीक छौं।")
    assert pair_split_group(_record("x", HI, GBM)) != pair_split_group(other)


def test_group_ignores_pair_id_and_is_deterministic():
    """Same texts from a different source collapse into the same group."""
    a = _record("ai-seed-gh-00010-hi-gbm", HI, GBM)
    b = _record("ai-family-gh-99999-hi-gbm", HI, GBM)
    assert pair_split_group(a) == pair_split_group(b) == pair_split_group(a)


def test_ambiguous_rows_drop_identical_source_target():
    kept, counts = remove_ambiguous_training_rows([
        _record("copy-row", "नमस्कार।", "नमस्कार।"),
        _record("good-row", HI, GBM),
    ])

    assert [row["pair_id"] for row in kept] == ["good-row"]
    assert counts["dropped_identical_source_target"] == 1


def test_ambiguous_rows_drop_conflicting_targets_for_same_source():
    kept, counts = remove_ambiguous_training_rows([
        _record("conflict-a", HI, GBM),
        _record("conflict-b", HI, "आज ठंड बहुत छ।"),
        _record("good-row", "मैं ठीक हूँ।", "मैं ठीक छौं।"),
    ])

    assert [row["pair_id"] for row in kept] == ["good-row"]
    assert counts["dropped_conflicting_source_target"] == 2
