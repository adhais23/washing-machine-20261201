#!/usr/bin/env python3
"""Entry program: writes the washing machine's one-liner to /output/entry.txt."""

import os
import sys

LINE = "You feed me gym clothes and expect a miracle. I am a washer, not a priest."


def main():
    os.makedirs("/output", exist_ok=True)
    os.umask(0o022)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
