"""
MiniCMS core package.

The main goal is to expose a very small surface:

- `load_site_config(path)` to read configuration
- `discover_content(root)` to walk the content tree
- `build_site(site)` to render HTML files
"""

__all__ = [
    "load_site_config",
    "discover_content",
    "build_site",
]


from .config import load_site_config
from .content import discover_content
from .builder import build_site

