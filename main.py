#!/usr/bin/env python3
"""Write the cat's honest one-line review of its human to /output/entry.txt."""

import os

LINE = "Four stars: warm lap, punctual kibble, but he shouts 'not the keyboard' every time I file my daily report."
# One sentence, one line: the cat files its report by walking the keyboard,
# and the human's only feedback is to shout at the keyboard.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
