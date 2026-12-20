#!/usr/bin/env python3
"""Writes one Wi-Fi router confession to /output/entry.txt."""

import os

LINE = (
    "I don't die at 11:58, I clock out. You've had me plugged in behind "
    "the couch since 2019 and nobody's said thanks once."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
