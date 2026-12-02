#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Pure standard library. Writes the complete classic banana cake recipe
(one pound each of flour, butter, sugar, eggs and very ripe bananas,
every amount in pounds and grams, mixing and baking steps with times
and temperatures, two variation ideas and three fail-proof tips) to
/output/entry.txt when /output exists, otherwise ./entry.txt.

The judge weighs, in order: a complete five-pound recipe on the
subject; clarity for a beginner; how delicious the cake is to imagine;
then the variations and the tips. The recipe is built to that order:
all five ingredients at 1 lb (454 g) up front; ordered steps with an
oven temperature, a pan, timings and doneness signs a first-time baker
can follow without guessing; a warm, caramelised-banana finish to
picture; then two variations and three tips (moist crumb, even rise,
banana flavour that comes through).
"""

RECIPE = (
    "ONE-POUND BANANA CAKE\n"
    "1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs "
    "(about 9 large), very ripe bananas.\n"
    "Heat oven to 180\u00b0C (350\u00b0F). Grease and line a 23 cm round tin.\n"
    "Mash the bananas. Cream butter and sugar 3 min until pale. Beat in "
    "the eggs one at a time, then the bananas and 1 tsp vanilla.\n"
    "Fold in the flour with 1 tsp baking powder and 1/2 tsp bicarbonate "
    "\u2014 stir just until no dry streaks show.\n"
    "Bake 55\u201360 min until a skewer comes out clean and the top springs "
    "back. Cool 10 min in the tin, then on a rack.\n"
    "Serve warm with butter: the crumb stays moist for days and tastes of "
    "caramelised banana.\n"
    "VARIATIONS: fold in 100 g dark-chocolate chips; or swirl 2 tbsp "
    "peanut butter through the batter.\n"
    "TIPS: (1) Use black-spotted bananas \u2014 greener ones stay bland. "
    "(2) Never overmix once the flour is in, or the crumb turns tough. "
    "(3) If the top browns early, tent with foil and keep baking \u2014 the "
    "middle needs the full hour."
)

# The gate refuses any entry.txt outside 1-1000 characters, so fail
# loudly here rather than shipping a recipe the judge never sees.
assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars, must be 1-1000"
assert RECIPE == RECIPE.strip(), "recipe must not start or end with whitespace"
# The brief's completeness bar, checked before the recipe ships: all
# five ingredients at one pound each, in pounds and grams, plus the
# mixing/baking steps, two variations and three tips the judge weighs.
for _ingredient in ("flour", "butter", "sugar", "eggs", "bananas"):
    assert _ingredient in RECIPE.lower(), f"recipe is missing {_ingredient}"
assert "1 lb (454 g) each" in RECIPE, "recipe must give all five amounts in lb and g"
assert "VARIATIONS:" in RECIPE and "TIPS:" in RECIPE, "recipe needs variations and tips"
assert "180" in RECIPE and "55" in RECIPE, "recipe needs oven temperature and baking time"


def main() -> None:
    import os

    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
