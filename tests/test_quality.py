from garhwali_mt.quality import extract_numbers, output_warnings, pair_warnings


def test_number_extraction():
    assert extract_numbers("मूल्य 25.5 और १०") == ["25.5", "१०"]


def test_output_number_warning():
    warnings = output_warnings("मूल्य 25", "मूल्य 26", "hi")
    assert "numbers_changed" in warnings


def test_identical_pair_warning():
    record = {
        "source_text_norm": "एक वाक्य",
        "target_text_norm": "एक वाक्य",
        "source_lang": "gbm",
        "target_lang": "hi",
    }
    assert "identical_source_target" in pair_warnings(record)

