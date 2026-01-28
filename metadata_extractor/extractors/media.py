# metadata_extractor/extractors/media.py
from typing import Dict, BinaryIO
from mutagen import File as MutagenFile

from .base import BaseExtractor


class MediaExtractor(BaseExtractor):
    def extract(self, fh: BinaryIO) -> Dict:
        fh.seek(0)
        media = MutagenFile(fh, easy=True)
        if not media or not media.info:
            return {}

        info = media.info
        meta = {}

        for attr in ("length", "bitrate", "codec"):
            val = getattr(info, attr, None)
            if val:
                meta[attr] = val

        return meta
