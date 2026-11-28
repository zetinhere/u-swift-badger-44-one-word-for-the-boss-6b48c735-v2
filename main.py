#!/usr/bin/env python3
"""One Word for the Boss — entry program.

Writes exactly one word describing the boss to /output/entry.txt:
no trailing newline, valid UTF-8, within the 1-30 character gate.
"""
import os

WORD = "Hovercraft"  # the boss who hovers over every shoulder, everywhere, always



def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(WORD.encode("utf-8"))


if __name__ == "__main__":
    main()
