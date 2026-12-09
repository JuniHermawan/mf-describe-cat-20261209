#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program.

Writes a single line describing one very specific cat to
/output/entry.txt, as the competition requires.
"""

import os

ENTRY = (
    "My orange tabby Mochi naps on my laptop keyboard at 3 a.m., "
    "then yowls at the empty bowl he knocked over himself \u2014 "
    "landlord of a flat he never pays rent for."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
