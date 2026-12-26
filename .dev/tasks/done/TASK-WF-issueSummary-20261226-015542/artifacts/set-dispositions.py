"""Write dispositions into the places ledger.

usage (from the repository root):
  set-dispositions.py <artifacts dir> <tsv: file<TAB>line<TAB>disposition>

Fails without writing when a TSV line names a place that has no ledger row, or a
disposition is neither P-<n> nor "ruled out: <reason>". Prints the rows of the
TSV's files that still have no disposition.
"""
import pathlib
import re
import sys

art = pathlib.Path(sys.argv[1])
ledger = art / "places-ledger.md"
lines = ledger.read_text(encoding="utf-8").split("\n")
want = {}
for raw in pathlib.Path(sys.argv[2]).read_text(encoding="utf-8").split("\n"):
    if not raw.strip():
        continue
    f, n, d, *found = raw.split("\t")  # a 4th column (found by) adds the row when the ledger has none
    assert re.fullmatch(r"P-\d+", d) or re.match(r"ruled out: \S", d), raw
    assert "|" not in d, raw
    want[(f, int(n))] = d
    if found and not any(l.startswith(f"| {f} | {int(n)} |") for l in lines):
        while lines and lines[-1] == "":
            lines.pop()
        lines += [f"| {f} | {int(n)} | {found[0]} |  |", ""]
seen = set()
out = []
for l in lines:
    if l.startswith("| src/"):
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        key = (c[0], int(c[1]))
        if key in want:
            seen.add(key)
            l = f"| {c[0]} | {c[1]} | {c[2]} | {want[key]} |"
    out.append(l)
missing = sorted(set(want) - seen)
if missing:
    sys.exit(f"no ledger row for: {missing}")
ledger.write_text("\n".join(out), encoding="utf-8")
files = {f for f, _ in want}
empty = [l for l in out if l.startswith("| src/") and l.split("|")[1].strip() in files and not l.split("|")[4].strip()]
print(f"set {len(seen)} dispositions; rows of these files still empty: {len(empty)}")
for l in empty:
    print(l)
