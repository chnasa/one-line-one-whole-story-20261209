#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun entry.

Writes one fixed line (a complete tiny story: character + turn + ending)
to /output/entry.txt. Fully deterministic: no clock, no randomness,
no network, no file reads — the line is a constant.
"""
import os

LINE = (
    "Retired postman Eli sorted 214 undelivered letters every morning for a "
    "decade, until he opened the one addressed in his own handwriting and "
    "discovered he had spent forty years writing to the wife he lost."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
