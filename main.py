#!/usr/bin/env python3
"""Round 5 entry for "What Your Phone Battery Really Thinks of You Wins".

The brief asks for one line of 25 words or fewer, spoken by a phone
battery at its last 3%, summing up the choices that led there. The
judge rewards the funniest line first, then sharp everyday
relatability, then punchy economy. Round 4 taught the winning shape:
a specific ordinary failure, the battery as the injured party who
paid for it, and a short verdict landing last. That shape is kept;
every detail is fresh. Sunset, directions, unsent drafts, the
bookshelf, charger and fridge angles are all abandoned.

Three original candidates drafted in-session:

1. "I'm at 3% because you rehearsed 'five minutes away' in the
   shower, then sent it from bed, still wet."
   CHOSEN. One recognisable lie, rehearsed like a performance and
   then delivered from the one place that proves it false. The
   battery is the witness who carried the lie, and the two-word
   verdict "still wet" lands last without explaining the joke:
   the owner did not even stay up after the shower. At 19 words
   it is the tightest of the three, and no other entry is likely
   to be standing in that shower.

2. "I'm at 3% because you pitched the tent without instructions,
   slept in the puddle it collected, then used me to watch a
   stranger stay dry."
   REJECTED. The puddle is a strong image and "dry" is a clean
   one-word verdict, but the stranger-who-got-it-right ending is
   round 4's bookshelf shape wearing a tent, and at exactly 25
   words it has no economy to spare.

3. "I'm at 3% because you ignored three reminders, missed your
   sister's recital, then used me to applaud a stranger's
   daughter instead."
   REJECTED. Specific and surprising, but it reads sadder than it
   is funny, the reminders opening is generic, and "instead"
   points at the swap rather than delivering a verdict on the
   owner.

The program is deterministic and uses only the standard library. It
prints the chosen line and writes it, with a trailing newline, to
entry.txt in MAKEFUN_OUTPUT_DIR when that variable is set, otherwise
in the current directory.
"""

import hashlib
import os
import sys

# The chosen line, assembled from its three beats so the order of
# the joke is explicit: the charge, the rehearsed lie, the verdict.
CHARGE = "I'm at 3% because you"
LIE = "rehearsed 'five minutes away' in the shower,"
VERDICT = "then sent it from bed, still wet."

MAX_WORDS = 25

# Angles already spent in earlier rounds or worn smooth by the field.
SPENT_ANGLES = ("sunset", "directions", "draft", "bookshelf",
                "charger", "fridge")


def build_line():
    """Join the three beats into the single entry line."""
    return " ".join((CHARGE, LIE, VERDICT))


def check(line):
    """Raise ValueError unless the line satisfies the brief."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief allows {MAX_WORDS}")
    if not line.startswith("I'm at 3% because you "):
        raise ValueError("entry must open in the battery's voice at 3%")
    if line.count("3%") != 1:
        raise ValueError("the charge is stated exactly once")
    if not line.endswith("still wet."):
        raise ValueError("the verdict must land last")
    lowered = line.lower()
    for angle in SPENT_ANGLES:
        if angle in lowered:
            raise ValueError(f"entry reuses a spent angle: {angle}")
    # The beats must arrive in joke order: rehearsal, shower, bed,
    # then the verdict. Any other order spoils the lie.
    beats = ("rehearsed 'five minutes away'", "in the shower,",
             "sent it from bed,", "still wet.")
    positions = [line.index(beat) for beat in beats]
    if positions != sorted(positions):
        raise ValueError("entry beats are out of order")
    if len(words) != 19:
        raise ValueError(f"entry shape drifted: {len(words)} words, expected 19")
    return len(words)


def main():
    line = build_line()
    word_count = check(line)
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload.encode("utf-8"):
        raise ValueError("read-back does not match the entry")
    digest = hashlib.sha256(written).hexdigest()
    if len(digest) != 64:
        raise ValueError("entry digest is malformed")
    sys.stdout.write(payload)
    print(f"({word_count} words)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
