#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — one-liner entry.

Writes a single dating-app bio, in the robot vacuum's own voice, to
/output/entry.txt. The bio must be 1-160 UTF-8 characters, one line.

The joke: a dating-profile "baggage" list, but every item is something a
robot vacuum actually drags around — a dustbin full of crumbs and the
owner's hair, one sock it ate and cannot account for, and a fear of
stairs (the one thing it can never climb). The turn lands at the end:
"Swipe right if you like a project" — the vacuum presenting itself as a
fixer-upper, flirty and self-deprecating instead of a product pitch.
"""

import os

BIO = (
    "I come with baggage: a dustbin full of crumbs and your hair, "
    "a sock I can't explain, and a fear of stairs. "
    "Swipe right if you like a project."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, so the file holds
    # exactly the one line.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
