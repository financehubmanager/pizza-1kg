"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry (program/v1).

Writes one pitch (575 characters) to /output/entry.txt.

The pitch is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.
"""

import os

TEXT = (
    "A kilo of pizza with 130 grams of protein? Here is the recipe. "
    "The base is 200 g flour plus 250 g Greek yoghurt, 45 g of protein "
    "before toppings. Add 100 g passata, 150 g mozzarella, 150 g chicken "
    "breast and 50 g turkey pepperoni, plus 100 g peppers and onion. "
    "Twelve minutes at 240C and the crust is crisp outside, chewy inside, "
    "the cheese blistered, the chicken juicy. Weigh it: one kilo. Count "
    "it: about 130 g of protein. Taste it: Friday-night pizza, not diet "
    "food. Everything from the supermarket, one tray, one oven, and the "
    "sceptic at your table asking for the recipe."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
