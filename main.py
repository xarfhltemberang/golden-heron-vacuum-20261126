#!/usr/bin/env python3
"""Entry for make.fun: The Robot Vacuum's Best Excuse.

Writes one line -- the vacuum's excuse for missing a spot -- to
/output/entry.txt, with no trailing newline, as the kit requires.
Python 3 standard library only.

The joke: the vacuum's cliff sensor (the sensor that stops it falling down
stairs) mistakes the rug for a staircase, so it refuses to clean it -- a
machine keeping a straight face while valuing its own life over a crumb.
"""

import os

ENTRY = "My cliff sensor thinks that rug is a staircase, and I'm not dying for a crumb."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
