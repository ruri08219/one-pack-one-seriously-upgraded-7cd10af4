#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the winning recipe text to /output/entry.txt for the make.fun
judged-artifact harness (program/v1). Stdlib only, no network,
deterministic: the same recipe bytes on every run.
"""

import os

RECIPE = """Brown-Butter Garlic Noodles — one pack chicken instant noodles.
Broth boost: 400 ml water, seasoning sachet, 1 tsp sesame oil, 1 tsp rice vinegar, 1/2 tsp sugar.
Protein: 1 egg. Veg: 2 spring onions, sliced; 30 g baby spinach. Toppings: 1 tbsp chilli crisp, 1 tbsp crispy shallots.
1. Boil 400 ml water; cook noodles 2 min on high.
2. Melt 15 g butter in a pan on medium, swirling so it browns evenly; pull off the heat once it turns amber, 2 min; stir in 1 crushed garlic clove, 20 sec.
3. Drain noodles, keep 60 ml broth; stir in seasoning, sesame oil, vinegar, sugar.
4. Toss noodles in brown-butter garlic until glossy; fold in spinach 30 sec until wilted.
5. Fry egg sunny-side up in the same pan, 2 min on medium. Top with egg, spring onions, chilli crisp, shallots.
Variations: swap butter for 1 tbsp peanut butter + lime juice; add 50 g tinned tuna + lemon zest.
Tips: pull butter off at amber — it keeps cooking; drain well so sauce coats, not swims; eat at once — noodles sog in 5 min."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
