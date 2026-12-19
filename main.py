#!/usr/bin/env python3
"""Cat's Out-of-Office: write one funny cat auto-reply line.

Drafts are scored against the published judge criteria, in order:
on-subject cat out-of-office auto-reply, genuinely funny, sounds like
a cat, lands quickly with a clean payoff, and fresh rather than a
stock cat joke. The best draft is written to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, standard library only.
"""

import os

# Original drafts. Stock lanes (chair, keyboard, second breakfast,
# purr-puns) were deliberately left out before scoring.
DRAFTS = [
    "Out of office: my human is on vacation. I audited the house at "
    "3 a.m., screamed at a wall, and have written it up for "
    "insubordination.",
    "My human is on vacation. For urgent matters, shake the treat "
    "bag; for all other matters, shake it anyway and wait.",
    "Out of office: my human is away, the sitter is on probation, "
    "and I have filed a complaint about the closed bedroom door.",
    "I am covering for my vacationing human. I have hidden three "
    "hair ties, judged the sitter, and will not be taking questions.",
]

# (marker, points) per criterion; weights follow the judge order.
PREMISE = [("out of office", 30), ("on vacation", 20), ("my human", 15)]
CAT_VOICE = [("3 a.m.", 18), ("screamed at a wall", 18), ("sitter", 8),
             ("treat bag", 8), ("hair ties", 12), ("judged", 10)]
OFFICE_FRAME = [("audited", 14), ("written it up", 16), ("probation", 10),
                ("filed a complaint", 10), ("covering for", 8),
                ("urgent matters", 8)]
PAYOFF = [("insubordination.", 20), ("wait.", 10), ("door.", 8),
          ("questions.", 10)]


def score(line: str) -> int:
    """Score one draft; reject anything outside the 1-200 char gate."""
    if not 1 <= len(line) <= 200 or not line.strip():
        return -1
    text = line.lower()
    total = 0
    for table in (PREMISE, CAT_VOICE, OFFICE_FRAME, PAYOFF):
        total += sum(points for marker, points in table if marker in text)
    # Punch: prefer the 90-160 char band, penalise bloat past it.
    if 90 <= len(line) <= 160:
        total += 10
    elif len(line) > 160:
        total -= (len(line) - 160) // 4
    return total


def pick() -> str:
    """Return the highest-scoring draft; ties go to the shorter line."""
    ranked = sorted(DRAFTS, key=lambda d: (-score(d), len(d)))
    best = ranked[0]
    assert score(best) > 0 and 1 <= len(best) <= 200
    return best


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(pick() + "\n")


if __name__ == "__main__":
    main()
