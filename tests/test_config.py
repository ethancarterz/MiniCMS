from pathlib import Path

from minicms.config import load_site_config


def test_load_site_config_roundtrip(tmp_path: Path) -> None:
    config_path = tmp_path / "site.json"
    config_path.write_text(
        '{"title": "Test", "content_dir": "content", "output_dir": "public"}',
        encoding="utf-8",
    )

    cfg = load_site_config(config_path)
    assert cfg["title"] == "Test"
    assert cfg["content_dir"] == "content"
    assert cfg["output_dir"] == "public"

