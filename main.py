#!/usr/bin/env python3
"""Iced matcha latte in grams — deterministic, zero-dependency entry.

Writes one short recipe (1-500 chars) to /output/entry.txt.
"""
from pathlib import Path

# Balanced single-glass ratios, all weighed in grams.
MATCHA_G = 4        # ceremonial matcha
WATER_G = 60        # 1:15 matcha-to-water
MILK_G = 180        # cold milk
SWEETENER_G = 12    # honey or simple syrup
ICE_G = 120
WATER_C = 75        # hot enough to whisk smooth, never boiling


def build_recipe() -> str:
    return (
        "Iced Matcha Latte (1 glass)\n"
        f"{MATCHA_G}g ceremonial matcha, {WATER_G}g water, {MILK_G}g cold milk, "
        f"{SWEETENER_G}g honey or syrup, {ICE_G}g ice.\n"
        f"1. Sift matcha into a bowl. Add half the {WATER_C}\u00b0C water, whisk to a "
        "paste, add the rest and whisk in a fast W motion 20 seconds until frothy.\n"
        "2. Stir sweetener into milk in a tall glass, then add ice.\n"
        "3. Pour matcha slowly over the back of a spoon so it layers on top. "
        "Stir to drink.\n"
        f"Tip: {WATER_C}\u00b0C, never boiling\u2014hotter turns matcha bitter; "
        "1:15 matcha-to-water stays vivid, not thin."
    )


def main() -> None:
    text = build_recipe()
    assert 1 <= len(text) <= 500, f"entry must be 1-500 chars, got {len(text)}"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)
    print(f"\n[{len(text)} chars -> {out}]")


if __name__ == "__main__":
    main()
