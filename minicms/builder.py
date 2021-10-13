from pathlib import Path
from typing import Dict, Iterable

from .content import ContentItem


def build_site(
    site_config: Dict[str, object],
    items: Iterable[ContentItem],
) -> None:
    """
    Placeholder implementation that simply mirrors the content tree for now.

    Later this will:
    - parse markdown
    - wrap it in a very small HTML template
    - write files into the configured output directory
    """
    output_dir = Path(str(site_config["output_dir"]))
    output_dir.mkdir(parents=True, exist_ok=True)

    for item in items:
        target = output_dir / item.relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        # For now just copy the raw text straight through.
        target.write_text(item.source_path.read_text(encoding="utf-8"), encoding="utf-8")

