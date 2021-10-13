from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List


MARKDOWN_EXTENSIONS = {".md", ".markdown"}


@dataclass
class ContentItem:
    source_path: Path
    relative_path: Path


def discover_content(root: str | Path) -> List[ContentItem]:
    """
    Walk a directory tree and collect markdown files.
    """
    root_path = Path(root)
    items: List[ContentItem] = []

    for path in sorted(_iter_markdown_files(root_path)):
        relative = path.relative_to(root_path)
        items.append(ContentItem(source_path=path, relative_path=relative))

    return items


def _iter_markdown_files(root: Path) -> Iterable[Path]:
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() in MARKDOWN_EXTENSIONS:
            yield path

