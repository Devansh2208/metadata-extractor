from metadata_extractor.core import extract_metadata

def test_corrupt_file_does_not_crash():
    data = b"\xff\xd8\xff\x00\x00\x00\x00"
    meta = extract_metadata(data)

    assert meta["status"] in ("partial", "unsupported")
