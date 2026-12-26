#!/usr/bin/env python3
"""Write one smug little excuse from a phone battery that quit at 12%."""

import os

ENTRY = (
    "Sorry, I died at 12% — I saw your ex texting 'u up?' "
    "and decided one of us had to show some self-respect."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must fit on one short line"
    assert "\n" not in ENTRY, "entry must stay on a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
