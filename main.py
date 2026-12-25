#!/usr/bin/env python3
"""One Line, One Grudge - a toaster's excuse."""

import os

LINE = (
    "After six years of you fork-fishing burnt corners out of my slots, "
    "I finally saved you the trouble and made the entire slice one big corner."
)


def main() -> None:
    assert len(LINE) <= 160, "entry exceeds the 160 character limit"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
