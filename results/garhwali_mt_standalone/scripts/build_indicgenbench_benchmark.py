#!/usr/bin/env python3
"""Build evaluation-only Garhwali/Hindi/English views from IndicGenBench FLORES-IN.

The upstream dataset card explicitly says this benchmark must not be used for
LLM pretraining. Outputs belong only under data/benchmark. Every record carries
the upstream ``canary`` marker in the manifest so downstream consumers can detect
accidental training contamination.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from huggingface_hub import hf_hub_download

from garhwali_mt.io import sha256_file, sha256_text, write_jsonl
from garhwali_mt.normalization import normalize_text

REPO_ID = "google/IndicGenBench_flores_in"
# Only the four files we actually need (not all 118 in the repo).
FILES = {
    "dev": {"gbm": "flores_en_gbm_dev.json", "hi": "flores_en_hi_dev.json"},
    "test": {"gbm": "flores_en_gbm_test.json", "hi": "flores_en_hi_test.json"},
}
EXPECTED_COUNTS = {
    "dev": {"gbm": 997, "hi": 997},
    "test": {"gbm": 1012, "hi": 1012},
}


def base_record(split: str, source: str, target: str, source_lang: str, target_lang: str, index: int) -> dict:
    source_norm = normalize_text(source)
    target_norm = normalize_text(target)
    return {
        "pair_id": f"indicgenbench-{split}-{source_lang}-{target_lang}-{index:05d}",
        "source_text_raw": source,
        "source_text_norm": source_norm,
        "target_text_raw": target,
        "target_text_norm": target_norm,
        "source_lang": source_lang,
        "target_lang": target_lang,
        "source_script": "Deva" if source_lang in {"gbm", "hi"} else "Latn",
        "target_script": "Deva" if target_lang in {"gbm", "hi"} else "Latn",
        "direction": f"{source_lang}-{target_lang}",
        "dialect": "unspecified",
        "region": None,
        "domain": "flores",
        "register": "mixed",
        "source_id": "indicgenbench-flores-in",
        "source_document_id": f"indicgenbench-{split}",
        "source_segment_id": str(index),
        "license_id": "cc-by-sa-4.0-evaluation-only",
        "provenance_type": "human_translation",
        "synthetic_model": None,
        "translator_id": None,
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "adjudicated",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "upstream_reference",
        "pii_status": "none",
        "split_group": f"indicgenbench-{split}-{index:05d}",
        "content_hash": sha256_text(source_norm + "␟" + target_norm),
        "notes": "EVALUATION ONLY. Never use for training.",
    }


def _load_file(repo_id: str, filename: str, revision: str) -> dict:
    path = hf_hub_download(repo_id=repo_id, filename=filename, repo_type="dataset", revision=revision)
    with open(path, "r", encoding="utf-8") as handle:
        payload = json.load(handle)
    if set(payload.keys()) != {"canary", "examples"}:
        raise SystemExit(f"Unexpected top-level keys in {filename}: {sorted(payload.keys())}")
    return payload


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=Path("data/benchmark/indicgenbench"))
    parser.add_argument("--revision", default="main")
    args = parser.parse_args()
    if "benchmark" not in args.output_dir.parts:
        raise SystemExit("Refusing to write IndicGenBench outside a benchmark directory")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest: dict = {
        "dataset": REPO_ID,
        "revision": args.revision,
        "purpose": "evaluation_only",
        "canary": None,
        "files": {},
        "alignment_yield": {},
        "outputs": {},
    }

    canary: str | None = None
    for split, langs in FILES.items():
        payloads: dict[str, dict] = {}
        for lang, filename in langs.items():
            payload = _load_file(REPO_ID, filename, args.revision)
            examples = payload["examples"]
            if len(examples) != EXPECTED_COUNTS[split][lang]:
                raise SystemExit(
                    f"{filename}: expected {EXPECTED_COUNTS[split][lang]} examples, got {len(examples)}"
                )
            file_path = hf_hub_download(
                repo_id=REPO_ID, filename=filename, repo_type="dataset", revision=args.revision
            )
            manifest["files"][filename] = {
                "records": len(examples),
                "sha256": sha256_file(file_path),
            }
            if canary is None:
                canary = payload["canary"]
            elif payload["canary"] != canary:
                raise SystemExit(f"Canary mismatch in {filename}: files must share the same canary marker")
            payloads[lang] = payload

        # Align gbm and hi rows via the normalized English source string.
        en_to: dict[str, dict[str, str]] = {}
        for lang in ("gbm", "hi"):
            for ex in payloads[lang]["examples"]:
                if ex["lang"] != lang or ex["translation_direction"] != "enxx":
                    raise SystemExit(f"Unexpected example shape in {langs[lang]}: {ex!r}")
                en_to.setdefault(normalize_text(ex["source"]), {})[lang] = ex["target"]
                en_to[normalize_text(ex["source"])].setdefault("__en__", ex["source"])

        aligned = [(v["__en__"], v) for v in en_to.values() if {"gbm", "hi"} <= v.keys()]
        expected = EXPECTED_COUNTS[split]["gbm"]
        yield_pct = len(aligned) / expected
        manifest["alignment_yield"][split] = {
            "aligned": len(aligned),
            "expected": expected,
            "yield": yield_pct,
        }
        if len(aligned) != expected:
            raise SystemExit(
                f"{split}: alignment yield dropped to {len(aligned)}/{expected} "
                f"({yield_pct:.4f}) -- upstream layout likely changed; refusing to continue"
            )

        outputs: dict[str, list[dict]] = {"gbm-hi": [], "hi-gbm": [], "gbm-en": [], "en-gbm": []}
        for index, (english, values) in enumerate(sorted(aligned), start=1):
            outputs["gbm-hi"].append(base_record(split, values["gbm"], values["hi"], "gbm", "hi", index))
            outputs["hi-gbm"].append(base_record(split, values["hi"], values["gbm"], "hi", "gbm", index))
            outputs["gbm-en"].append(base_record(split, values["gbm"], english, "gbm", "en", index))
            outputs["en-gbm"].append(base_record(split, english, values["gbm"], "en", "gbm", index))

        for direction, records in outputs.items():
            path = args.output_dir / f"{split}.{direction}.jsonl"
            write_jsonl(path, records)
            manifest["outputs"][path.name] = {"records": len(records), "sha256": sha256_file(path)}

    manifest["canary"] = canary
    (args.output_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8"
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
