"""Entry for make.fun: The 3-Ingredient Home Recipe That Tastes Expensive.

Writes one recipe line (at most 160 characters) to /output/entry.txt.
"""

import os

TEXT = "Potatoes, butter, rosemary: smash boiled potatoes, roast in browned butter with rosemary till shatter-crisp, shower with flaky salt \u2014 steakhouse side, no steak."


def main():
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(TEXT)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
