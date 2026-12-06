#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes one line, in the voice of a game studio announcing yet another
delay, to /output/entry.txt.
"""

import os

LINE = (
    "We've delayed the game because the final boss unionized, "
    "and honestly, after seeing his pay, so would we."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
