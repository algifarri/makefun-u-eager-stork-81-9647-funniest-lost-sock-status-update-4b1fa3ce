#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — make.fun bounty entry.

Writes one status update (<=120 characters) in the voice of a lost sock
to /output/entry.txt. Deterministic, stdlib-only, no network, no input.
"""
# SPDX-License-Identifier: MIT

import os

ENTRY = (
    "Day 12 behind the dryer. My partner remarried a dish towel. "
    "I found a coin, a fry, and peace. Don't come looking."
)


def main() -> None:
    # Gate mirrors the bounty scorer: UTF-8 text of 1 to 120 characters,
    # not only white space. The punchline lands in the last few words.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
