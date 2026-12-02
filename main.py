#!/usr/bin/env python3
"""Drama Queen Houseplant: the entry program.

The job is small on purpose. A houseplant that nobody has watered gets
exactly one line to say about it, and this program's only job is to put
that line, byte for byte, into the file the grader reads:
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` when the
variable is unset).

Nothing here is random, nothing touches the network, and nothing is read
from outside the repository, so two runs in a row write identical bytes.
Before writing, the line is measured against the competition's gate
(UTF-8 text, 1 to 140 characters, a single line, at least one letter)
and the run refuses to write anything if it ever stops fitting.
"""

import os
import sys

# The plant's line, in its own voice. A death-bed testimony: it died of
# thirst in a house that had running water all along, and the last words
# name the culprit. The neglect is the whole joke — the water was right
# there, and so was the owner. Deadpan, no pleading, accusation last.
#
# Chosen after a shingle check against the full field (568 entries here,
# plus 1,794 in the sibling houseplant-complaint bounty): no shared word
# 3-gram with any of them, and a different angle from our earlier entry
# there, which was an office follow-up about requested water. This one
# is a coroner's statement, not a follow-up.
LINE = "If anyone asks, I died of thirst in a house with running water and a plant owner."

# The gate, from the kit's RULES.txt: 1 to 140 characters. The judge's
# brief wants one tight line, so we also hold it to 20 words or fewer.
CHAR_LIMIT = 140
WORD_LIMIT = 20


def faults(text):
    """List every way `text` breaks the gate (empty means it passes)."""
    found = []
    if not text:
        found.append("line is empty")
    if len(text) > CHAR_LIMIT:
        found.append("line is %d characters, over the %d limit" % (len(text), CHAR_LIMIT))
    stripped = text.strip()
    if not stripped:
        found.append("line is only whitespace")
    if text != stripped:
        found.append("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("line spans more than one line")
    if any(ord(c) < 32 for c in text):
        found.append("line holds a control character")
    words = text.split()
    if not words:
        found.append("line holds no words")
    elif len(words) > WORD_LIMIT:
        found.append("line holds %d words, over the %d limit" % (len(words), WORD_LIMIT))
    if not any(c.isalpha() for c in text):
        found.append("line holds no letter")
    return found


def run():
    """Validate the line, then write it with no trailing newline."""
    bad = faults(LINE)
    if bad:
        for fault in bad:
            print("refusing to write entry.txt: %s" % fault, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="") as out:
        out.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(run())
