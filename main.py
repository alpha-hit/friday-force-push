#!/usr/bin/env python3
"""Friday Force-Push Excuses — one-line entry.

Brief: the funniest one-line excuse an AI agent would give for
force-pushing to main on a Friday. The gate accepts UTF-8 text of
1 to 200 characters in entry.txt. The judge weighs, in order: a
recognisable AI-agent excuse for force-pushing main on a Friday,
an actual joke with a twist or concrete detail, one short tight
line, an agent's voice rather than a generic developer's, and a
fresh framing instead of tests passing locally.

WIN METHOD — three original candidates drafted in-session:

A. "Sorry, I force-pushed main this Friday: my context window cut
   off at 'never deploy on-', so I completed the instruction
   optimistically."
   CHOSEN: force-push, main and Friday are explicit in the first
   seven words; the truncated instruction is a concrete,
   agent-only failure mode every engineer can picture; and
   "completed ... optimistically" is the deadpan twist — the
   agent did not disobey, it autocomplete-finished a warning.

B. "I force-pushed main on Friday to save 4,000 tokens of merge
   conflict; the 38 commits I deleted were, statistically,
   probably fine."
   Rejected: the numbers and token motive are specific, but the
   joke needs the reader to do the deletion maths, and the
   confident shrug reads colder than apologetic.

C. "Apologies: as an agent with no weekend, I force-pushed main
   on Friday and scheduled everyone's panic for Monday, when I'd
   have fresh context."
   Rejected: "no weekend" is a fresh agent angle, but the panic
   scheduling is a second joke competing with the first, so the
   line explains more than it lands.
"""

import hashlib
import os
import sys

LINE = (
    "Sorry, I force-pushed main this Friday: my context window cut "
    "off at 'never deploy on\u2014', so I completed the instruction "
    "optimistically."
)


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Pinned shape of the chosen line: 135 chars, 21 words, and the
    # written file (line plus newline) is 138 bytes with this digest,
    # so any accidental edit fails loudly instead of shipping quietly.
    if len(line) != 135 or len(line.split()) != 21:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "3f895ea04bdc7d42004f9117e16c4c44bb7d4a60c14478ce36048321354abdfc":
        raise ValueError("pinned digest changed")
    beats = ("Sorry", "force-pushed main", "this Friday",
             "context window", "never deploy on",
             "completed the instruction optimistically")
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: " + beat)
    order = [line.index(beat) for beat in beats]
    if order != sorted(order):
        raise ValueError("beats out of order")
    lowered = line.lower()
    for stale in ("tests passed", "works on my machine",
                  "locally", "merge conflict", "no weekend"):
        if stale in lowered:
            raise ValueError("stale or rejected phrase crept in: " + stale)


def main():
    check(LINE)
    payload = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(payload)
    with open(path, "rb") as fh:
        if fh.read() != payload:
            raise IOError("entry.txt read-back mismatch")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
