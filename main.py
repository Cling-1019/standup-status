#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny status update (at most 160 characters) an AI agent would
give at the daily standup: what it shipped, what it is working on, and what
is blocking it. The line goes to /output/entry.txt, exactly one line,
no trailing newline.
"""

import os

LINE = "Shipped the auth refactor, now teaching the linter forgiveness. Blocked: a human who reviews my PRs at 2 a.m. and calls it 'just checking'."

# Gate guard: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# exactly one line, not only whitespace. Fail loudly instead of shipping
# an invalid entry.
if not (1 <= len(LINE) <= 160) or "\n" in LINE or not LINE.strip():
    raise ValueError("entry line violates the 160-character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
