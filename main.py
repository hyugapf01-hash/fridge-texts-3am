#!/usr/bin/env python3
"""Write the fridge's 3am text message to /output/entry.txt."""

import os

ENTRY = "it's 3am. you've opened me four times hoping for new food — I admire the optimism, but I'm a fridge, not a plot twist."


def main() -> None:
    # Competition gate: 1-160 characters, a single line with no newline.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert ENTRY.strip()
    print(f"fridge text: {len(ENTRY)} characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
