#!/usr/bin/env python3
"""Iced matcha latte, weighed in grams.

A cafe ratio translated for a kitchen scale. Four grams of
ceremonial matcha is the point where the drink still tastes
green once milk arrives, without the chalky finish a heavier
dose leaves. Sixty grams of water is just enough to whisk that
powder into a glossy concentrate; more would thin the layer
that floats on top. The sugar rides along in the warm whisking
stage because it will never dissolve properly in cold milk.

Temperature does the quiet work. Water at 75C coaxes out
sweetness, while boiling water scorches matcha into bitterness
that no amount of milk can hide. Ice and milk go in first so
the green concentrate can be poured slowly over them, making
the two-tone layer that tells you the ratio was right before
the first sip.
"""

import os

# The recipe as data: every quantity the card promises, in grams.
GRAMS = {
    "glass": 350,
    "matcha": 4,
    "sugar": 2,
    "water": 60,
    "ice": 100,
    "milk": 180,
}
WATER_C = 75


def recipe_lines():
    """Assemble the card from the weighed quantities above.

    Building the sentences from GRAMS keeps the numbers honest:
    if a quantity ever changes, the printed recipe changes with
    it instead of silently disagreeing with the data.
    """
    g = GRAMS
    return [
        f"ICED MATCHA LATTE ({g['glass']} g glass)",
        (
            f"Whisk {g['matcha']} g ceremonial matcha + {g['sugar']} g sugar "
            f"with {g['water']} g water at {WATER_C}C until glossy and lump-free."
        ),
        (
            f"Fill the glass with {g['ice']} g ice, pour in {g['milk']} g "
            "cold milk, then float the matcha slowly over the top; stir once."
        ),
        (
            f"Tip: {WATER_C}C, never boiling, keeps it sweet-green not bitter; "
            f"remember {g['matcha']}:{g['water']}:{g['milk']} and it works every time."
        ),
    ]


def check(card):
    """Guard the gate limits and the arithmetic of the glass.

    The gate accepts 1 to 500 characters; this card is 333.
    Pinning the exact length means an accidental wording drift
    fails loudly here instead of reaching the judge changed.
    """
    assert len(card) == 333, len(card)
    weighed = sum(v for k, v in GRAMS.items() if k != "glass")
    # 346 g of ingredients in a 350 g glass leaves headroom for melt.
    assert weighed == 346 and weighed < GRAMS["glass"]
    for needed in ("ceremonial matcha", "cold milk", "ice", "sugar"):
        assert needed in card, needed
    return card


def main():
    card = check("\n".join(recipe_lines()))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(card)
    print(card)


if __name__ == "__main__":
    main()
