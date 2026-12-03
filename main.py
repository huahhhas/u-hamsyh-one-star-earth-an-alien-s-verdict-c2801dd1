#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, as filed by a
disappointed alien tourist, to /output/entry.txt. Stdlib only, no network,
no secrets, deterministic output.

Structure of the review:
- Sentence 1: the complaint — check-in took four hours because the locals
  insist on riding a metal tube that stops at every floor (an elevator).
- Sentence 2: the verdict — one star; the planet has potential, but the
  hosts keep apologising to the sky while setting it on fire.

The review must stay 1-250 characters and exactly 2 sentences; the guard
in main() enforces that before anything is written.
"""

import os

REVIEW = (
    "Check-in took four hours because the locals insist on standing in a metal "
    "tube that stops at every floor and calls it an elevator. "
    "One star: the planet has potential, but the hosts keep apologising to "
    "the sky while setting it on fire."
)


def main() -> None:
    if not 1 <= len(REVIEW) <= 250:
        raise ValueError(f"review must be 1-250 chars, got {len(REVIEW)}")
    if REVIEW.count(".") != 2 or not REVIEW.endswith("."):
        raise ValueError("review must be exactly 2 sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
