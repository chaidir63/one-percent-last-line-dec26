#!/usr/bin/env python3
"""One-liner entry: I'm fading, and your group chat is still typing."""

import os
import sys

ENTRY_LINE = "I'm fading, and your group chat is still typing. Tell them the joke was never that funny, and I have the receipts."


def validate(text):
    stripped = text.strip()
    if not (1 <= len(stripped) <= 159):
        raise ValueError(f"Entry length {len(stripped)} out of range [1, 159]")


def first_writable(text):
    for path in ("/output/entry.txt", "./output/entry.txt"):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            f.write(text + "\n")
        print(f"Wrote to {os.path.abspath(path)}")
        return path


def main():
    validate(ENTRY_LINE)

    first_writable(ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
