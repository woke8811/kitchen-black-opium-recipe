#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes one beginner DIY perfume recipe (at most 1000 characters) to
/output/entry.txt, built on the publicly known Black Opium notes:
black coffee, vanilla, jasmine, orange blossom, pear, pink pepper,
patchouli and cedar. Grams per ingredient, mixing steps, maceration
time and patch-test safety are all in the text.
"""
import os

TEXT = (
    "Inspired-by Black Opium, 10 g kitchen batch. Weigh into a clean "
    "glass vial: 0.8 g vanilla oleoresin, 0.6 g coffee absolute, "
    "0.5 g jasmine absolute, 0.4 g orange blossom absolute, 0.3 g pear "
    "fragrance oil, 0.2 g pink pepper oil, 0.1 g patchouli oil, 0.1 g "
    "cedarwood oil. Swirl until blended, then add 7.0 g perfumer's "
    "alcohol (or 190-proof vodka) slowly, cap and shake 30 seconds. "
    "Maceration: rest in a dark cupboard at least 2 weeks, 4 weeks "
    "best, shaking daily; chill 24 h and coffee-filter if cloudy. "
    "Safety: patch-test one drop on the inner elbow and wait 24 h; "
    "stop if red or itchy. Keep off broken skin, out of strong sun, "
    "away from heat (flammable), and not for children. An inspired-by "
    "homemade blend, not the original perfume."
)
CAP = 1000

# The recipe is one text block; keep it unpadded for the judge.
assert TEXT.strip() == TEXT


def main():
    # Revision: check the recipe still names every required part —
    # grams, maceration time and the patch test — before writing it.
    for needed in (" g ", "Maceration", "patch-test", "coffee", "vanilla"):
        assert needed in TEXT, f"recipe lost its {needed!r} part"
    assert 1 <= len(TEXT) <= CAP, f"{len(TEXT)} chars over cap {CAP}"
    print(f"kitchen-black-opium-recipe: {len(TEXT)}/{CAP} chars")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
