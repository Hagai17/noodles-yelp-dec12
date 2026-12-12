#!/usr/bin/env python3
"""Write a one-line Yelp review from a pack of instant noodles."""

import os

LINE = (
    "★★☆☆☆ Reviewing the human at 2:17 a.m.: menu is me again, "
    "third packet this week, served in Monday's mug, bed's right "
    "there — and I keep showing up like I work here."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
