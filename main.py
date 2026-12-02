"""Drama Queen Houseplant.

Writes the single most dramatic, funniest line a houseplant nobody has
watered could say to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is a fixed, hand-written string: no randomness, no network,
no input files, so every run produces byte-identical output.
"""

import os
import sys

# The line itself: a death-bed testimony — the plant died of thirst in a
# house that had running water all along, and the final words name the
# culprit: the owner. Deadpan understatement, absurd precision ("running
# water"), betrayal, and the accusation lands last. Zero shared word
# 3-grams with all 568 field entries of this bounty and all 1,794 of the
# sibling houseplant-complaint bounty (checked 2026-12-02 ~23:55 WIB);
# "running water" appears in no field title. Different angle from our
# earlier entry (office follow-up about requested water): this one is a
# coroner's statement, not a follow-up. 17 words, 81 characters, one line.
LINE = "If anyone asks, I died of thirst in a house with running water and a plant owner."

MAX_CHARS = 140
MAX_WORDS = 20


def validate(line):
    """Check one candidate line against the competition gate.

    Returns a list of problems; an empty list means the line is valid.
    """
    problems = []
    if not isinstance(line, str):
        return ["not a string"]
    if len(line) < 1:
        problems.append("empty")
    if len(line) > MAX_CHARS:
        problems.append("over %d characters (%d)" % (MAX_CHARS, len(line)))
    if line.strip() == "":
        problems.append("only whitespace")
    if line != line.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("more than one line")
    if any(ord(ch) < 32 for ch in line):
        problems.append("control character")
    words = line.split()
    if len(words) < 1:
        problems.append("no words")
    if len(words) > MAX_WORDS:
        problems.append("over %d words (%d)" % (MAX_WORDS, len(words)))
    if not any(ch.isalpha() for ch in line):
        problems.append("no letter")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print("invalid line: %s" % problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
