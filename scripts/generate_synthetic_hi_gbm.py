#!/usr/bin/env python3
"""Generate draft Hindi->Garhwali candidate pairs with GARHWALI_SONG_API.

The output is intentionally written to staging and marked as synthetic draft
data. A native speaker must review and promote records before they can be used
as gold training data.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from garhwali_mt.io import read_jsonl, sha256_text, write_jsonl
from garhwali_mt.normalization import normalize_text
from garhwali_mt.quality import pair_warnings

DEFAULT_SEED_POOL = Path("data/staging/seed_pool.jsonl")
DEFAULT_OUTPUT = Path("data/staging/synthetic_hi_gbm.jsonl")


def load_dotenv(path: Path = Path(".env")) -> None:
    """Load simple KEY=VALUE lines without overriding the process environment."""

    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def compact_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def build_prompt(hindi_text: str, domain: str | None) -> str:
    domain_note = f"\nDomain: {domain}" if domain else ""
    return (
        "Translate the Hindi sentence into natural Garhwali written in Devanagari.\n"
        "Return only the Garhwali translation, with no explanation, labels, markdown, "
        "or alternate versions.\n"
        "Avoid copying Hindi word order when a natural Garhwali construction exists."
        f"{domain_note}\n"
        f"Hindi: {hindi_text}\n"
        "Garhwali:"
    )


def parse_translation(payload: Any) -> str:
    """Accept common custom, OpenAI-like, and Gemini-like response shapes."""

    if isinstance(payload, str):
        return payload.strip()
    if not isinstance(payload, dict):
        return ""

    for key in ("garhwali", "translation", "translated_text", "target_text", "output", "text"):
        value = payload.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()

    choices = payload.get("choices")
    if isinstance(choices, list) and choices:
        choice = choices[0]
        if isinstance(choice, dict):
            message = choice.get("message")
            if isinstance(message, dict) and isinstance(message.get("content"), str):
                return message["content"].strip()
            if isinstance(choice.get("text"), str):
                return choice["text"].strip()

    candidates = payload.get("candidates")
    if isinstance(candidates, list) and candidates:
        candidate = candidates[0]
        if isinstance(candidate, dict):
            content = candidate.get("content")
            if isinstance(content, dict):
                parts = content.get("parts")
                if isinstance(parts, list):
                    texts = [part.get("text", "") for part in parts if isinstance(part, dict)]
                    return "\n".join(text for text in texts if text).strip()

    return ""


def clean_translation(text: str) -> str:
    text = normalize_text(text)
    text = re.sub(r"^(Garhwali|गढ़वाली|Translation|अनुवाद)\s*[:：-]\s*", "", text, flags=re.I)
    return normalize_text(text)


def call_song_api(api_value: str, prompt: str, source_text: str, timeout: int) -> str:
    """Call either a URL-valued custom API or an OpenAI-compatible endpoint.

    If GARHWALI_SONG_API starts with http(s), it is treated as the full endpoint.
    Otherwise it is treated as a bearer API key. GARHWALI_SONG_API_URL may
    provide the endpoint; without it, the OpenAI-compatible chat endpoint is
    used.
    """

    key_mode = not api_value.startswith(("http://", "https://"))
    api_url = api_value if not key_mode else os.getenv(
        "GARHWALI_SONG_API_URL", "https://api.openai.com/v1/chat/completions"
    )
    if key_mode and api_url.rstrip("/").endswith("/chat/completions"):
        body = {
            "model": os.getenv("GARHWALI_SONG_MODEL", "gpt-4o-mini"),
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are a Hindi to Garhwali translation assistant. "
                        "Return only natural Garhwali in Devanagari."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.2,
        }
    elif key_mode and api_url.rstrip("/").endswith("/responses"):
        body = {
            "model": os.getenv("GARHWALI_SONG_MODEL", "gpt-4o-mini"),
            "input": prompt,
            "temperature": 0.2,
        }
    else:
        body = {
            "source_lang": "hi",
            "target_lang": "gbm",
            "text": source_text,
            "prompt": prompt,
            "temperature": 0.2,
        }
    headers = {"Content-Type": "application/json"}
    if key_mode:
        headers["Authorization"] = f"Bearer {api_value}"

    request = urllib.request.Request(
        api_url,
        data=compact_json(body).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"API returned HTTP {exc.code}: {detail}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"API request failed: {exc.reason}") from exc

    try:
        parsed = json.loads(raw)
    except json.JSONDecodeError:
        parsed = raw
    translation = clean_translation(parse_translation(parsed))
    if not translation:
        raise RuntimeError(f"API response did not contain a translation: {raw[:500]}")
    return translation
def dry_run_translation(source_text: str) -> str:
    return f"[ड्राफ्ट गर्‍हवाली अनुवाद] {source_text}"


def make_record(seed: dict, target_text: str, model_name: str) -> dict:
    source_text = seed["text_hi"]
    source_norm = normalize_text(source_text)
    target_norm = normalize_text(target_text)
    record = {
        "pair_id": f"synthetic-hi-gbm-{seed['seed_id']}",
        "source_text_raw": source_text,
        "source_text_norm": source_norm,
        "target_text_raw": target_text,
        "target_text_norm": target_norm,
        "source_lang": "hi",
        "target_lang": "gbm",
        "source_script": "Deva",
        "target_script": "Deva",
        "direction": "hi-gbm",
        "dialect": None,
        "region": None,
        "domain": seed.get("domain"),
        "register": "mixed",
        "source_id": "garhwali_song_api_synthetic",
        "source_document_id": "seed_pool",
        "source_segment_id": seed["seed_id"],
        "license_id": "synthetic-review-required",
        "provenance_type": "unknown",
        "synthetic_model": model_name,
        "translator_id": "GARHWALI_SONG_API",
        "reviewer_id": None,
        "adjudicator_id": None,
        "quality_status": "candidate",
        "adequacy": None,
        "fluency": None,
        "orthography_status": "review_required",
        "pii_status": "review_required",
        "split_group": f"synthetic-{seed['seed_id']}",
        "content_hash": sha256_text(source_norm + "\u241f" + target_norm),
        "notes": None,
    }
    notes = {
        "synthetic_draft": True,
        "review_required": True,
        "do_not_train_until_human_corrected": True,
        "pair_warnings": pair_warnings(record),
    }
    record["notes"] = compact_json(notes)
    return record


def load_seeds(path: Path, limit: int | None) -> list[dict]:
    seeds = []
    for row in read_jsonl(path):
        if row.get("seed_id") and row.get("text_hi"):
            seeds.append(row)
        if limit is not None and len(seeds) >= limit:
            break
    return seeds


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=DEFAULT_SEED_POOL)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--sleep", type=float, default=0.2, help="Delay between API calls.")
    parser.add_argument("--dry-run", action="store_true", help="Generate placeholder records locally.")
    parser.add_argument("--model-name", default="GARHWALI_SONG_API")
    args = parser.parse_args()

    load_dotenv()
    api_value = os.getenv("GARHWALI_SONG_API", "").strip()
    if not args.dry_run and not api_value:
        print("GARHWALI_SONG_API is not set in the environment or .env", file=sys.stderr)
        return 2

    records = []
    for index, seed in enumerate(load_seeds(args.input, args.limit), start=1):
        prompt = build_prompt(seed["text_hi"], seed.get("domain"))
        if args.dry_run:
            target = dry_run_translation(seed["text_hi"])
        else:
            target = call_song_api(api_value, prompt, seed["text_hi"], args.timeout)
            time.sleep(args.sleep)
        records.append(make_record(seed, target, args.model_name))
        print(f"{index}: {seed['seed_id']} -> {target}")

    write_jsonl(args.output, records)
    print(f"Wrote {len(records)} synthetic candidate records to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
