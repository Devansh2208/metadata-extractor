# metadata_extractor/extractors/pdf.py
from typing import Dict, BinaryIO
from PyPDF2 import PdfReader

from .base import BaseExtractor


class PDFExtractor(BaseExtractor):
    def extract(self, fh: BinaryIO) -> Dict:
        fh.seek(0)
        reader = PdfReader(fh, strict=False)

        meta = {
            "pages": len(reader.pages),
        }

        info = reader.metadata or {}
        if info:
            meta.update({
                "title": info.get("/Title"),
                "author": info.get("/Author"),
            })

        return meta
