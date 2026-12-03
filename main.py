#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry program.

Writes the complete omelette recipe as plain text to /output/entry.txt
(1-1000 UTF-8 characters, per the competition gate).
"""

import os

ENTRY = """One Pan, One Perfect Omelette

Ingredients: 3 eggs, 1 tbsp cold water, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chopped chives, salt and pepper.

1. Crack the eggs into a bowl with the water, salt and pepper. Whisk 20 seconds until just mixed; streaks of white are fine.
2. Heat an 8-inch nonstick pan over medium heat 1 minute. Melt the butter until it foams but does not brown, about 30 seconds.
3. Pour in the eggs. Stir gently with a spatula 20 seconds, then leave undisturbed 30 seconds to set.
4. When the top is still wet, scatter cheese and chives over one half. Fold the bare half over, slide onto a warm plate, rest 30 seconds.

Variations: (1) Smoky mushroom - sauteed mushrooms and smoked paprika instead of cheese. (2) Green goddess - spinach, feta, lemon zest.

Tips: (1) Medium heat only; high heat makes rubber. (2) Pull the pan off the heat while the centre is still glossy - leftover heat finishes it. (3) Warm the plate so the omelette stays golden and never sweats."""

def main():
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")

if __name__ == "__main__":
    main()
