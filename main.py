"""Write the 2 AM fridge excuse to /output/entry.txt.

A tiny, dependency-free entry point: create the output directory
if needed, then write the fixed excuse line as UTF-8 text.
"""

import os

# The exact output line; kept as a constant so it is easy to review.
LINE = "Sorry, I warned the snacks about 2 AM. They're in freezer witness protection now."


def main() -> None:
    """Ensure /output exists and write the excuse line to entry.txt."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
