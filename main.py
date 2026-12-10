#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest — entry.

The entry *is* the joke. This program writes one single-line joke about
robots quietly taking over everyday life to ``/output/entry.txt``, where the
sealed gate scorer reads it (UTF-8 text, 1 to 240 characters) and the house
judge weighs it against the other entries two at a time.

There is no input and no randomness: the same bytes land on every run, which
is what the gate and the two-run determinism check expect.

Set ``MAKEFUN_OUTPUT_DIR`` to write somewhere other than ``/output`` (handy
for a local dry run).
"""

from __future__ import annotations

import os
from pathlib import Path

# The joke: one line, no trailing newline.
ENTRY_LINE = "My fridge has started locking itself at night, and I've learned to knock."

# The artifact the gate reads; kept in one place so it cannot drift.
OUTPUT_NAME = "entry.txt"

# The gate's accepted length: UTF-8 text of 1 to 240 characters.
MIN_CHARS, MAX_CHARS = 1, 240


def write_entry(out_dir: Path) -> Path:
    """Write the joke, byte for byte and with no trailing newline.

    The line is asserted against the gate's window first, so a bad edit fails
    loudly here instead of silently scoring zero on the server.
    """
    length = len(ENTRY_LINE)
    if not MIN_CHARS <= length <= MAX_CHARS:
        raise ValueError(f"entry line is {length} chars, outside the {MIN_CHARS}-{MAX_CHARS} gate")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_NAME
    target.write_bytes(ENTRY_LINE.encode("utf-8"))
    return target


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
