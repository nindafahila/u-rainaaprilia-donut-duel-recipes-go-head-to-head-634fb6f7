"""Brown-Butter Vanilla-Bean Donuts entry writer for the make.fun
Donut Duel bounty.

Writes the complete recipe to ``entry.txt`` inside the output directory
given by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).

Deterministic: stdlib only, no network, no randomness, no clock.
Every run writes exactly the same bytes.

Run it with: MAKEFUN_OUTPUT_DIR=<dir> python3 main.py
"""

import os
from pathlib import Path

# The recipe text. The em-dash is written as \u2014 so the source stays
# plain ASCII; the output file itself contains the real em-dash character.
# The text ends at "centre raw." with no trailing newline.
RECIPE = (
    "Brown-Butter Vanilla-Bean Donuts \u2014 makes 12\n"
    "\n"
    "INGREDIENTS\n"
    "500 g bread flour, 7 g instant yeast, 60 g sugar, 8 g salt, "
    "2 eggs, 200 ml warm milk (35-38 C), 60 g brown butter, "
    "1 tsp vanilla extract, oil for frying.\n"
    "\n"
    "METHOD\n"
    "1. Brown the butter: melt 60 g butter on medium heat 3-4 min "
    "until amber and nutty; cool 5 min.\n"
    "2. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; "
    "knead 8 min until smooth.\n"
    "3. Add brown butter gradually; knead 10 min until silky and "
    "stretchy (windowpane test).\n"
    "4. Cover; proof 60 min at 26-28 C until doubled in size.\n"
    "5. Roll 1.5 cm thick; cut 8 cm rings; proof 30 min until puffy.\n"
    "6. Fry at 175-180 C, 60 sec per side, until deep golden. "
    "Drain on a rack.\n"
    "\n"
    "GLAZE\n"
    "Vanilla-bean glaze: 150 g icing sugar + 3 tbsp milk + seeds of "
    "1 vanilla pod; whisk smooth, dip warm donuts, set 10 min.\n"
    "\n"
    "TIP\n"
    "- Not greasy: hold oil at 175-180 C; cooler oil soaks in, hotter "
    "burns the outside and leaves the centre raw."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
