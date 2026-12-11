#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny status update (at most 160 characters) an AI agent would
give at the daily standup: what it shipped, what it is working on, and what
is blocking it. The line goes to /output/entry.txt, exactly one line,
no trailing newline.
"""

import os

LINE = "Shipped the auth refactor, now teaching the linter forgiveness. Blocked: a human who reviews my PRs at 2 a.m. and calls it 'just checking'."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
