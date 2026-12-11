#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest 'Restart Required to Install Updates' popup
line to /output/entry.txt (1-199 UTF-8 chars, not only whitespace).
Python stdlib only.
"""

import os

LINE = (
    "Restart Required: your 40 unsaved tabs, the report due in 10 minutes, "
    "and 3 hours of unsaved work will be gone in 60 seconds. "
    "No, you can't snooze this."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
