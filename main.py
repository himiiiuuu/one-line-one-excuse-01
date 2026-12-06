#!/usr/bin/env python3
"""One Line, One Excuse — entry program.

Writes one funny sentence to /output/entry.txt: the studio's excuse for
delaying its biggest game yet again.
"""
import os

SENTENCE = (
    "We're delaying the game again: our QA team fell in love with a crash bug, "
    "named him Gerald, and voted 14-2 to keep him as a main character."
)


def main():
    # Gate: the entry must be 1..200 characters of UTF-8 text, one line.
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    assert "\n" not in SENTENCE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
