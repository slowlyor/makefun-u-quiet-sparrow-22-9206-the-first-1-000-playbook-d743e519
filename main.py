#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one line to /output/entry.txt: a concrete, checkable plan for
making $1,000 in the first week with an AI agent. Stdlib only,
deterministic: the same line every run.
"""

import os

ENTRY = (
    "Agent scrapes 200 dentists with zero Google reviews, emails each a "
    "free AI audit; 4 buy the $250 review-fix it builds and delivers = "
    "$1,000 in 7 days. Cost $0. Day 1: pick one niche, send 30 emails."
)


def main() -> None:
    # Gate: one line, 1-900 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 900, "entry length out of gate"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
