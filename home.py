import random

FIRST = ["Aria", "Borin", "Cedric", "Dara", "Elowen", "Fenn", "Garrick", "Hana"]
LAST = ["Stormwind", "Ironfoot", "Nightbloom", "Ashford", "Brightblade", "Mooncrest"]
CLASSES = ["Wizard", "Rogue", "Paladin", "Ranger", "Bard", "Alchemist"]
ITEMS = ["glowing map", "rusty key", "talking raven", "cursed ring", "silver flute"]


def roll(sides=6, dice=1):
    return sum(random.randint(1, sides) for _ in range(dice))


def make_character():
    return {
        "name": f"{random.choice(FIRST)} {random.choice(LAST)}",
        "class": random.choice(CLASSES),
        "item": random.choice(ITEMS),
        "stats": {s: roll(6, 3) for s in ["STR", "DEX", "INT", "CHA"]},
    }


if __name__ == "__main__":
    c = make_character()
    print(f"Name:  {c['name']}")
    print(f"Class: {c['class']}")
    print(f"Item:  {c['item']}")
    print("Stats:", ", ".join(f"{k} {v}" for k, v in c["stats"].items()))
    print("Coin flip:", random.choice(["Heads", "Tails"]))
    print("D20 roll:", roll(20))