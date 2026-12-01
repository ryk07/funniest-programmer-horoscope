#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes one original horoscope line to /output/entry.txt.
Stdlib only; no network, no files read, no process.cwd() use.
"""

import os
from pathlib import Path

LINE = (
    "Mars squares your deploy pipeline this week: Friday's release ships "
    "clean, and the one bug it hides waits patiently for your first day of holiday."
)


def main() -> None:
    # The harness writes to /output; honour MAKEFUN_OUTPUT_DIR when it sets one.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
