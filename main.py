"""make.fun entry: Funniest CAPTCHA One-Liner.

Writes a single 115-character joke to /output/entry.txt.
"""

import os

SETUP = "I’m not a robot — I just click every traffic light like it’s a memory test"
PUNCH = "and still fail the one with the bicycle."

LINE = SETUP + " " + PUNCH

assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
