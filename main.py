"""Fresh Start Advice: one line for someone starting over.

The line moves the first step to tonight, where anyone can do it
alone: make tomorrow's first five minutes easy. Shoes ready and
water poured remove the morning friction, and one kind word
waiting turns the first minutes into proof that the new beginning
was already cared for the night before.
"""

import os

ENTRY = (
    "Tonight, make tomorrow's first five minutes easy: shoes "
    "ready, water poured, one kind word waiting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
