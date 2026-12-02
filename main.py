#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one original final-boss name to /output/entry.txt.
Deterministic: no input, no randomness, no network.
"""

import os

BOSS_NAME = "Vorathkul"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(BOSS_NAME + "\n")


if __name__ == "__main__":
    main()
