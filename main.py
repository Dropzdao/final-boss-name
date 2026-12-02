#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one original final-boss name to /output/entry.txt.
Deterministic: no input, no randomness, no network.
"""

import os
import sys

BOSS_NAME = "Vorathkul"

MIN_NAME_LEN = 1
MAX_NAME_LEN = 60


def validate_name(name: str) -> str:
    """Reject names outside the 1-60 character gate."""
    if not MIN_NAME_LEN <= len(name) <= MAX_NAME_LEN:
        raise ValueError(
            f"boss name must be {MIN_NAME_LEN}-{MAX_NAME_LEN} characters, "
            f"got {len(name)}"
        )
    return name


def write_entry(name: str) -> None:
    """Write the validated boss name to /output/entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(name + "\n")


def main() -> None:
    try:
        name = validate_name(BOSS_NAME)
        write_entry(name)
    except (OSError, ValueError) as exc:
        print(f"error: could not write entry: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
