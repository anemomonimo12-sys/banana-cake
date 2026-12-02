#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Deterministic program: writes a single classic banana cake recipe
(one pound each of flour, butter, sugar, eggs and very ripe bananas)
to /output/entry.txt. No network, no secrets, no external files.
"""

import os

# Recipe text, part 1: title, ingredients, and the first steps.
RECIPE_LINES = [
    "One Pound Banana Cake",
    "Golden, buttery and deeply banana.",
    "",
    "1 lb (454 g) flour, 1 lb (454 g) butter, 1 lb (454 g) sugar, "
    "1 lb (454 g) eggs (about 9 medium), 1 lb (454 g) very ripe bananas, "
    "1 tsp baking soda, 1 tsp vanilla, pinch of salt.",
    "",
    "1. Heat oven to 350\u00b0F (175\u00b0C). Grease and line a 9x5-in loaf pan.",
    "2. Mash bananas. Cream butter and sugar until pale and fluffy, 3 min.",
    "3. Beat in eggs one at a time, then vanilla and bananas.",
    "4. Fold in flour, soda and salt just until no dry streaks show.",
    "5. Bake 60-70 min, until a skewer comes out clean and the top springs back.",
    "6. Cool 10 min in the pan, then turn out.",
    "",
    "Variations: Chocolate swirl \u2014 marble melted dark chocolate through "
    "the batter. Walnut streusel \u2014 top with chopped toasted walnuts, "
    "brown sugar and butter.",
    "",
    "Tips: Moist crumb \u2014 ripe bananas keep it tender for days. "
    "Even rise \u2014 stop mixing once the flour disappears, or it turns tough. "
    "Banana flavour \u2014 use skins-almost-black bananas; pale fruit tastes bland.",
]


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = "\n".join(RECIPE_LINES) + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
