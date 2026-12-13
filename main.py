"""One excuse for being late, deadpan and indefensible."""

import os

LINE = (
    "Sorry I'm late — my alarm went off, I negotiated with it, "
    "and somehow we both lost."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
