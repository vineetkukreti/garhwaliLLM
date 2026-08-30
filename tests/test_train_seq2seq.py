import importlib.util
import sys
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "train_seq2seq", Path(__file__).resolve().parent.parent / "scripts" / "train_seq2seq.py"
)
train_seq2seq = importlib.util.module_from_spec(_SPEC)
sys.modules.setdefault("train_seq2seq", train_seq2seq)
_SPEC.loader.exec_module(train_seq2seq)

select_frozen = train_seq2seq.select_frozen


def test_select_frozen_matches_substrings():
    names = [
        "model.shared.weight",
        "model.encoder.embed_tokens.weight",
        "model.encoder.layers.0.self_attn.q_proj.weight",
        "lm_head.weight",
    ]
    frozen = select_frozen(names, ["shared", "embed_tokens", "lm_head"])
    assert frozen == {
        "model.shared.weight",
        "model.encoder.embed_tokens.weight",
        "lm_head.weight",
    }


def test_select_frozen_empty_patterns_freezes_nothing():
    assert select_frozen(["a.weight", "b.weight"], None) == set()
    assert select_frozen(["a.weight"], []) == set()
