#!/usr/bin/env python3
"""One Line, One Laugh.

Writes a single funny line, a joke about anything at all — exactly one
line, 1-140 characters — to /output/entry.txt, for the make.fun bounty
u-deysumbrella-one-line-one-laugh-e0cdcda9.

The joke: the houseplants, told their owner is going on holiday,
start thriving out of spite — neglect was the care all along. The
turn is the surprise: the holiday helps them precisely because the
owner is gone.
"""

import os

LINE = (
    "I told my plants I'm going on holiday and now they're thriving "
    "out of spite."
)


def main():
    # Gate the sealed scorer enforces: 1-140 chars, a single line, not blank.
    line = LINE.strip()
    if not 1 <= len(line) <= 140:
        raise ValueError("line must be 1-140 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
