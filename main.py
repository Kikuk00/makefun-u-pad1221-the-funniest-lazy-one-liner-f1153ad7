#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — writes one lazy joke to /output/entry.txt.

Standard library only. Deterministic: the same line every run.
"""

import os

LINE = "My step counter gave up and started counting my excuses instead \u2014 it's already at 10,000."


def main() -> None:
    # Gate check, mirroring the competition's own rule: 1-200 chars, one line.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
