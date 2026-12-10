#!/usr/bin/env python3
"""Entry for "Funniest One-Line Excuse for Being Late" (second bounty).

Writes exactly one line (at most 200 characters) to /output/entry.txt:
the funniest excuse for being late.
Standard library only, no network, reads nothing.
"""

import os

LINE = "My cat sat on my laptop during a meeting invite, and now HR thinks I resigned."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
