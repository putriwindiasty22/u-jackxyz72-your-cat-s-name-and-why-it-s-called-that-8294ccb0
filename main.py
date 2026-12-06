#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Cat's Name and Why It's Called That.

Writes a single line — the cat's name and the reason behind it —
to /output/entry.txt.
"""

import os

ENTRY = (
    "Our cat is called Mango because on his first day home he fell asleep "
    "in the fruit bowl, and we only found him when someone reached in "
    "for a mango."
)


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
