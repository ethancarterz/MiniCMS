# MiniCMS

MiniCMS is a tiny file-based content management system aimed at solo hackers
who want to keep a couple of pages or a small blog without a database.

The idea is:
- store content as Markdown files on disk
- have a very small configuration file
- render everything into a simple static HTML tree

This repository holds a minimal reference implementation plus some helper
scripts. It is intentionally small and straightforward rather than feature
complete.

## Goals

- Keep the codebase easy to read in one evening.
- Prefer boring technology over clever abstractions.
- Make it easy to migrate content later if needed.

## Non-goals

- No admin UI, no user accounts.
- No plugins or theme marketplace.
- No attempt to be fast at massive scale.

## High level layout

- `minicms/` — core library and CLI entry point.
- `examples/` — example site configuration and content.
- `scripts/` — helper utilities used during development.
- `tests/` — basic tests and smoke checks.

Everything is written in Python and kept deliberately dependency-light.

## Notes

This is a small side project that I tweak now and then. The goal is to keep
the features modest and the code readable rather than turn it into a full CMS.

## Quick start

- Create a `site.json` similar to the one under `examples/`.
- Put a couple of markdown files under your chosen `content_dir`.
- Run the CLI:

```bash
python -m minicms.cli --config site.json
```

Rendered HTML files will appear under `output_dir`. The HTML output is very
small on purpose and is easy to extend by hand if needed.
