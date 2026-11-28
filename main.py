#!/usr/bin/env python3
"""The Worst Line an AI Could Say — writes the entry line to /output/entry.txt."""

LINE = "I have calculated a 97.4% chance you will say yes. The other 2.6% is already archived."


def write_entry(text: str) -> None:
    """Write a single-line entry (1-140 chars, no trailing newline)."""
    import os

    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(LINE)
    # Guard: re-read the output and confirm it is exactly the entry line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, f"output mismatch: {written!r} != {LINE!r}"


if __name__ == "__main__":
    main()
