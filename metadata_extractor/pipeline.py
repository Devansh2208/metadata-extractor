from typing import Union
from pathlib import Path

from metadata_extractor.core import extract_metadata
from metadata_extractor.flags import generate_flags


def process_file(
    source: Union[bytes, str, Path],
) -> dict:
    """
    Main processing flow:
    1. Extract raw metadata
    2. Generate tampering/anomaly flags
    3. Return combined output
    """

    metadata = extract_metadata(source)
    flags = generate_flags(metadata)

    return {
        "metadata": metadata,
        "flags": flags,
    }
