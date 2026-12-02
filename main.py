import os

RECIPE = """1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 9), very ripe black-skinned bananas.
Heat oven to 170 C (340 F). Grease and line a 9 inch round tin.
Beat butter and sugar 4 minutes until pale and fluffy. Add eggs one at a time, then stir in mashed banana and 1 tsp vanilla.
Fold in flour and 1 tsp baking powder in two batches, until no dry streaks show.
Pour into the tin, bake 55 to 65 minutes until a skewer comes out clean and the top springs back.
Cool 10 minutes in the tin, then turn out. Slice warm: golden crust, soft buttery crumb, deep banana aroma.
VARIATIONS: 1) Fold in 100 g dark chocolate chips and cinnamon. 2) Swap half the sugar for brown sugar, top with sliced banana and honey.
TIPS: 1) Moist crumb: use black-skinned bananas, they hold the most juice. 2) Even rise: room-temperature butter and eggs, and do not open the oven before 45 minutes. 3) Banana flavour: mash half the bananas, dice the rest, so banana pockets survive the bake."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
