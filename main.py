#!/usr/bin/env python3
"""One-line answer to: Apakah semua air sama?"""

import os

LINE = (
    "Tidak. Kimianya sama, nasibnya beda: air galon habis tengah malam "
    "lebih langka dari air terjun."
)

# Gate: UTF-8 text, 1-140 characters, one line.
assert 1 <= len(LINE) + 1 <= 140
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
