#!/usr/bin/env python3
"""Build static HTML from Markdown docs for the AI Home Organizing Manual."""

import markdown
import sys
from pathlib import Path


def build_doc(md_path: Path, html_path: Path) -> None:
    """Convert a single Markdown doc to HTML."""
    with open(md_path, "r") as f:
        content = f.read()
    html_content = markdown.markdown(
        content, extensions=["fenced_code", "codehilite", "tables"]
    )
    with open(html_path, "w") as f:
        f.write(html_content)


def main() -> None:
    base = Path("docs")
    docs = [
        ("cleaning-schedules.md", "cleaning-schedules.html"),
        ("decluttering.md", "decluttering.html"),
        ("inventory.md", "inventory.html"),
    ]

    for md_name, html_name in docs:
        md_path = base / md_name
        html_path = base / html_name
        if not md_path.exists():
            print(f"Warning: {md_path} not found, skipping.", file=sys.stderr)
            continue
        build_doc(md_path, html_path)
        print(f"Built {html_path} from {md_name}")


if __name__ == "__main__":
    main()