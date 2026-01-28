import hashlib
from pathlib import Path
from typing import BinaryIO, Union
from contextlib import contextmanager
import io
import os
@contextmanager
def safe_open(source: Union[bytes, str, Path]) -> BinaryIO:
    if isinstance(source, bytes):
        yield io.BytesIO(source)
    else:
        with open(source, "rb") as f:
            yield f
def file_info(fh: BinaryIO) -> dict:
    # Size
    try:
        size = os.fstat(fh.fileno()).st_size
    except Exception:
        fh.seek(0, 2)
        size = fh.tell()
        fh.seek(0)

    # Streaming checksum (first 1MB only)
    h = hashlib.sha256()
    fh.seek(0)
    h.update(fh.read(1024 * 1024))
    fh.seek(0)

    return {
        "size_bytes": size,
        "sha256_prefix": h.hexdigest(),
    }
