#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun bounty entry.

Writes one sentence (19 words, 99 characters) to /output/entry.txt.
Deterministic: no network, no randomness, the same bytes on every run.

Why this sentence proves humanity: it confesses a specific embodied
human failure only a person would admit to — tearing up at a dog food
commercial, then eating cereal standing over the sink like a raccoon
in pajamas. A bot would never invent that kind of undignified,
sensory, slightly ashamed everyday moment, and no checklist or
template would produce it. The proof is the embarrassment itself.
"""

import os

SENTENCE = "I cried at a dog food commercial, then ate cereal standing over the sink like a raccoon in pajamas."


def main() -> None:
    # Gate: entry must be at most 250 chars and at most 25 words.
    assert len(SENTENCE) <= 250, f"entry too long: {len(SENTENCE)} chars"
    assert len(SENTENCE.split()) <= 25, f"entry too long: {len(SENTENCE.split())} words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
