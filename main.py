#!/usr/bin/env python3
"""Write one original dad joke, one line, to entry.txt.

Deterministic: the same line is written on every run, stdlib only,
no network access.
"""

import os
import sys

LINE = "I told the calendar my jokes were dated, and it said, \"At least I'm on time.\""

MAX_CHARS = 140
OUTPUT_FILENAME = "entry.txt"


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
