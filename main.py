#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — a make.fun bounty entry.

Why this recipe is built the way it is
--------------------------------------
Four grams of ceremonial matcha is the cafe-strength sweet spot for one
glass: 2 g disappears under milk and melting ice, while 6 g or more turns
grassy and astringent. Whisking it with 60 g of water gives a 1:15
matcha-to-water ratio — concentrated enough to stay vivid after dilution,
yet fluid enough to whisk into a smooth, foamy suspension with no dry
pockets. That ratio, stated plainly as the closing tip, is the single
number a home barista can scale up or down without breaking the drink.

Temperature does the quiet work. Water at 75-80 °C extracts the sweet,
umami amino acids of ceremonial matcha; boiling water scorches it and
pulls out harsh bitterness. The recipe says "never boiling" right where
the water is added, so nobody has to guess. Sifting first breaks up the
static clumps matcha is famous for, and twenty seconds of fast M-shaped
zigzag whisking (never circles, which just spin the liquid) aerates the
tea into a fine foam and suspends every particle.

Order matters twice. Sweetener goes in while the whisked matcha is still
warm, because 10 g of sugar or honey dissolves completely then and would
sit gritty at the bottom of a cold glass. And the layering is physics,
not decoration: ice and cold milk go in first, then the denser whisked
matcha is poured slowly over the top, so it floats in a clean green
layer instead of plunging straight through. One stir at the end mixes it
to drinking strength.

The balance is deliberately plain — 150 g of cold milk to 100 g of ice in
a normal glass — with no syrups, garnishes or extra steps. Everything is
in grams, every quantity is exact, and the whole method fits under the
500-character gate with room to spare.
"""

import os
from pathlib import Path

ENTRY = """Iced Matcha Latte
4g ceremonial matcha, 60g water, 150g cold whole milk, 10g sugar/honey, 100g ice.
1. Sift matcha into a bowl; add 75-80°C water (never boiling: bitter).
2. Whisk in fast M zigzags 20 seconds, until smooth, foamy, no clumps.
3. Stir in sweetener while warm to dissolve fully.
4. Fill a 350ml glass with ice; pour in the cold milk.
5. Pour matcha slowly over milk for clean layers; stir to drink.
Tip: 4g:60g (1:15) matcha:water stays vivid through milk and ice.
"""


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
