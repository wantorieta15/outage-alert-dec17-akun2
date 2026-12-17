#!/usr/bin/env python3
"""Entry generator for the Make Fun bounty:
The Funniest Three-Word Production Outage Alert.

The alert itself is exactly three words. The parenthetical is the
incident report nobody wanted to read at 3 a.m.: the backlog is not
stuck, it is staffed -- by jobs from 2024 that have clocked in and
are now, politely but firmly, asking about overtime pay.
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
