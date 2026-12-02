"""Print the minimal Edit pairs (old text, new text) that turn the D1 register rows into the final rows (read-only helper).

Usage: uv run python -I register-edits.py <register-d1-rows.txt> <register-rows-final.txt> [<S-id> ...]
For every extended row: opcodes of difflib between the D1 row and the final row; each changed part is widened by left and right
context until its `old` text occurs exactly once in the D1 register rows text (so the Edit tool matches one place).
New rows (not in the D1 file) are listed as `NEW` and printed in full.
Output: JSON lines {"id", "old", "new"} (one per Edit call).
"""
import difflib
import json
import re
import sys

rows_text = open(sys.argv[1], encoding="utf-8").read()
base = {}
for l in rows_text.split("\n"):
    if l.startswith("| S-"):
        base[re.split(r"(?<!\\)\|", l)[1].strip()] = l
base_text = open(sys.argv[3], encoding="utf-8").read()  # the draft: an old text must be unique in the whole file
want = set(sys.argv[4:])
for l in open(sys.argv[2], encoding="utf-8").read().split("\n"):
    if not l.startswith("| S-"):
        continue
    sid = re.split(r"(?<!\\)\|", l)[1].strip()
    if want and sid not in want:
        continue
    if sid not in base:
        print(json.dumps({"id": sid, "NEW": l}, ensure_ascii=False))
        continue
    b = base[sid]
    if b == l:
        continue
    sm = difflib.SequenceMatcher(None, b, l, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        lc = 0
        rc = 0
        while True:
            old = b[max(0, i1 - lc): i2 + rc]
            if base_text.count(old) == 1 and len(old) >= 12:
                break
            if lc <= rc and i1 - lc > 0:
                lc += 4
            elif i2 + rc < len(b):
                rc += 4
            else:
                lc += 4
            if lc > 400 and rc > 400:
                raise SystemExit(f"{sid}: no unique context")
        new = b[max(0, i1 - lc): i1] + l[j1:j2] + b[i2: i2 + rc]
        print(json.dumps({"id": sid, "old": old, "new": new}, ensure_ascii=False))
