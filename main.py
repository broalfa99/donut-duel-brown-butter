#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head.

Writes a complete brown-butter glazed brioche donut recipe to
/output/entry.txt: exact ingredient amounts, a step-by-step method with
times and temperatures, and a glaze, written for a beginner.

Dough ratios (baker's percentages on 500g flour): milk 48%, eggs ~20%,
butter 12%, sugar 12%, yeast 1.4%, salt 1.6% — a standard enriched dough
that fries light and cooks through at 175C.
"""

import os

ENTRY = """Brown-Butter Glazed Brioche Donuts (makes 12)

Ingredients: 500g bread flour, 60g sugar, 7g instant yeast, 8g salt, 240ml warm whole milk (40C), 2 large eggs, 60g softened butter, 1 tsp vanilla, 1L vegetable oil for frying. Glaze: 120g icing sugar, 3 tbsp brown butter, 2 tbsp milk, 1/2 tsp vanilla, pinch of salt.

Method: 1. Mix flour, sugar, yeast and salt. Add milk, eggs and vanilla; knead 8 minutes until smooth. Beat in butter; knead 5 more minutes until elastic and glossy. 2. Cover and rise 60-90 minutes until doubled. 3. Roll to 1.5cm thick; cut 12 rings (9cm cutter, 3cm hole). Rest 30 minutes until puffy. 4. Heat oil to 175C. Fry 60-75 seconds per side until deep golden; drain on a rack. 5. Whisk glaze ingredients until smooth; dip warm donuts, let set 10 minutes. Serve the same day."""


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"
    # A complete recipe needs all three parts: ingredients, method, glaze.
    for section in ("Ingredients:", "Method:", "Glaze:"):
        assert section in ENTRY, f"missing section: {section}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
