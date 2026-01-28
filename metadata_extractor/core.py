from __future__ import annotations
from typing import Dict, Union, Optional
from pathlib import Path

from .sniffing import sniff_type
from .utils import file_info, safe_open
from .extractors.image import ImageExtractor
from .extractors.pdf import PDFExtractor
from .extractors.media import MediaExtractor

ExtractorMap = {
    "image": ImageExtractor(),
    "pdf": PDFExtractor(),
    "media": MediaExtractor(),
}


def extract_metadata(
    source: Union[bytes, str, Path],
    *,
    max_sniff_bytes: int = 4096,
) -> Dict:
    """
    Unified low-latency metadata extraction entrypoint.
    Always returns partial metadata, never raises.
    """
    metadata: Dict = {}

    try:
        with safe_open(source) as fh:
            # Cheap, constant-time info
            metadata.update(file_info(fh))

            # Fast-path type detection
            kind = sniff_type(fh, max_sniff_bytes)
            metadata["detected_type"] = kind

            extractor = ExtractorMap.get(kind)
            if extractor is None:
                metadata["status"] = "unsupported"
                return metadata

            # Delegate to specialized extractor
            try:
                extracted = extractor.extract(fh)
                metadata.update(extracted)
                metadata["status"] = "ok"
            except Exception:
                # Fail closed: return what we have
                metadata["status"] = "partial"

    except Exception:
        # Even opening failed
        metadata["status"] = "error"

    return metadata
