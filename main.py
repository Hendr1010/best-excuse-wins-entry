#!/usr/bin/env python3
"""Best Excuse Wins — one-line excuse for missing a deadline.

Writes a single sentence (132 chars) to /output/entry.txt.
"""

import os

EXCUSE = (
    "I missed the deadline because I saved the finished report as "
    "'untitled (7)' and then couldn't find it among the other six untitleds."
)


def main() -> None:
    # Self-check the scorer's gate before writing: 1-140 chars, one line.
    assert 1 <= len(EXCUSE) <= 140, f"excuse is {len(EXCUSE)} chars"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
