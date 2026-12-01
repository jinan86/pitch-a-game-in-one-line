#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes one original one-line game pitch to /output/entry.txt.
Deterministic, no network, standard library only.
"""

import os

PITCH = (
    "Tideglass: rewind a sinking island one tide at a time, paying "
    "with your own yesterdays to pull strangers from waves yet to fall."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
