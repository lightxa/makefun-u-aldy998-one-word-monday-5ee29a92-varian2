#!/usr/bin/env python3
"""One Word Monday: a single word that sums up the entrant's Monday.

The word is "snooze": Monday morning is the snooze button winning
the first round. The alarm goes off, the weekend is still warm in
the bed, and the whole day starts with one more five minutes that
never really happens. It lands the Monday feeling at once, it is
not the first obvious Monday word, and it carries warmth and a
little wit instead of a flat label.
"""

import os
import sys

WORD = "snooze"


def validate(word: str) -> None:
    """Enforce the sealed gate: 1 to 16 chars, one word, not blank."""
    if not 1 <= len(word) <= 16:
        raise ValueError("entry must be 1 to 16 characters")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> int:
    validate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    sys.exit(main())
