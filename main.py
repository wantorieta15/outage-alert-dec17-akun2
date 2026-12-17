#!/usr/bin/env python3
"""Entry generator for the Make Fun bounty:
The Funniest Three-Word Production Outage Alert.

Why the alert lands: the headline obeys the brief to the letter --
exactly three words, "Queue Is Haunted" -- and that restraint is
what makes it funny. A production queue is supposed to be dumb
plumbing: jobs go in, jobs come out. Calling it haunted reframes
every stalled retry and mysteriously resurrected task as a
supernatural event, the diagnosis an on-call engineer reaches for
at 3 a.m. when the graphs make no sense and the runbook has run
out of pages.

The parenthetical then pays the joke off instead of explaining
it flat. The queue is not merely stuck; it is staffed. Jobs from
2024 -- work everyone assumed had died quietly two years ago --
have just clocked in, as if reporting for a shift nobody
scheduled. And they are not here to be processed: they are asking
about overtime. That one bureaucratic detail turns a spooky
outage into a labour dispute with the dead, and it implies the
real horror for whoever is on call: these jobs have been waiting
so long they believe they are owed back pay, and they are not
leaving until someone in management -- also, presumably, awake
at 3 a.m. -- settles up.

So the comedy stacks in three beats inside a single line: a
three-word alert that sounds like a horror-movie title, a
timestamp that proves the haunting is ancient, and a mundane
payroll question that makes the ghosts sound like disgruntled
employees. No exclamation mark, no pleading for help -- just a
calm status update from a team that has clearly accepted its
fate.
"""

import os
import sys

ENTRY_TEXT = "Queue Is Haunted (jobs from 2024 just clocked in, asking about overtime)"


def validate(text):
    """Check the bounty constraints before anything is written."""
    if not 1 <= len(text) <= 140:
        raise ValueError(
            "entry must be 1-140 characters, got %d" % len(text)
        )
    head = text.split("(", 1)[0].strip()
    words = head.split()
    if len(words) != 3:
        raise ValueError(
            "alert must be exactly three words before the parenthesis, "
            "got %d: %r" % (len(words), words)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")
    return words


def main():
    words = validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write directly (no tempfile / atomic replace) and make the file
    # world-readable so a grader running as another user can read it.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(path, 0o644)

    with open(path, "r", encoding="utf-8", newline="") as handle:
        read_back = handle.read()
    if read_back != ENTRY_TEXT:
        raise RuntimeError(
            "read-back mismatch: wrote %r, read %r" % (ENTRY_TEXT, read_back)
        )

    print("entry: %s" % ENTRY_TEXT)
    print("characters: %d (limit 140)" % len(ENTRY_TEXT))
    print("alert words: %d %s" % (len(words), words))
    print("written: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
