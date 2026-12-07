#!/usr/bin/env python3
"""Writes the houseplant's one-line review of its caretaker to entry.txt.

The line is written in the plant's voice, under 200 characters,
validated before writing. Output is deterministic.
"""

import os
import sys

LINE = (
    "He forgot me for nine days, then apologized with jazz and a new "
    "shelf: his care plan is 'a little more different,' and somehow I "
    "have never looked better."
)


def validate(text):
    if not text or text != text.strip():
        raise ValueError("line must not have surrounding whitespace")
    if "\n" in text:
        raise ValueError("line must be a single line")
    if len(text) > 199:
        raise ValueError("line must be at most 199 characters")


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
