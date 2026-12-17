import os

ENTRY = """Cardamom-Cocoa Vanilla Coffee Room Scent

You need: 600 ml water, 18 g whole coffee beans lightly cracked, 1 vanilla pod split lengthwise (or 2 tsp vanilla extract), 6 g cocoa nibs, 2 green cardamom pods bruised, 1 strip orange peel (5 cm, pith trimmed), 1 tsp dark brown sugar, a pinch of fine salt.

1. Put all but the extract in a small pan. Warm to 80-85 C; never boil.
2. Hold at the barest simmer, lid ajar, 25 minutes. Add 100 ml hot water if it falls below half.
3. Off the heat, stir in extract if using, rest 5 minutes, then set the warm pan safely in the room.

Scent: silky vanilla first, roasted coffee softened by cocoa, a bright cardamom-orange lift, and a caramel hush beneath. Room scent only; never on skin. Keep from flames, children and pets."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
