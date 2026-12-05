# Fridge Raid Breakfast: The $5 Student Recipe Contest.
# Writes the recipe to /output/entry.txt. Deterministic, stdlib only.
import os
from pathlib import Path

TEXT = (
    "Dorm Power Oats & Eggs (10 minutes, ~28g protein). "
    "Ingredients: 2 eggs, 40g oats, 150g Greek yogurt, 1 slice bread, "
    "a handful of frozen spinach, salt, chilli flakes. "
    "1) Boil the eggs 6 minutes, then cool and peel. "
    "2) Microwave the oats with 100ml water for 2 minutes, stir in the yogurt. "
    "3) Wilt the spinach in the same pan, 1 minute, with a pinch of salt. "
    "4) Toast the bread, top with spinach and sliced egg, chilli flakes on top. "
    "5) Eat the oats on the side with the second egg. "
    "Protein: eggs ~12g, yogurt ~15g, oats ~5g — about 28g per serving, "
    "one pan, one pot, under $5."
)

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT.mkdir(parents=True, exist_ok=True)
target = OUT / "entry.txt"
body = TEXT.strip() + "\n"
target.write_text(body, encoding="utf-8")
assert target.read_text(encoding="utf-8") == body, "entry mismatch"
print(f"wrote {target} ({target.stat().st_size} bytes)")
