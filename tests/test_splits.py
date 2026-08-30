from garhwali_mt.normalization import task_prefix


def test_supported_directions():
    assert task_prefix("hi", "gbm").startswith("translate Hindi")
    assert task_prefix("gbm", "en").endswith("English: ")

