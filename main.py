#!/usr/bin/env python3
"""The Funniest Text Your Dog Would Send You entry.

Writes the one-line dog text to /output/entry.txt (1-160 characters).
The harness may set MAKEFUN_OUTPUT_DIR; fall back to /output.
"""

import os

LINE = "I dug up your wedding ring from 2019. The one I buried. Steak and we're even, and Mom still thinks it was the drain."


def main() -> None:
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("dog text must be 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
