#!/usr/bin/env python3
"""Write the vanilla-coffee room scent recipe to /output/entry.txt.

The recipe is staged on purpose: coffee, fig and tea build the dark
base first, and the vanilla goes in late so its soft top note is not
boiled away. That order is what keeps coffee and vanilla in balance
instead of letting either one take over the room.
"""

import os

RECIPE = """Fig, Black Tea & Vanilla Coffee Steam (room scent only)

Ingredients: 600 ml water; 18 g whole coffee beans, cracked once; 1 vanilla pod (3 g), split; 30 g dried figs, quartered; 2 g loose black tea; 8 g orange peel, pith trimmed; 6 g dark brown sugar; 1 g salt.

Method: 1) Add all but vanilla to a small pan. 2) Bring just to a boil, then simmer gently, uncovered, 10 minutes. 3) Scrape in vanilla seeds, add the pod, simmer 15 minutes more; top up with 100 ml hot water if needed. 4) Rest 5 minutes off heat, then set the warm pan in the room. Room only: never on skin, no flammable solvents. Reheat once next day with 200 ml water.

Scent: dark café coffee opening into honeyed fig and soft vanilla, dried by black tea, brightened by orange peel — a quiet hotel café, not a sweet shop.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
