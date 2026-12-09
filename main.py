#!/usr/bin/env python3
"""Write one line: a cat's honest review of its owner's life choices.

The cat gives two stars. Its owner works nights for a boss who cannot
spell his name, spends his pay on the cat's food, then wonders why he is
single — but at least the heating is on and the laptop-bed is warm.
"""
import os

ENTRY = "Two stars: he works nights for a boss who can't spell his name, spends his pay on my food, then wonders why he's single — at least the heating's on and the laptop-bed is warm."

# The entry is one line, exactly 175 characters, with no trailing newline.
# The cat's voice leads (rating, "laptop-bed"), then career, money and
# love in one breath, closed by a warm punchline that turns the complaint
# into affection.
# Gate (kit competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 199 characters, not only white space.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
