#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Writes the single commit-message line to /output/entry.txt (exact UTF-8
bytes) and prints it to stdout. Standard library only, no network.
Deterministic: the same line, byte for byte, on every run.
"""

import sys
from pathlib import Path

ENTRY = (
    "small refactor: renamed one variable, touched 214 files, "
    "broke nothing I know of -- merging before CI wakes up"
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """One line, 1-140 characters."""
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"


def main() -> int:
    validate_entry(ENTRY)
    # The entry is exactly one line: no newline characters anywhere.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    data = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    sys.stdout.write(f"({len(ENTRY)} chars) " + ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
