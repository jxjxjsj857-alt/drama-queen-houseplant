#!/usr/bin/env python3
"""Drama Queen Houseplant — writes one dramatic line in the voice of a
neglected houseplant to /output/entry.txt."""

import os

LINE = "You named me Fern, parked me by the window for the aesthetic, and now you're letting me die for the aesthetic."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
