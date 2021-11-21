import argparse
from pathlib import Path

from . import build_site, discover_content, load_site_config


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a tiny static site with MiniCMS.")
    parser.add_argument(
        "-c",
        "--config",
        default="site.json",
        help="Path to the site configuration file (default: site.json).",
    )
    args = parser.parse_args(argv)

    config_path = Path(args.config)
    if not config_path.exists():
        raise SystemExit(f"Config file not found: {config_path}")

    config = load_site_config(config_path)
    content_dir = config.get("content_dir")
    if not content_dir:
        raise SystemExit("content_dir must be set in the config file")

    items = discover_content(content_dir)
    build_site(config, items)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
