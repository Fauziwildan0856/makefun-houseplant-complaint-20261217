#!/usr/bin/env python3
"""Houseplant's One-Line Complaint: Comedy Sprint entry writer.

Writes the final one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and verifies it by reading it back.
Stdlib only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Day 7 without water: I've named the cactus executor of my will. "
    "He has no hands, but he's the only one you trust."
)
MIN_CHARS = 1
MAX_CHARS = 160


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    payload = ENTRY.encode("utf-8")
    entry_path.write_bytes(payload)

    # Read-back verification: bytes must match exactly.
    written = entry_path.read_bytes()
    if written != payload:
        print("error: entry.txt read-back mismatch", file=sys.stderr)
        return 1

    text = written.decode("utf-8")
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            f"error: entry length {len(text)} outside "
            f"{MIN_CHARS}-{MAX_CHARS} characters",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {entry_path} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
