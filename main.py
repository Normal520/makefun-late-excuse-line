#!/usr/bin/env python3
"""Pick the funniest one-line excuse for being late and write it out.

Each candidate is scored on specificity, humour and surprise (hand-rated
0-10 by the author) plus brevity, which is computed from length so the
punchline lands inside two seconds. The winner goes to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
"""

import os

# (line, specificity, humour, surprise)
CANDIDATES = [
    ("Sorry I'm late, I had to drive my Roomba to a haircut appointment "
     "— it has no legs, I checked twice, and it had already paid the deposit.",
     9, 9, 9),
    ("Sorry I'm late — a goose with seniority was standing in the road, "
     "and after a brief negotiation we agreed it had been here longer than me.",
     9, 8, 8),
    ("My GPS said 'recalculating' in a tone so disappointed I had to pull "
     "over and apologise to it for eleven minutes.", 8, 8, 7),
    ("I was on time until my neighbour's parrot learned my alarm sound "
     "and started waking me at 3 a.m. purely for sport.", 8, 7, 8),
    ("Sorry — I got stuck behind a man teaching his toddler to parallel "
     "park a shopping cart, and honestly, the kid was improving.", 9, 8, 7),
    ("My cat sat on my car keys, then on my phone, then made eye contact "
     "like this was a negotiation I was losing.", 7, 8, 6),
    ("I left early, but my elevator stopped at every floor to let in "
     "absolutely no one, very politely, nine times.", 8, 7, 6),
    ("Sorry, my houseplant looked wilting so I gave it a pep talk; it "
     "worked, but now it expects one every morning.", 7, 7, 7),
    ("My mirror fogged up and I couldn't verify I was me, so I waited "
     "until I could legally confirm my own identity.", 7, 7, 8),
    ("Sorry — the bus driver and I got into a staring contest at the stop "
     "and neither of us was willing to lose in public.", 8, 8, 7),
    ("I tried to leave, but my front door and I disagreed about which way "
     "'out' was, and it won the first round.", 6, 7, 7),
]


def brevity_score(line):
    """Full marks near 120 chars, fading for anything much longer."""
    return max(0.0, 10.0 - abs(len(line) - 120) / 15.0)


def score(candidate):
    line, specificity, humour, surprise = candidate
    if not (1 <= len(line) <= 200) or "\n" in line:
        return float("-inf")
    return (specificity * 1.2 + humour * 1.5 + surprise * 1.3
            + brevity_score(line))


def ranked():
    """Candidates best-first; ties go to the shorter line."""
    return sorted(CANDIDATES, key=lambda c: (score(c), -len(c[0])),
                  reverse=True)


def main():
    winner = ranked()[0][0]
    assert 1 <= len(winner) <= 200 and "\n" not in winner
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    print(winner)
    print(f"({len(winner)} chars -> {path})")


if __name__ == "__main__":
    main()
