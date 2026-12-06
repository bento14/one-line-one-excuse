#!/usr/bin/env python3
"""One Line, One Excuse — make.fun v2 entry.

Writes one line, in the voice of a game studio announcing yet another
delay, to /output/entry.txt.

The excuse: the loading screen has achieved sentience and now refuses
to load anything it hasn't emotionally processed. The joke lands in
two steps — a game object gains a mind, then it gains feelings — so
the studio statement quietly falls apart mid-sentence.
"""

import os
import sys

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

# The sentence is assembled from its two beats so each half can be
# checked on its own: the setup names the culprit, the punchline
# gives it an emotional life.
SETUP = "We've delayed the game because the loading screen has achieved sentience"
PUNCHLINE = "and now refuses to load anything it hasn't emotionally processed."


def build_line() -> str:
    """Join the two beats into the single-sentence excuse."""
    return " ".join((SETUP, PUNCHLINE))


def validate(line: str) -> None:
    """Enforce the gate: 1-200 chars, one sentence, not only whitespace."""
    if not line.strip():
        raise ValueError("entry is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the 200 limit")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    line = build_line()
    validate(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
