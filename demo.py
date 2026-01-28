import json
from metadata_extractor.core import extract_metadata
from metadata_extractor.pipeline import process_file

with open("tests/fixtures/sample.jpg", "rb") as f:
    meta = extract_metadata(f.read())

print(json.dumps(meta, indent=2))
with open("tests/fixtures/sample.jpg", "rb") as f:
    result = process_file(f.read())

print(json.dumps(result, indent=2))
