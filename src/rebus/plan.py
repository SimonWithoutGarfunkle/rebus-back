from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class TextSegment:
    text: str


@dataclass(frozen=True)
class ImageSegment:
    path: Path
