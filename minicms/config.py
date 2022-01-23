import json
from pathlib import Path
from typing import Any, Dict


def load_site_config(path: str | Path) -> Dict[str, Any]:
    """
    Load a simple JSON configuration file.

    The configuration schema is intentionally tiny for now:

    - `title`: site title
    - `content_dir`: where markdown files live
    - `output_dir`: where rendered files will be written
    - `base_url`: optional base URL used when generating links
    """
    config_path = Path(path)
    raw = config_path.read_text(encoding="utf-8")
    data = json.loads(raw)

    # A very small bit of validation for now; this will likely grow.
    required = ["title", "content_dir", "output_dir"]
    missing = [key for key in required if key not in data]
    if missing:
        missing_str = ", ".join(missing)
        raise ValueError(f"Missing required config keys: {missing_str}")

    # Normalise a couple of common path-like values to strings so that
    # callers can freely pass them into `Path` later on.
    for key in ("content_dir", "output_dir"):
        if key in data:
            data[key] = str(data[key])

    return data
