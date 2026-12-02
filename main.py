#!/usr/bin/env python3
"""Write the selected banana cake recipe to the make.fun output file."""

import os
from pathlib import Path

RECIPE = """One-Pound Banana Cake
Ingredients: flour 1 lb (454 g); butter 1 lb (454 g), soft; sugar 1 lb (454 g); eggs 1 lb (454 g, about 9), room temperature; very ripe bananas 1 lb (454 g peeled), mashed.
Method: Heat oven to 350°F/175°C. Grease two 9×5-inch loaf pans. Beat butter and sugar 4 minutes until pale. Beat in eggs one by one. Fold in flour in 3 additions, then banana. Divide, smooth tops. Bake 55–65 minutes, until deep golden, springy, and a skewer comes out clean. Cool 15 minutes, turn out.
Variations: 1) Brown-butter walnut: brown the butter, cool slightly, add chopped walnuts. 2) Rum-raisin spice: soak raisins in rum and add cinnamon.
Tips: Moist crumb: use black-spotted bananas and do not overbake. Even rise: add eggs slowly so the batter stays fluffy. Banana flavour: mash with a fork, leaving small lumps."""


def main() -> None:
    if not RECIPE.strip():
        raise ValueError("recipe must not be blank")
    if len(RECIPE) > 1000:
        raise ValueError(f"recipe is {len(RECIPE)} characters, limit is 1000")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
