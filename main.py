#!/usr/bin/env python3
"""Velvet espresso room scent: exact quantities, room use only.

Revision: quantities stay exact so the simmer is repeatable.
"""

import os
from pathlib import Path

ENTRY = """Velvet Espresso Room Scent (room only, never on skin)
Mix: 600 ml water, 35 g coarsely cracked coffee beans, 1 split vanilla pod with seeds scraped in, 1 tbsp dark brown sugar, 2 strips orange peel without pith, 3 crushed cardamom pods, 1 tsp cocoa powder, a pinch of salt.
1. Warm everything in a small pan to a bare simmer; never boil.
2. Cover 10 minutes on the lowest heat, then uncover 15 minutes, adding 100 ml hot water if it drops by a third.
3. Strain into a heatproof bowl and set it where air moves; rewarm once the next day, never leave it unattended.
Scent: dark espresso softened by vanilla cream, orange oil and cardamom, like a hotel lounge after dessert: warm, rounded, not sweet."""
CAP = 800


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= CAP, len(text)
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        folder = Path(configured)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        folder = Path("/output")
    else:
        folder = Path(__file__).resolve().parent / "output"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"{len(text)} chars:\n{text}")


if __name__ == "__main__":
    main()
