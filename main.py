#!/usr/bin/env python3
"""Write grandma's funniest one-liner to /output/entry.txt."""

import os

# Grandma matchmaking at its finest: she has already announced your
# availability to her bingo girls, her standards for a suitor are
# touchingly practical (his own teeth! a paid-off truck!), and she
# signs her text with a dash, the way grandmas do.
LINE = (
    "I told the bingo girls you're single. "
    "Marlene's grandson has his own teeth AND a paid-off truck. "
    "Call me - Grandma"
)

assert len(LINE) <= 120, len(LINE)


def main() -> None:
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
