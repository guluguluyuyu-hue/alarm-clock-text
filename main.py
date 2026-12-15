#!/usr/bin/env python3
"""Write the 5 A.M. alarm-clock text entry to /output/entry.txt.

Self-checks the competition gate before writing: UTF-8 encodable,
1-140 characters, exactly one line, and not only whitespace.
"""

import os
import sys

ENTRY = (
    "It's 5 a.m. Your midnight self outsourced his discipline to me, "
    "said 'no mercy,' and went to bed a hero. I'm just the hitman. Up."
)

OUTPUT_PATH = "/output/entry.txt"


def check(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    entry.encode("utf-8")  # raises if not UTF-8 encodable


def main() -> int:
    check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
