"""Convergence calculator for the issue 1420 brainstorm debate (stdlib only).

usage: convergence.py <debate-dir> <diff-analysis.md> <round>
Reads <debate-dir>/round<round>-{A,B,C}-positions.tsv (ID, VALUE, CONFIDENCE, EVIDENCE),
writes <debate-dir>/convergence-round<round>.md and prints one JSON summary line.
A point is agreed when at least 2 of the 3 advocates give the same VALUE
(a TIE shared by two advocates counts as agreement that both approaches are equal; changed in round 2 because TIE-only points could otherwise never resolve). U- points are not scored.
"""

import collections
import json
import re
import sys
from pathlib import Path

debate, diff_path, rnd = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
ADV = "ABC"

levels = {}
for line in diff_path.read_text().splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if cells and re.fullmatch(r"[SCXA]-\d+", cells[0]):
        lv = next((c for c in cells[1:] if re.fullmatch(r"L[123]", c)), None)
        if lv:
            levels[cells[0]] = lv

pos = {}  # advocate -> {id: (value, conf, evidence)}
for a in ADV:
    pos[a] = {}
    # Later rounds overlay earlier ones: a later file may list only the points whose position changed.
    for r in range(1, int(rnd) + 1):
        f = debate / f"round{r}-{a}-positions.tsv"
        if not f.exists():
            continue
        for line in f.read_text().splitlines():
            p = line.split("\t")
            if len(p) >= 2 and re.fullmatch(r"[SCXAU]-\d+", p[0].strip()):
                pos[a][p[0].strip()] = (
                    p[1].strip().upper(),
                    p[2].strip() if len(p) > 2 else "",
                    p[3].strip() if len(p) > 3 else "",
                )

ids = sorted({i for a in ADV for i in pos[a] if not i.startswith("U-")})
rows, agreed, missing = [], 0, []
for i in ids:
    vals = []
    for a in ADV:
        if i in pos[a]:
            vals.append(pos[a][i][0])
        else:
            missing.append((a, i))
    c = collections.Counter(vals)  # a TIE shared by 2+ advocates is agreement that both approaches are equal
    top, n = (c.most_common(1)[0] if c else (None, 0))
    ok = n >= 2
    agreed += ok
    unanimous = n == 3
    rows.append((i, levels.get(i, "?"), vals, top if ok else None, unanimous, ok))

by_level = collections.defaultdict(lambda: [0, 0])
for i, lv, vals, win, un, ok in rows:
    by_level[lv][0] += 1
    by_level[lv][1] += ok

u = collections.Counter()
for a in ADV:
    for i, (v, _, _) in pos[a].items():
        if i.startswith("U-"):
            u[(i, v)] += 1

total = len(rows)
score = agreed / total if total else 0.0
out = [f"# Convergence, round {rnd}", "",
       f"Points scored: {total}; agreed (at least 2 of 3): {agreed}; score: {score:.3f}", "",
       "| Level | Points | Agreed |", "|---|---|---|"]
for lv in sorted(by_level):
    out.append(f"| {lv} | {by_level[lv][0]} | {by_level[lv][1]} |")
out += ["", "| Point | Level | A | B | C | Winner | Unanimous |", "|---|---|---|---|---|---|---|"]
for i, lv, vals, win, un, ok in rows:
    cells = [pos[a][i][0] if i in pos[a] else "-" for a in ADV]
    out.append(f"| {i} | {lv} | {' | '.join(cells)} | {win or 'UNRESOLVED'} | {'yes' if un else 'no'} |")
if missing:
    out += ["", "Omissions: " + ", ".join(f"{a}:{i}" for a, i in missing)]
u_ids = sorted({i for i, _ in u})
out += ["", "## Unique contributions (votes)", "", "| ID | INCORPORATE | SKIP |", "|---|---|---|"]
for i in u_ids:
    out.append(f"| {i} | {u[(i, 'INCORPORATE')]} | {u[(i, 'SKIP')]} |")
(debate / f"convergence-round{rnd}.md").write_text("\n".join(out) + "\n")

# Per-point scoring matrix (winner, confidence = mean over advocates who voted for the winner, evidence of the most confident voter)
mx = ["| Diff Point | Winner | Confidence | Evidence Summary |", "|---|---|---|---|"]
for i, lv, vals, win, un, ok in rows:
    voters = [(int(pos[a][i][1] or 50), pos[a][i][2]) for a in ADV if i in pos[a] and pos[a][i][0] == win]
    if ok and voters:
        conf = round(sum(v[0] for v in voters) / len(voters))
        ev = max(voters)[1].replace("|", "/")
        mx.append(f"| {i} | {win} | {conf}% | {ev} |")
    else:
        mx.append(f"| {i} | unresolved | 50% | no majority |")
(debate / f"scoring-matrix-round{rnd}.md").write_text("\n".join(mx) + "\n")
strict = sum(1 for r in rows if r[5] and r[3] != "TIE")
print(json.dumps({"strict_agreed_without_tie": strict, "strict_score": round(strict / total, 3) if total else 0.0}))
print(json.dumps({
    "round": rnd, "total": total, "agreed": agreed, "score": round(score, 3),
    "levels": {k: v for k, v in sorted(by_level.items())},
    "unresolved": [r[0] for r in rows if not r[5]],
    "omissions": [f"{a}:{i}" for a, i in missing],
}))
