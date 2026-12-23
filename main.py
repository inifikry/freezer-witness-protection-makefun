"""Write the 2 AM fridge excuse to /output/entry.txt."""

import os

LINE = "Sorry, I warned the snacks about 2 AM. They're in freezer witness protection now."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
