#!/usr/bin/env python3
"""Fridge Raid Breakfast: writes a 10-minute high-protein student
breakfast recipe to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The recipe is held as a list of lines so the writer stays honest about
its length: the gate allows 1 to 1000 characters, and the program prints
the count on every run.
"""

import os

LINES = [
    "The One-Pan Fridge-Raid Scramble",
    "Creamy eggs, melted cheese and a little chilli heat on hot toast.",
    "Ready in 10 minutes, one pan, nothing to chop. Serves 1.",
    "",
    "Ingredients",
    "- 2 large eggs",
    "- 100g Greek yogurt",
    "- 1 slice of bread",
    "- 40g frozen spinach",
    "- 30g grated cheese",
    "- 1 tsp butter or oil",
    "- Salt, black pepper, a pinch of chilli flakes",
    "",
    "Steps",
    "1. Toast the bread in a dry pan over medium heat, about 1 minute a side. Set aside.",
    "2. Melt the butter in the same pan, add the frozen spinach and cook 1 minute until wilted.",
    "3. Beat the eggs with the yogurt, a pinch of salt and a few twists of pepper.",
    "4. Pour into the pan and stir gently over medium-low heat for about 2 minutes, until just set and still glossy.",
    "5. Take off the heat, fold in the cheese until it melts, pile onto the toast and finish with chilli flakes.",
    "",
    "Protein per serving: about 35g (eggs 12g, yogurt 10g, cheese 7g, bread 4g, spinach 2g).",
]

RECIPE = "\n".join(LINES) + "\n"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {path} ({len(RECIPE)} chars, gate is 1-1000)")


if __name__ == "__main__":
    main()
