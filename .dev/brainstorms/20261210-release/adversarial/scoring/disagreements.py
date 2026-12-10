"""List criterion-variant pairs where qual-pass1.md and qual-pass2.md disagree.

Run: uv run python adversarial/scoring/disagreements.py  (from the brainstorm folder)
Reads the CEV rows `| Criterion | Variant | Evidence | Verdict |` of both passes.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODE = re.compile(r"^([CKSLRE][1-5])\b")


def rows(path):
    out = {}
    for line in path.read_text().splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        m = CODE.match(cells[0])
        v = re.match(r"^V[123]$", cells[1])
        verdict = cells[-1].upper()
        if m and v and verdict in ("MET", "NOT MET"):
            out[(m.group(1), cells[1])] = (verdict, cells[2])
    return out


p1 = rows(HERE / "qual-pass1.md")
p2 = rows(HERE / "qual-pass2.md")
missing = sorted(set(p1) ^ set(p2))
if missing or len(p1) != 90 or len(p2) != 90:
    print(f"PARSE PROBLEM: pass1={len(p1)} pass2={len(p2)} rows, unmatched={missing}")
    sys.exit(1)

diff = [(k, p1[k], p2[k]) for k in sorted(p1) if p1[k][0] != p2[k][0]]
print(f"rows pass1={len(p1)} pass2={len(p2)} disagreements={len(diff)}")
for (crit, var), (v1, e1), (v2, e2) in diff:
    print(f"\n### {crit} {var}: pass1={v1} / pass2={v2}\n- pass1 evidence: {e1}\n- pass2 evidence: {e2}")
