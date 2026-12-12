#!/usr/bin/env python3
"""Donut Duel entry: one complete donut recipe, written deterministically.

The program writes a fixed recipe (under 1000 characters) to
<output>/entry.txt. Standard library only, no network, no randomness.
MAKEFUN_OUTPUT_DIR stands in for /output outside the grader sandbox.
"""

import os
from pathlib import Path

RECIPE = (
    "Brown-Butter Vanilla-Bean Donuts (makes 12). "
    "Dough: whisk 500g bread flour, 60g sugar, 7g instant yeast, 5g salt; "
    "add 240ml warm milk, 2 eggs, 60g melted brown butter, seeds of 1 vanilla bean; "
    "knead 8 minutes until smooth, cover and rise 1 hour until doubled. "
    "Roll 1.5cm thick, cut 8cm rings, rest 30 minutes on floured parchment. "
    "Fry in 175C neutral oil, 60-75 seconds per side, until deep golden; drain on a rack. "
    "Glaze: whisk 200g icing sugar, 3 tbsp milk, 1 tsp vanilla, pinch of salt; "
    "dip warm donuts, let set 10 minutes. "
    "Crisp edges, pillowy centre, nutty brown-butter and real vanilla in every bite."
)


def main() -> None:
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.chmod(0o755)
    entry_file = out_dir / "entry.txt"
    entry_file.write_text(RECIPE, encoding="utf-8")
    entry_file.chmod(0o644)


if __name__ == "__main__":
    main()
