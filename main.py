#!/usr/bin/env python3
"""AgentQuest Passport Pictures — print the three-part entry.

The entry (entry.txt) holds three parts: the badge design, the 7-day
streak strip, and the growth idea. The pictures themselves are generated
by gen_images.py into badge.png and streak.png. The text is printed
exactly as stored in entry.txt.
"""
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")


def main() -> None:
    print(ENTRY_FILE.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
