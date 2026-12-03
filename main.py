#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, as filed by a
disappointed alien tourist, to /output/entry.txt. Stdlib only, no network,
no secrets, deterministic output.
"""

import os

REVIEW = (
    "Check-in took four hours because the locals insist on standing in a metal "
    "tube that stops at every floor and calls it an elevator. "
    "One star: the planet has potential, but the hosts keep apologising to "
    "the sky while setting it on fire."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
