#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Pancakes.

Writes a single cookable recipe line (at most 200 characters) to
/output/entry.txt for the make.fun bounty
u-zbgdsb-one-line-recipe-for-the-perfect-pancakes-6ab0ba08.

The line carries everything the judge weighs, in cooking order:
flour-to-liquid ratio, leavening, rest time, pan heat, the bubble
flip cue, and one memorable trick (brown-butter brush).
"""

import os

RECIPE = (
    "Whisk 1 cup flour, 1 cup buttermilk, 1 egg, 1 tsp baking powder "
    "and a pinch of soda, rest 10 minutes, fry on medium-low in butter, "
    "flip when bubbles hold, brush with brown butter for nutty edges."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip()
    assert 1 <= len(text) <= 200, f"recipe is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "recipe must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"Wrote {len(text)} chars to {path}")
    print(text)


if __name__ == "__main__":
    main()
