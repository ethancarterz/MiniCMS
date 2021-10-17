from pathlib import Path
from typing import Dict, Iterable

from .content import ContentItem


def build_site(
    site_config: Dict[str, object],
    items: Iterable[ContentItem],
) -> None:
    """Build a tiny static site from a list of content items."""
    output_dir = Path(str(site_config["output_dir"]))
    output_dir.mkdir(parents=True, exist_ok=True)

    for item in items:
        target = output_dir / item.relative_path
        target.parent.mkdir(parents=True, exist_ok=True)
        html = _render_markdown_file(item.source_path, site_config)
        target = target.with_suffix(".html")
        target.write_text(html, encoding="utf-8")


def _render_markdown_file(path: Path, site_config: Dict[str, object]) -> str:
    raw = path.read_text(encoding="utf-8")
    body = _very_small_markdown_to_html(raw)
    title = site_config.get("title", "MiniCMS")
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>{title}</title>
  </head>
  <body>
  {body}
  </body>
</html>
"""


def _very_small_markdown_to_html(text: str) -> str:
    """Extremely small markdown renderer for headings and paragraphs.

    The goal is not to be complete, only to keep the demo self‑contained.
    """
    lines = text.splitlines()
    html_lines: list[str] = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("# "):
            html_lines.append(f"<h1>{stripped[2:].strip()}</h1>")
        elif stripped.startswith("## "):
            html_lines.append(f"<h2>{stripped[3:].strip()}</h2>")
        else:
            html_lines.append(f"<p>{stripped}</p>")
    return "\n  ".join(html_lines)

