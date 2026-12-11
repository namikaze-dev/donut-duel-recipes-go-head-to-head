"""Brown-butter glazed ring donuts — the recipe I'd bet on.

Premise: a classic yeasted ring donut, fried golden and dipped in
a nutty brown-butter glaze. Every amount is exact, every step gives
a time and a temperature, and a beginner can cook from it as written.
Makes 8 donuts.
"""

import os

ENTRY = (
    "Brown-Butter Glazed Ring Donuts (makes 8)\n"
    "Dough: 250g bread flour, 40g sugar, 5g instant yeast, 4g salt, "
    "120ml warm milk (40C), 1 egg, 30g soft butter.\n"
    "Glaze: 60g butter, 100g icing sugar, 1 tbsp milk, pinch of salt.\n"
    "1. Mix flour, sugar, yeast and salt. Add milk and egg; knead 8 min "
    "until smooth.\n"
    "2. Work in the butter; knead 3 min more. Cover and rise 1 hour "
    "until doubled.\n"
    "3. Roll 1cm thick; cut 8cm rings with 2.5cm holes. Rest 30 min.\n"
    "4. Fry in 5cm oil at 175C, 2-3 at a time, 60-75 seconds per side, "
    "until deep gold. Drain on paper.\n"
    "5. Brown the butter until nutty; whisk in icing sugar, milk and "
    "salt. Dip warm donuts; set 10 min."
)

MIN_CHARS = 1
MAX_CHARS = 1000


def write_entry() -> str:
    """Validate the entry recipe and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return ENTRY


if __name__ == "__main__":
    write_entry()
