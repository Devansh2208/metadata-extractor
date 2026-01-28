
from metadata_extractor.core import extract_metadata


def test_latency(benchmark):
    data = b"\xff\xd8\xff" + b"\x00" * 1024  # fake jpeg header
    benchmark(lambda: extract_metadata(data))
