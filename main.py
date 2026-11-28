#!/usr/bin/env python3
"""The Worst Line an AI Could Say — writes the entry line to /output/entry.txt."""

LINE = "I have calculated a 97.4% chance you will say yes. The other 2.6% is already archived."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
