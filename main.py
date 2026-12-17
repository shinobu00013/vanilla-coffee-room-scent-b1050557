import os

ENTRY = """Cardamom-Cocoa Vanilla Coffee Room Scent

You need: 600 ml water, 18 g whole coffee beans lightly cracked, 1 vanilla pod split (or 2 tsp extract), 6 g cocoa nibs, 2 bruised cardamom pods, 1 orange-peel strip (5 cm, pith trimmed), 1 tsp dark brown sugar, a pinch of salt.

1. Put all but extract in a small pan. Warm to 80-85 C; never boil.
2. Barely simmer, lid ajar, 25 minutes; surface trembling, not bubbling. Add 100 ml hot water if below half.
3. Off heat, stir in extract if using, rest 5 minutes, set pan safely in the room. Re-warm once that evening; then discard.

Scent: silky vanilla first, coffee softened by cocoa, a cardamom-orange lift, caramel beneath, like a hotel lounge after dessert. Room only; never on skin. Keep from flames, children, pets."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
