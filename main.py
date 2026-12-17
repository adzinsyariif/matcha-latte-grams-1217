import os

RECIPE = """Iced Matcha Latte (1 glass)
4g ceremonial matcha, 60g water, 180g cold milk, 10g honey or sugar syrup, 120g ice.
1. Sift matcha into a bowl, add water, and whisk briskly in a W motion for 20 seconds until smooth and lightly frothy.
2. Stir sweetener into the cold milk.
3. Add ice and milk to a glass, then pour matcha slowly over a spoon so it layers on top. Stir to drink.
Tip: whisk with 75°C (167°F) water, never boiling — hotter water makes matcha bitter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(RECIPE)
print(len(RECIPE), "characters")
