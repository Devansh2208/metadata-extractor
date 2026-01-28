from metadata_extractor.core import extract_metadata

def test_valid_jpeg():
    with open("tests/fixtures/sample.jpg", "rb") as f:
        meta = extract_metadata(f.read())

    assert meta["status"] == "ok"
    assert meta["detected_type"] == "image"
    assert meta["width"] > 0
    assert meta["height"] > 0
