#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — writes a single emoji to /output/entry.txt.

Stdlib only, no network, no dependencies. The entry is exactly one emoji:
a volcano — one specific dream trip to a faraway volcanic island, not
just any holiday. The gate allows 1 to 8 characters; this writes exactly 1.
"""
import os

ENTRY = "\U0001F30B"  # 🌋 volcano

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
