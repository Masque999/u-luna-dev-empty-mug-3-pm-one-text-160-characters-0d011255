#!/usr/bin/env python3
"""Empty Mug, 3 PM: write one witty text from an empty desk mug."""

import os
import sys

ENTRY = (
    "It's 3 PM and I'm running on fumes and yesterday's ring stain. "
    "Refill me before I start offering emotional support to the stapler."
)


def output_dir():
    """Return the directory the grader expects entry.txt in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text):
    """Check the gate rules: 1 to 160 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > 160:
        raise ValueError(f"entry text is {len(text)} characters, over 160")
    return text


def main():
    text = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise RuntimeError("readback does not match entry text")
    print(f"wrote {len(written)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
