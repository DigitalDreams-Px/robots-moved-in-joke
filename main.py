#!/usr/bin/env python3
"""Writes one single-line joke about robots taking over everyday life."""

import os

# The joke: the vacuum hasn't just taken over the cleaning — it has
# taken over the house itself, and the human is now the guest.
# Revised punchline: the robot's nap schedule outranks the owner's.
JOKE = (
    "My robot vacuum now schedules the cleaning around its naps "
    "\u2014 apparently I'm just a guest in its house."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
