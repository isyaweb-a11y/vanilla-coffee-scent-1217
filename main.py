#!/usr/bin/env python3
"""Vanilla-coffee simmer-pot room scent, written to /output/entry.txt."""
import os

RECIPE = "HOTEL-LOBBY VANILLA COFFEE — a simmer-pot room scent\n\nIn a small saucepan: 500 ml water, 20 g coffee beans cracked with a mug's base, 1 vanilla pod split lengthways (or 10 ml extract, added later), 5 g cocoa, 10 g orange peel in two strips, one 3 g cinnamon stick, and a pinch of salt — salt makes vanilla smell sweeter.\n\nBring to the barest simmer, then lowest heat. Never boil: boiling turns coffee bitter and vanilla flat. In 10 minutes the room smells like a patisserie selling expensive candles — warm vanilla first, roasted coffee underneath, orange on top so it never turns heavy.\n\nTop the water up every 30 minutes; it perfumes for 2-3 hours. Using extract? Stir it in off the heat, or the aroma cooks away.\n\nRoom scent only — not for skin, never leave the pot unattended."

MAX_CHARS = 800
OUT = "/output/entry.txt"


def main():
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"simmer-pot recipe is {len(text)} chars, outside the 1-{MAX_CHARS} gate"
        )
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUT} ({len(text)} chars)")

# Simmer, never boil. Extract goes in off the heat.
if __name__ == "__main__":
    main()
    print("simmer pot on; hotel lobby loading")
