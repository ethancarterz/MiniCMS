from pathlib import Path

from minicms.content import ContentItem, discover_content


def test_discover_content_picks_up_markdown(tmp_path: Path) -> None:
    content_root = tmp_path / "content"
    content_root.mkdir()
    (content_root / "index.md").write_text("# Home", encoding="utf-8")
    (content_root / "about.markdown").write_text("# About", encoding="utf-8")
    (content_root / "ignore.txt").write_text("not markdown", encoding="utf-8")

    items = discover_content(content_root)
    paths = {item.relative_path.as_posix() for item in items}

    assert paths == {"index.md", "about.markdown"}
    assert all(isinstance(item, ContentItem) for item in items)

