import json
from metadata_extractor.core import extract_metadata

with open("tests/fixtures/sample.jpg", "rb") as f:
    meta = extract_metadata(f.read())

print(json.dumps(meta, indent=2))
