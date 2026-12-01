#!/usr/bin/env python3
"""Pitch a Game in One Line — make.fun entry.

Writes one original one-line game pitch (129 characters) to
/output/entry.txt. Deterministic, no network, standard library only.
"""

import os

PITCH = (
    "Swapmeet: trade memories at a night market \u2014 barter your childhood "
    "for the skill you need to save it, then haggle to buy it back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
