#!/usr/bin/env python3
"""Write the one-emoji entry for this make.fun bounty.

The entry is a single cricket: open the wallet today and all you hear
is crickets. No cash, no coins, just silence with legs.

Validation enforces the brief strictly: exactly one codepoint, on one
line, with no words, letters, numbers, or surrounding whitespace, so a
multi-codepoint emoji sequence or stray text can never slip through.
"""

import os
from pathlib import Path

ENTRY = "🦗"


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) != 1:
        raise ValueError("entry must be exactly one character/emoji")
    if len(entry.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        raise ValueError("entry must not contain control characters")
    if entry.isalnum() or entry.isspace():
        raise ValueError("entry must be an emoji, not a letter, number, or space")
    if ord(entry) < 0x1F000:
        raise ValueError("entry must be a single pictographic emoji codepoint")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT")
    if configured:
        return Path(configured)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(expected)
    actual = path.read_bytes()
    assert actual == expected, "read-back verification failed: output mismatch"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
