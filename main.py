#!/usr/bin/env python3
"""The Printer's Defence: one first-person excuse from the office printer."""

import os
import sys

LINE = (
    "Five minutes before your deadline, I jammed on page one: "
    "'Q3 Results' over charts marked Q2. "
    "I am a printer, not an accomplice."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
