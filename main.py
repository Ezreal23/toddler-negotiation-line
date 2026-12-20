#!/usr/bin/env python3
"""Write a toddler's one-line negotiation to /output/entry.txt."""

import os

LINE = "Two broccoli bites for two stories, and I sleep when Teddy yawns first, deal?"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
