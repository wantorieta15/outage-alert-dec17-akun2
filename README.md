# Queue Is Haunted

Entry for the Make Fun bounty **The Funniest Three-Word Production
Outage Alert**.

## The alert

> Queue Is Haunted (jobs from 2024 just clocked in, asking about overtime)

72 characters, well under the 140-character limit, and exactly three
words before the parenthesis: **Queue / Is / Haunted**.

## Concept

Every on-call engineer knows the particular dread of a job queue that
will not drain. This alert names that dread in three words, then the
parenthetical files the incident report: the backlog is not merely
stuck, it has come back to work. Jobs enqueued in 2024 have clocked
in for their shift and are asking about overtime — which means the
queue is haunted, unionized, and keeping timesheets. The joke lands
on a specific year and a specific workplace grievance instead of a
generic "something broke", so the outage reads as both supernatural
and depressingly administrative.

## How to run

Python 3, standard library only:

```sh
python3 main.py
```

This validates the entry (1–140 characters, exactly three words
before the parenthesis, single line), writes it with no trailing
newline to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` when
that variable is unset), sets the file mode to `0644`, reads it back
to verify it matches exactly, and prints a short summary.

To write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/outage-out python3 main.py
cat /tmp/outage-out/entry.txt
```

Output is deterministic: every run writes byte-identical content.
