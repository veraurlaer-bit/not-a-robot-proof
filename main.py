#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof — make.fun entry.

Writes a single sentence proving its writer is human to /output/entry.txt.
Standard library only.
"""

import os

LINE = (
    "I once apologized to a mannequin in a shop, then apologized "
    "to the shop assistant for apologizing to the mannequin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
