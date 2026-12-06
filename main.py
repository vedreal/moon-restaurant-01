#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes the chosen review (candidates.md, C9, scored 23/25 against the kit's
judge rubric) to /output/entry.txt. Deterministic: the same bytes every run,
no network, no input, no randomness.
"""

import os

ENTRY = (
    "One star: the food was grey dust served in zero gravity, "
    "the waiter took three days to cross the room, the bill took four, "
    "and the only window faces away from Earth, which makes this moon "
    "restaurant an expensive hole in the ground."
)


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1 to 240
    # characters, not only whitespace, and the brief requires one sentence.
    text = ENTRY
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate allows 1-240"
    assert text.strip(), "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly the sentence, byte-identical
    # across runs.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
