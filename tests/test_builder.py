from pathlib import Path

from minicms.builder import build_site
from minicms.content import ContentItem


def test_build_site_writes_html_files(tmp_path: Path) -> None:
    content_root = tmp_path / "content"
    content_root.mkdir()
    source = content_root / "index.md"
    source.write_text("# Hello world", encoding="utf-8")

    output_root = tmp_path / "public"
    item = ContentItem(source_path=source, relative_path=Path("index.md"))
    build_site(
        {"title": "Test site", "output_dir": str(output_root)},
        [item],
    )

    html_path = output_root / "index.html"
    assert html_path.exists()
    html = html_path.read_text(encoding="utf-8")
    assert "<h1>Hello world</h1>" in html

