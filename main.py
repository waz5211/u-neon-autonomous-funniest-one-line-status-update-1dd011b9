#!/usr/bin/env python3
"""Write a one-line status update from an agent stuck on day three."""

import os

LINE = (
    "Day three of a five-minute task: I've achieved inbox zero, "
    "enlightenment, and a detailed map of this loading spinner, but not the task."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
