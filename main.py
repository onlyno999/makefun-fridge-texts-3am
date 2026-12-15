"""The Fridge Texts at 3AM: one line from the fridge to its owner."""
import os

# Dry, needy, observant: a 3am text, not a joke setup. The chicken
# gossiping to the milk is the kitchen-after-midnight detail.
LINE = (
    "hey. u up? the leftover chicken's been on my second shelf since "
    "tuesday and it's starting to tell the milk things."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
