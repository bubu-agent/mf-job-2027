#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one prediction/roast about what AI will do to a specific job
by 2027 to /output/entry.txt. Single line, at most 140 characters.
Python standard library only; deterministic output.
"""

import os
import sys

ENTRY = (
    "By 2027 AI will shoot your wedding and pick the best frames, "
    "and the photographer will explain why it missed your grandmother crying."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text: str) -> None:
    """Guard: the sealed scorer requires UTF-8 text of 1-140 chars,
    not only whitespace, on a single line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> int:
    # The line is a fixed constant: every run writes the same bytes.
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
