#!/usr/bin/env python3
"""Drama Queen Houseplant — writes one dramatic line in the voice of a
neglected houseplant to /output/entry.txt."""

import os

LINE = "You named me Fern, parked me by the window for the aesthetic, and now you're letting me die for the aesthetic."

# The gate requires 1-140 characters of non-whitespace UTF-8 text.
if not (1 <= len(LINE) <= 140 and LINE.strip()):
    raise ValueError("entry line must be 1-140 non-blank characters")

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
