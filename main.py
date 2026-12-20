#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Forgetting a Birthday.

Writes exactly one line (1-200 characters) to /output/entry.txt, per the
kit spec. Seven candidates were drafted and scored in NOTES.md against the
judge criteria: on-subject, funny, human, original, overall strength.

The winner remembers at useless moments (shower, traffic, 3 a.m.), then
rehearses the text so well the brain files it as sent -- a fresh mechanism
instead of the generic reminder excuse.
"""

import os
import sys

MAX_CHARS = 200

# (line, scores for criteria 1..5: on-subject, funny, human, original, overall)
CANDIDATES = [
    ("I remembered your birthday in the shower, in traffic, and at 3 a.m., "
     "then rehearsed the text so well my brain filed it as sent.",
     (5, 5, 5, 5, 5)),
    ("I remembered at 11:58 p.m., then spent two minutes worrying 'happy "
     "birthday' looked rushed, so midnight made the decision for me.",
     (5, 4, 4, 4, 4)),
    ("I remembered three times, each time with wet hands, and by the time "
     "I found a towel you had officially aged another year.",
     (5, 4, 4, 4, 4)),
    ("I bought your present months ago and hid it so well that now we are "
     "both getting a surprise, eventually.",
     (4, 4, 4, 3, 3)),
    ("I was so determined not to send a lazy 'HBD' that I wrote the perfect "
     "message, admired it, and forgot to press send.",
     (5, 4, 4, 3, 4)),
    ("Your card is still in my bag, which means I have been carrying your "
     "birthday around all week like emotional luggage.",
     (4, 3, 4, 4, 3)),
    ("I remembered, panicked, bought a cake for the wrong day, and now I "
     "am committed to calling this your birthday week.",
     (5, 3, 4, 3, 3)),
]

# Refinement of the winning idea: an earlier draft ended "...my brain
# marked it as done", which is vaguer; "filed it as sent" names the exact
# false record the brain kept, and putting "sent" last lands the punchline
# on the final word. The shower/traffic/3 a.m. triple was kept because each
# moment is one where texting is impossible, which makes the excuse human.
FINAL_LINE = CANDIDATES[0][0]
assert len(FINAL_LINE) == 127, len(FINAL_LINE)


def validate(line):
    """Return rule violations; empty means the line passes the gate."""
    problems = []
    if not 1 <= len(line) <= MAX_CHARS:
        problems.append("length %d outside 1-%d" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        problems.append("must be a single line")
    if not line.strip():
        problems.append("must not be only whitespace")
    return problems


def pick_winner(candidates):
    """Highest total score wins; ties break toward the shorter line."""
    return max(candidates, key=lambda c: (sum(c[1]), -len(c[0])))[0]


def main():
    for line, scores in CANDIDATES:
        problems = validate(line)
        status = "OK" if not problems else "; ".join(problems)
        print("%3d chars score %2d/25 [%s] %s"
              % (len(line), sum(scores), status, line))
    winner = pick_winner(CANDIDATES)
    assert winner == FINAL_LINE, "scoring must select the final line"
    problems = validate(FINAL_LINE)
    if problems:
        print("FINAL LINE INVALID: " + "; ".join(problems), file=sys.stderr)
        return 1
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(FINAL_LINE + "\n")
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(FINAL_LINE + "\n")
    print("\nFinal (%d chars) -> %s" % (len(FINAL_LINE), out_path))
    print(FINAL_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
