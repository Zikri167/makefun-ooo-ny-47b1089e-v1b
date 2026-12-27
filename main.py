#!/usr/bin/env python3
"""Write a one-sentence New Year's Day out-of-office reply to entry.txt."""

import os
import sys

LINE = (
    "I'm out of office for New Year's Day and will reply on January 2nd "
    "as the newly installed 2027 version of me — release notes: "
    "same bugs, new year."
)


def validate(line):
    if not line or len(line) > 280:
        raise ValueError("line must be 1-280 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    terminators = sum(line.count(mark) for mark in ".!?")
    if terminators != 1 or line[-1] not in ".!?":
        raise ValueError("line must be exactly one sentence")
    if "  " in line:
        raise ValueError("line must not contain double spaces")


def main():
    validate(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
