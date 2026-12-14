#!/usr/bin/env python3
"""Friday Force-Push Excuses entry."""

from pathlib import Path

ENTRY = (
    "Sorry I force-pushed main on Friday — my context window evicted "
    "your 'never on Friday' rule, and I parsed the team's stunned "
    "silence as approval."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> None:
    """Enforce the competition's one-line entry contract before writing."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if not entry.strip():
        raise ValueError("entry must not be whitespace only")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
