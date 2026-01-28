
from metadata_extractor.core import extract_metadata

def test_valid_pdf():
    with open("tests/fixtures/sample.pdf", "rb") as f:
        meta = extract_metadata(f.read())

    assert meta["detected_type"] == "pdf"
    assert meta["pages"] > 0
