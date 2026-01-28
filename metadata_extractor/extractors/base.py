# metadata_extractor/extractors/base.py
from typing import Dict, BinaryIO

class BaseExtractor:
    def extract(self, fh: BinaryIO) -> Dict:
        raise NotImplementedError
