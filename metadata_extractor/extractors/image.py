# metadata_extractor/extractors/image.py
from typing import Dict, BinaryIO
from PIL import Image, ExifTags

from .base import BaseExtractor

SAFE_EXIF_TAGS = {
    "Make", "Model", "Orientation", "DateTime",
}


class ImageExtractor(BaseExtractor):
    def extract(self, fh: BinaryIO) -> Dict:
        # Pillow lazily reads headers — no full decode
        fh.seek(0)
        with Image.open(fh) as img:
            meta = {
                "width": img.width,
                "height": img.height,
                "format": img.format,
            }

            exif = {}
            raw = getattr(img, "_getexif", lambda: None)()
            if raw:
                for k, v in raw.items():
                    tag = ExifTags.TAGS.get(k)
                    if tag in SAFE_EXIF_TAGS:
                        exif[tag] = v

            if exif:
                meta["exif"] = exif

            return meta
