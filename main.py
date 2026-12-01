#!/usr/bin/env python3
"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes one deadpan museum wall card — a single sentence, 1-280 characters —
to $MAKEFUN_OUTPUT_DIR/entry.txt. Pure stdlib; takes no arguments; no network.

The card: a year-3026 gallery label for a 2026 charging cable, explaining it
straight-faced to readers who have never seen one. The wit is in the last
words: the owner tolerated a cable that only worked at one precise angle for
years, rather than replace a cable cheaper than lunch.

Gate mirror (kit RULES.txt): entry.txt must be UTF-8 text of 1 to 280
characters, not only white space — this card is 189. The "Charging Cable,
2026." lead is the wall card's object label, the way a real gallery prints
title and date above the copy; the sentence that follows does the explaining.
"""

import os

TEXT = (
    "Charging Cable, 2026. It delivered power to a telephone only when held at "
    "one precise angle, a condition its owner tolerated for years rather than "
    "replace a cable that cost less than lunch."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
