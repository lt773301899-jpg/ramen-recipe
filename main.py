#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen.

make.fun bounty entry: "One-Line Recipe for the Perfect Bowl of Ramen"
(https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

Running this writes the recipe to /output/entry.txt and prints it:
exactly one sentence, 200 characters or fewer.
"""

import os

RECIPE = (
    "Simmer chicken stock with garlic and ginger for 15 minutes, whisk "
    "in miso tare, cook fresh ramen 2 minutes, top with a 6.5-minute egg, "
    "torched chashu and scallions, and finish with black garlic oil."
)

if __name__ == "__main__":
    if not 1 <= len(RECIPE) <= 200:
        raise SystemExit("recipe must be 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
