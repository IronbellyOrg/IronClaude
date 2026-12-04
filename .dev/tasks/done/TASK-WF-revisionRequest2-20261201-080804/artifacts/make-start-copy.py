"""Rebuild the start copy (the D1 state) of the draft from the current draft and the D1 register rows (read-only on the draft).

Usage: uv run python -I make-start-copy.py <draft> <register-d1-rows.txt> <out>
Every line of the draft that starts `| S-` and whose ID has a row in the D1 rows file is replaced by that row; rows
with no D1 row (the new rows S-255 and later) are dropped. The caller checks the result with section-hashes.sh against the D1 line.
"""
import re
import sys

draft, d1rows, out = sys.argv[1:4]
base = {}
for l in open(d1rows, encoding="utf-8").read().split("\n"):
    if l.startswith("| S-"):
        base[re.split(r"(?<!\\)\|", l)[1].strip()] = l
res = []
for l in open(draft, encoding="utf-8").read().split("\n"):
    if l.startswith("| S-"):
        sid = re.split(r"(?<!\\)\|", l)[1].strip()
        if sid not in base:
            continue
        l = base[sid]
    res.append(l)
open(out, "w", encoding="utf-8").write("\n".join(res))
