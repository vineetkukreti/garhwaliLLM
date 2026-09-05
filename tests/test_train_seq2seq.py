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


class _FakeTokenizer:
    """Minimal stand-in: a 100-token vocab whose pad id is 0."""

    pad_token_id = 0

    def __len__(self) -> int:
        return 100


def test_decodable_replaces_minus_100_padding():
    # -100 is what Trainer pads labels and gathered generations with.
    out = train_seq2seq.decodable([[5, 7, -100, -100]], _FakeTokenizer())
    assert out.tolist() == [[5, 7, 0, 0]]


def test_decodable_replaces_out_of_vocab_ids():
    out = train_seq2seq.decodable([[5, 100, 12345, -3]], _FakeTokenizer())
    assert out.tolist() == [[5, 0, 0, 0]]


def test_decodable_leaves_valid_ids_untouched():
    rows = [[1, 2, 3], [97, 98, 99]]
    assert train_seq2seq.decodable(rows, _FakeTokenizer()).tolist() == rows


def test_v2_config_defaults_to_full_training():
    cfg = train_seq2seq.load_config(
        Path(__file__).resolve().parent.parent / "configs" / "mt5_v2_defensible.yaml"
    )
    assert cfg["max_train_samples"] is None
    assert cfg["max_eval_samples"] is None
    assert cfg["num_train_epochs"] >= 8
    assert cfg["output_dir"].endswith("mt5-small-v2-defensible")
