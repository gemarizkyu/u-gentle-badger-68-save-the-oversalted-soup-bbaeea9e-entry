#!/usr/bin/env python3
"""Save the Oversalted Soup: write one rescue plan to /output/entry.txt.

The plan is fixed text (no clock, no randomness, no network), so every
run produces byte-identical output for the judge.
"""

PLAN = """1. (0-2 min) Ladle half the broth, about 1.5 L from a 3 L pot, into a freezer box, labelled salty stock; nothing wasted.
2. (2-4) Add 1.2 L hot unsalted water, 2 potatoes and 2 carrots in 1 cm dice, and 1 tsp sugar.
3. (4-14) Simmer 10 minutes until vegetables are tender; taste.
4. (14-17) Stir in 1 tbsp lemon juice or vinegar and 1 tbsp butter or oil. Still salty? Add 250 ml water, simmer 2 minutes. Flat? Stir back broth 2 tbsp at a time.
5. (17-20) Rest, add pepper, herbs, serve with plain bread.
Why it works: halving and diluting the broth truly halves its salt; acid and fat rebalance the flavour.
"""


def main() -> None:
    import os
    import sys

    # Optional explicit output path (used for local verification);
    # the harness run takes no argument and writes /output/entry.txt.
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PLAN)


if __name__ == "__main__":
    main()
