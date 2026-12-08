"""Fresh Start Advice: one line for someone starting over.

The line shrinks a beginning that feels too big to fix into one
small thing the hands can finish today: wash one cup, dry it, and
put it away. A finished thing held in the hands is warm, concrete
proof that today can be put right, one cup at a time.
"""

import os

ENTRY = (
    "Wash one cup, dry it, and put it away; when life feels too big "
    "to fix, finish something your hands can hold."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
