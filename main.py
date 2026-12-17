#!/usr/bin/env python3
"""Midnight Pantry Rescue: writes one recipe card to entry.txt."""
import os

TEXT = (
    "2 A.M. CHILLI-TUNA SPAGHETTI, LEMON CRUMB CRUNCH\n"
    "Serves 1, 12 min, one pot + one pan, no shop trip\n"
    "Ingredients: 90 g spaghetti; 145 g tin tuna in oil; 2 garlic cloves, "
    "sliced; 1/2 tsp chilli flakes + extra to finish; 1 tbsp olive oil; "
    "80 g frozen peas; 25 g breadcrumbs (or stale bread, torn); "
    "1 tsp lemon juice or vinegar; 1/4 tsp salt; pepper.\n"
    "1. Boil spaghetti in salted water 8 min, just shy of done. Save "
    "150 ml pasta water.\n"
    "2. Meanwhile, medium-low pan: olive oil + 1 tbsp tuna oil. "
    "Crumbs in, stir 2-3 min to deep gold; set aside.\n"
    "3. Same pan: garlic + chilli 90 sec, pale gold, never brown. "
    "Peas straight from freezer, 2 min.\n"
    "4. Pasta in + 100 ml pasta water; toss 1 min on medium until glossy.\n"
    "5. Off heat: flake tuna in big chunks, lemon, salt, pepper. "
    "Toss once; shower crumbs + extra chilli over.\n"
    "Pro tip: Tuna off heat stays silky; crumbs last stay crunchy - "
    "glossy, fiery, crisp in every bite.\n"
)


def main() -> None:
    assert 600 <= len(TEXT) <= 950, len(TEXT)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
