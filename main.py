#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes one excuse line (at most 160 characters) to /output/entry.txt:
a GPS detour, a mother's breakfast, and an unscheduled life review.
"""

import os

LINE = (
    "Sorry I'm late — my GPS rerouted me to Mom's house, and she made "
    "me eat breakfast while explaining my life choices."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
