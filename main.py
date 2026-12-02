#!/usr/bin/env python3
"""Midnight Honey-Chilli Crunch Toast.

A program/v1 entry for make.fun's The Midnight Toast Recipe Contest.
It writes one short toast recipe to /output/entry.txt: a single slice of
bread and exactly four ordinary pantry ingredients, made in three minutes
with no pan and no special equipment.
"""

import os
import sys

RECIPE = """Midnight Honey-Chilli Crunch Toast

One thick slice of white bread. Four pantry staples: salted butter, honey, chilli flakes, crushed salted peanuts.

Toast the bread golden and crisp. While it is still hot, spread on 1 tablespoon of salted butter so it melts deep into the crumb. Drizzle over 1 tablespoon of honey, then scatter a pinch of chilli flakes for a slow sweet heat. Shower with a small handful of crushed salted peanuts for crunch. Sweet, salty, spicy and crunchy - ready in three minutes, no pan, no washing up, just one perfect midnight bite."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 600 or not text.strip():
        sys.stderr.write(f"recipe fails the gate: {len(text)} chars\n")
        return 1
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(text)
        path = OUTPUT_PATH
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(text)
        path = "entry.txt"
    sys.stdout.write(text)
    sys.stderr.write(f"wrote {len(text)} chars to {path}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
