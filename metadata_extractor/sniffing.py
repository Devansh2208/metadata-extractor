# metadata_extractor/sniffing.py
from typing import BinaryIO

# Minimal magic numbers for ultra-fast detection
MAGIC = {
    b"\xff\xd8\xff": "image",      # JPEG
    b"\x89PNG": "image",           # PNG
    b"RIFF": "image",              # WEBP (RIFF....WEBP)
    b"%PDF": "pdf",
    b"ID3": "media",               # MP3
    b"\x00\x00\x00": "media",      # MP4 / MKV (ftyp later)
    b"fLaC": "media",
}


def sniff_type(fh: BinaryIO, max_bytes: int) -> str:
    """
    O(1) detection based on magic numbers.
    """
    pos = fh.tell()
    head = fh.read(max_bytes)
    fh.seek(pos)

    for sig, kind in MAGIC.items():
        if head.startswith(sig):
            return kind

    return "unknown"
