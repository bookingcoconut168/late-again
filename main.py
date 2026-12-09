#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one funny, plausible excuse for arriving late to /output/entry.txt.
Python 3 standard library only; deterministic output.
"""

import os

LINE = "Sorry I'm late \u2014 my satnav sent me to the wrong office and I sat through ten minutes of someone else's meeting."


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE == LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
