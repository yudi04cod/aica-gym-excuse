#!/usr/bin/env python3
"""Aica Gym Excuse — entry for make.fun's "The Funniest Gym Excuse".

Writes exactly one line — the funniest excuse for skipping the gym
today — to /output/entry.txt. The output is fully deterministic:
the same bytes on every run.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"

# The excuse. One specific, vivid, painfully relatable detail, with the
# payoff landing on the last few words: the "workout" already happened,
# in the supermarket car park, and it counts.
EXCUSE = (
    "Can't make the gym today \u2014 I strained my back carrying "
    "all the groceries in one trip, and I'm not wasting a "
    "personal best on leg day."
)


def main() -> int:
    # Self-check before writing: one line, 1-140 chars, no blank text.
    # The competition gate allows up to 200, but the brief asks for 140.
    if not EXCUSE.strip() or "\n" in EXCUSE or len(EXCUSE) > 140:
        print("entry line fails the one-line / 1-140 char check", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
