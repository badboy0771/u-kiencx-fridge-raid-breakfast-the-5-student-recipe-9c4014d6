#!/usr/bin/env python3
"""Fridge Raid Breakfast entry.

Builds one 10-minute, high-protein student breakfast recipe and writes it
to /output/entry.txt. Pure standard library, no inputs, deterministic output.
"""

import os

# --- the dish ----------------------------------------------------------------
# Hook: smoky paprika + a cool yogurt dollop on a crisp oat-and-veg hash.
# Everything comes from a basic student fridge; the whole cook is one pan.

TITLE = "The Red-Eye Oat Hash"

TAGLINE = (
    "Smoky paprika oat hash with crisp edges, two runny eggs and a cool "
    "yogurt dollop \u2014 brunch energy in 10 minutes, one pan."
)

INGREDIENTS = [
    "40 g rolled oats (about 1/2 cup)",
    "2 eggs",
    "100 g frozen mixed veg (about 1 cup)",
    "100 g Greek yogurt (about 5 tbsp)",
    "20 g grated cheddar (about 2 tbsp)",
    "1 tsp smoked paprika",
    "1 tbsp oil, salt, pepper, hot sauce",
]

METHOD = [
    "Heat the oil in a pan over medium-high. Add the frozen veg and oats; "
    "cook 3 minutes, stirring, until the veg thaws and the oats start to crisp.",
    "Stir in the paprika, salt and pepper plus 2 tbsp water. Press the mix "
    "flat and leave it 2 minutes to form a golden crust.",
    "Make two wells, crack an egg into each, scatter the cheddar on top, "
    "cover and cook 2\u20133 minutes until the whites set.",
    "Slide onto a plate, dollop the yogurt on top and finish with hot sauce.",
]

# Protein per serving, counted honestly from the ingredients above.
PROTEIN = {"eggs": 12, "yogurt": 10, "oats": 5, "cheddar": 5}


def build_recipe() -> str:
    """Assemble the recipe text in the order a student cooks it."""
    parts = [TITLE, "", TAGLINE, "", "Ingredients (1 serving):"]
    parts += ["- " + item for item in INGREDIENTS]
    parts += ["", "Steps:"]
    parts += [f"{i}. {step}" for i, step in enumerate(METHOD, start=1)]
    breakdown = ", ".join(f"{k} ~{v} g" for k, v in PROTEIN.items())
    total = sum(PROTEIN.values())
    parts += [
        "",
        f"Protein: about {total} g per serving ({breakdown}). "
        "One pan, 10 minutes, done.",
    ]
    return "\n".join(parts) + "\n"


def main() -> None:
    text = build_recipe()
    # The gate accepts 1-1000 UTF-8 characters; refuse to emit an invalid entry.
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise SystemExit(f"recipe is {len(text)} chars, outside 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
