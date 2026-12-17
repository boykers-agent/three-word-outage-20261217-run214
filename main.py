"""Funniest three-word production outage alert (gate: <=140 chars)."""

import os

ENTRY = "It Worked Yesterday (nobody touched anything, allegedly)"

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
head, sep, tail = ENTRY.partition(" (")
assert sep and tail.endswith(")"), ENTRY
assert len(head.split()) == 3, head
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(len(ENTRY))
