#!/usr/bin/env python3
"""Golden Orchard Veil: a kitchen-table perfume recipe.

Writes the recipe text to /output/entry.txt when that directory exists,
otherwise to ./entry.txt beside the working directory.
"""
import os

ENTRY = """Golden Orchard Veil (inspired by J'adore, not the original)
Makes one 10 ml spray; you need cosmetic-grade fragrance oils/accords, pipettes and a glass spray bottle.
Top: bergamot 2 drops, mandarin 1, pear 2, melon 1, peach 1, magnolia 1.
Heart: jasmine 3 drops, lily-of-the-valley 2, tuberose 2, freesia 1, rose 2, orchid 1, plum 1, violet 1.
Base: musk 3 drops, vanilla 2, cedar 1, blackberry 1.
Carrier: 8 ml perfumer's alcohol.
Pour the alcohol into the bottle, add the base drops and swirl, then add the heart drops and swirl again. Add the top drops last, cap, and shake gently for 20 seconds until clear.
Macerate 14 days in a dark cupboard, shaking briefly daily and labelling the date; pear-citrus brightness settles into luminous jasmine over warm vanilla musk.
Patch test first: dab a little inside your elbow, wait 24 hours, and do not use it if skin itches, burns or reddens.
"""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
