#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun bounty entry.

Writes one sentence (19 words, 99 characters) to /output/entry.txt.
Deterministic: no network, no randomness, the same bytes on every run.
"""

import os

SENTENCE = "I cried at a dog food commercial, then ate cereal standing over the sink like a raccoon in pajamas."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
