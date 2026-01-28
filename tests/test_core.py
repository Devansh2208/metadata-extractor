import io
from metadata_extractor.core import extract_metadata


def test_unknown_file():
    data = b"hello world"
    meta = extract_metadata(data)
    assert meta["status"] in ("unsupported", "partial")


def test_corrupt_image():
    data = b"\xff\xd8\xff\x00\x00\x00"
    meta = extract_metadata(data)
    assert meta["detected_type"] == "image"
    assert meta["status"] != "error"


def test_large_file():
    data = b"\x00" * (10 * 1024 * 1024)
    meta = extract_metadata(data)
    assert meta["size_bytes"] > 0
