"""Print, for every row of a register-rows file that differs from the D1 row of the same ID, the cells that differ and the text they gained.

Usage: uv run python -I register-gained.py <register-d1-rows.txt> <rows file> [<S-id> ...]
(read-only helper for the Task 2 register work)
"""
import re
import sys

base = {}
for l in open(sys.argv[1], encoding="utf-8").read().split("\n"):
    if l.startswith("| S-"):
        base[re.split(r"(?<!\\)\|", l)[1].strip()] = l
want = set(sys.argv[3:])
for l in open(sys.argv[2], encoding="utf-8").read().split("\n"):
    if not l.startswith("| S-"):
        continue
    c = re.split(r"(?<!\\)\|", l)[1:-1]
    sid = c[0].strip()
    if want and sid not in want:
        continue
    if sid not in base:
        print(f"=== {sid}: NEW row")
        continue
    b = re.split(r"(?<!\\)\|", base[sid])[1:-1]
    print(f"=== {sid}: cells {len(c)} (base {len(b)})")
    for i, (x, y) in enumerate(zip(b, c)):
        if x != y:
            if y.startswith(x):
                print(f"  cell {i + 1} gained: {y[len(x):]!r}")
            else:
                print(f"  cell {i + 1} CHANGED (not a suffix): old {x[:100]!r} new {y[:100]!r}")
