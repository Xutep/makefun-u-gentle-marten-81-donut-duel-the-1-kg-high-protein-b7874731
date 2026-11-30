#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS

DOUGH: 1000 g high-protein flour, 14 g instant yeast, 120 g sugar, 10 g salt, 4 eggs (~200 g), 420 ml warm milk (38\u00b0C), 100 g butter, 1 tsp vanilla.

1. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 10 min. Work in butter; knead 8 min more until elastic and windowpane-thin.
2. Cover; proof 60-75 min at 28\u00b0C until doubled. Punch down, roll 1.5 cm thick, cut 8 cm rings, 3 cm holes.
3. Proof 30-40 min until puffy and a poke springs back slowly.
4. Fry at 175-180\u00b0C, 60-75 sec a side, until deep golden. Drain on a rack, not paper.

GLAZE A - Honey vanilla: 150 g icing sugar, 3 tbsp milk, 1 tbsp honey, 1/2 tsp vanilla; dip warm donuts.
GLAZE B - Cinnamon sugar: toss hot donuts in 150 g sugar + 2 tsp cinnamon.

TIPS: 1. Keep oil 175-180\u00b0C: cooler oil soaks in grease, hotter burns outside, raw inside. 2. Fry 3-4 at a time so oil stays hot. 3. Never over-proof: if a dent stays, fry at once; rest scraps 10 min before re-rolling, so they stay soft."""

# The sealed gate accepts 1 to 1000 characters.
assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
