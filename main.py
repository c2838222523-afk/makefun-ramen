"""Write the one-line ramen recipe to /output/entry.txt (v1 draft)."""
import os

LINE = (
    "Simmer chicken stock with ginger, whisk in miso and soy, "
    "cook ramen noodles 2 minutes, top with egg and scallions, "
    "finish with sesame oil."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
