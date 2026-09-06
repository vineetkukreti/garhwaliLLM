from __future__ import annotations

import importlib.util
from pathlib import Path


_ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "import_garhwali_hindi_docx_glossary",
    _ROOT / "workflows" / "extraction" / "import_garhwali_hindi_docx_glossary.py",
)
importer = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(importer)


def test_devanagari_pair_filter():
    assert importer.is_devanagari_pair("मवासी", "परिवार")
    assert not importer.is_devanagari_pair("Kutriyan", "kapdo ki jalni ki Gandh")


def test_make_record_marks_docx_glossary_candidate():
    record = importer.make_record("मवासी", "परिवार", 1, "sample.docx")

    assert record["direction"] == "gbm-hi"
    assert record["source_lang"] == "gbm"
    assert record["target_lang"] == "hi"
    assert record["domain"] == "lexicon"
    assert record["quality_status"] == "candidate"
    assert record["source_id"] == "garhwali-hindi-docx-glossary-412073652"
    assert "not_sentence_parallel" in record["notes"]
