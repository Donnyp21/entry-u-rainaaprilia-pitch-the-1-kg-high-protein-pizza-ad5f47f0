"""Pitch the 1 kg High-Protein Pizza: one short pitch for the 1 kg
high-protein pizza recipe. 1-600 characters.

REVISION (v1 -> v2): "blistered, cheesy and properly filling" told
the reader the pizza was good without showing it. v2 keeps the
same protein numbers and method but sells the eating with one
concrete image — the cheese pulling in strings — so the craving
lands on a detail a cook can picture, not an adjective.
"""

import os

LINE = (
    "A whole kilo of pizza with 120g of protein: Greek-yogurt dough, "
    "300g shredded chicken, 200g low-fat mozzarella and tomato sauce, "
    "baked at 220C for 18 minutes in a home oven. It comes out "
    "blistered, the cheese pulling in strings, properly filling - a "
    "full pizza you can finish and still hit your macros, no sad diet "
    "slice, no compromise."
)

assert 1 <= len(LINE) <= 600, len(LINE)
assert "\n" not in LINE.strip()

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(f"wrote entry ({len(LINE)} chars)")
