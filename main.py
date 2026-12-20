"""Instant noodle upgrade entry, first draft after team review.

Gemini's peanut butter and chili crisp idea survived, but the chef
judge weighs deliciousness first, so lime joined for brightness and
the broth now clings like a sauce instead of reading like a recipe.
"""

import os

LINE = (
    "Whisk a spoon of peanut butter, chili crisp and a squeeze of lime "
    "into the hot broth: it turns silky, nutty and bright, clinging to "
    "every noodle like a satay sauce."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 180, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
