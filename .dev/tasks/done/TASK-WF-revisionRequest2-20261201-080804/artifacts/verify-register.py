"""Task 2 (attempt 4): the register rows of the draft equal the final rows (read-only).

Usage: uv run python -I verify-register.py <draft> <register-d1-rows.txt> <register-rows-final.txt>
A row whose ID is in the final rows file must equal it byte for byte (new rows must sit directly after S-254 in order);
every other row must equal its D1 row. Prints `MISMATCH <id>` lines and `rows final=<n> equal=<m> d1_equal=<k> mismatches=<j>`.
"""
import re
import sys

draft, d1, final = sys.argv[1:4]


def rid(l):
    return re.split(r"(?<!\\)\|", l)[1].strip()


d1rows = {rid(l): l for l in open(d1, encoding="utf-8").read().split("\n") if l.startswith("| S-")}
fin = {rid(l): l for l in open(final, encoding="utf-8").read().split("\n") if l.startswith("| S-")}
order = []
cur = {}
for l in open(draft, encoding="utf-8").read().split("\n"):
    if l.startswith("| S-"):
        k = rid(l)
        cur[k] = l
        order.append(k)
bad = 0
eq = 0
d1eq = 0
for k, l in cur.items():
    if k in fin:
        if l == fin[k]:
            eq += 1
        else:
            bad += 1
            print(f"MISMATCH {k}: the draft row differs from the final row (draft {len(l)} chars, final {len(fin[k])})")
    elif k in d1rows:
        if l == d1rows[k]:
            d1eq += 1
        else:
            bad += 1
            print(f"MISMATCH {k}: not a final row and differs from its D1 row")
    else:
        bad += 1
        print(f"MISMATCH {k}: a row that is in neither file")
for k in list(fin) + list(d1rows):
    if k not in cur:
        bad += 1
        print(f"MISSING {k}")
new = [k for k in order if k not in d1rows]
if new and new != sorted(new, key=lambda s: int(s[2:])):
    bad += 1
    print(f"ORDER of new rows: {new}")
idx254 = order.index("S-254") if "S-254" in order else -1
if new and order[idx254 + 1: idx254 + 1 + len(new)] != new:
    bad += 1
    print("the new rows do not follow S-254 directly")
print(f"rows final={len(fin)} equal={eq} d1_equal={d1eq} mismatches={bad}")
sys.exit(1 if bad else 0)
