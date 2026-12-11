#!/usr/bin/env python3
"""Write the one-line excuse for the make.fun bounty to /output/entry.txt."""
import os

ENTRY = "The train doors closed on my bag strap at 8:47, so I commuted one stop as luggage."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Gate read-back: UTF-8, 1-200 chars, not whitespace-only, single line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        text = f.read()
    assert 1 <= len(text) <= 200, "entry length out of gate"
    assert text.strip(), "entry is whitespace-only"
    assert "\n" not in text, "entry must be a single line"
    assert text == ENTRY, "entry mismatch on read-back"


if __name__ == "__main__":
    main()
