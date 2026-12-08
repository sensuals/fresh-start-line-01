"""Fresh Start Advice: one line for someone starting over.

The line moves the first step to tonight, where anyone can do it
alone: tuck a note in a coat pocket with one name to greet
tomorrow. The greeting is planned tonight and carried out
tomorrow, so the new beginning starts with a face in it and
feels less lonely from the first morning.
"""

import os

ENTRY = (
    "Tonight, tuck a note in your coat pocket: one name to greet "
    "tomorrow, so a beginning feels less lonely."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
