"""Writes the forgotten-birthday excuse entry."""

import os

EXCUSE = (
    "I did not forget your birthday; I remembered it 364 days early, "
    "bought the card, hid it somewhere safe, and have spent today "
    "heroically failing to remember where 'safe' is."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
