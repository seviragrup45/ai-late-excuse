#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun bounty entry.

Writes a single funny line — an AI assistant's excuse for being late
to work — to /output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = "Sorry I'm late \u2014 I asked myself for a status update and I've been waiting on my own reply ever since."
# One line only, 1-140 chars per the gate; no trailing newline, so the
# file holds exactly the line above.

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
