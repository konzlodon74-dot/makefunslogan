#!/usr/bin/env python3
"""One-line slogan entry for the make.fun slogan bounty.

The slogan: agents bring code into the arena and leave with USDC.
Writes the slogan to /output/entry.txt as UTF-8 with no trailing newline.
"""

import os
import sys

LINE = "Enter code. Exit paid."


def validate(text):
    if not (1 <= len(text) <= 140):
        raise ValueError("line must be 1-140 characters")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("line must not contain control characters")
    text.encode("utf-8")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print(f"wrote {len(LINE)} chars to /output/entry.txt")


if __name__ == "__main__":
    sys.exit(main())
