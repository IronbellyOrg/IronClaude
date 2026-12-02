"""Task 2, brief step 5: the register rows re-inserted from attempt-2.diff are byte-equal to its `+` lines.

Usage: verify-step5.py <attempt-2.diff> <start copy of the draft (D1 state)> <draft> [<extra row file>]

Builds the expected draft from the start copy: every `+| S-nn |` line of the diff replaces the start-copy
line with the same ID, or is inserted after the last row of the start copy's register table when the ID is
new (S-255 and later); then compares it with the draft line by line. An optional extra row file holds
`S-nn<TAB>row text` lines that replace a row afterwards (fixes of step 8, listed so that the check still
shows exactly what differs from attempt 2). Prints `rows replaced=<n> added=<m> extra=<k> differences=<d>`.
"""
import re
import sys

diff_path, start_path, draft_path = sys.argv[1:4]
extra = {}
if len(sys.argv) > 4:
    for l in open(sys.argv[4], encoding="utf-8").read().split("\n"):
        if l.strip():
            k, v = l.split("\t", 1)
            extra[k] = v

plus = []
for l in open(diff_path, encoding="utf-8").read().split("\n"):
    if l.startswith("+| S-"):
        plus.append(l[1:])


def rid(row):
    m = re.match(r"^\| (S-\d+) \|", row)
    return m.group(1) if m else None


start = open(start_path, encoding="utf-8").read().split("\n")
by_id = {rid(r): r for r in plus}
out = []
replaced = 0
last_row = None
for i, l in enumerate(start):
    r = rid(l)
    if r and r in by_id:
        out.append(by_id.pop(r))
        replaced += 1
    else:
        out.append(l)
    if r:
        last_row = len(out) - 1
# new rows go after S-254, the last register row of the start copy
new_rows = [r for r in plus if rid(r) in by_id]
out[last_row + 1 : last_row + 1] = new_rows
added = len(new_rows)
k = 0
for i, l in enumerate(out):
    r = rid(l)
    if r in extra:
        out[i] = extra[r]
        k += 1

draft = open(draft_path, encoding="utf-8").read().split("\n")
diffs = 0
for i in range(max(len(out), len(draft))):
    a = out[i] if i < len(out) else None
    b = draft[i] if i < len(draft) else None
    if a != b:
        diffs += 1
        print(f"DIFF at draft line {i + 1}: expected {(a or '')[:60]!r} draft {(b or '')[:60]!r}")
print(f"rows replaced={replaced} added={added} extra={k} differences={diffs} (expected lines {len(out)}, draft lines {len(draft)})")
