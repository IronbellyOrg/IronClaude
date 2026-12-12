"""Tally the per-point tables of the advocate files for one debate round.

Usage: uv run --no-project python tally.py <debate-dir> <round-number>

Reads round<N>-A.md, round<N>-B.md, round<N>-C.md from <debate-dir>, takes the table after the
heading "### Per-point positions", and writes tally-round<N>.md and tally-round<N>.json beside them.
Adapted from the tally.py of the 20261114 brainstorm run (same table format); points here (ClickUp skill run) are the
S, C, X and A rows of diff-analysis.md of this run. Taxonomy level is auto-tagged by signal terms
(L3 > L2 > L1, default L2) as the adversarial protocol says.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

debate = Path(sys.argv[1])
rnd = sys.argv[2]
adv_dir = debate.parent
diff = (adv_dir / "diff-analysis.md").read_text()

IDS = (
    [f"S-{i:03d}" for i in range(1, 11)]
    + [f"C-{i:03d}" for i in range(1, 46)]
    + [f"X-{i:03d}" for i in range(1, 13)]
    + [f"A-{i:03d}" for i in range(1, 7)]
)
VALID = {"A", "B", "C", "NONE", "ACCEPT", "REJECT", "QUALIFY"}
L3 = ["state", "guard", "boundary", "invariant", "concurrency", "race", "validation rule", "transition", "drift", "lock", "journal", "hash", "read-back", "digest", "approval", "idempot", "duplicate", "resume", "listing", "journal", "429", "retry", "token", "lock"]
L2 = ["architecture", "api", "component", "module", "interface", "dependency", "organization", "wave", "script", "config", "template", "gate", "schema", "driver", "worker", "branch", "identity"]
L1 = ["naming", "formatting", "wording", "style", "cosmetic", "presentation", "name"]
A_SET = {f"A-{i:03d}" for i in range(1, 7)}


def level(text, pid):
    t = text.lower()
    if pid in A_SET and any(s in t for s in L3):
        return "L3"
    for lv, sigs in (("L3", L3), ("L2", L2), ("L1", L1)):
        if any(re.search(r"\b" + re.escape(s), t) for s in sigs):
            return lv
    return "L2"


def levels():
    out = {}
    for line in diff.splitlines():
        m = re.match(r"\|\s*([SCXA]-\d{3})\s*\|", line)
        if m and m.group(1) in IDS:
            out[m.group(1)] = level(line, m.group(1))
    return out


def parse(path):
    if not path.exists():
        return {}, ["file missing"]
    text = path.read_text()
    if "### Per-point positions" not in text:
        return {}, ["missing heading '### Per-point positions'"]
    body = text.split("### Per-point positions", 1)[1]
    rows, problems = {}, []
    for line in body.splitlines():
        m = re.match(r"\|\s*([SCXA]-\d{3})\s*\|\s*([^|]*)\|", line)
        if not m:
            continue
        words = m.group(2).split()
        tok = re.sub(r"[^A-Za-z]", "", words[0]).upper() if words else ""
        if tok not in VALID:
            problems.append(f"{m.group(1)}: bad winner token {m.group(2).strip()!r}")
            continue
        rows[m.group(1)] = tok
    for i in IDS:
        if i not in rows:
            problems.append(f"{i}: missing row")
    return rows, problems


def omissions(path):
    if not path.exists():
        return sorted(A_SET)
    text = path.read_text()
    sec = text.split("### Shared-assumption responses", 1)
    if len(sec) < 2:
        return sorted(A_SET)
    block = sec[1].split("\n### ", 1)[0]
    return [a for a in sorted(A_SET) if not re.search(a + r".{0,200}(ACCEPT|REJECT|QUALIFY)", block, re.S)]


lv = levels()
data, problems, omit = {}, {}, {}
for x in "ABC":
    p = debate / f"round{rnd}-{x}.md"
    data[x], problems[x] = parse(p)
    omit[x] = omissions(p)

points = {}
agreed = 0
for i in IDS:
    toks = [data[x].get(i) for x in "ABC"]
    cnt = Counter(t for t in toks if t)
    top, n = (cnt.most_common(1)[0] if cnt else (None, 0))
    ok = n >= 2
    agreed += ok
    points[i] = {"level": lv.get(i, "L2"), "votes": toks, "agreed": ok, "winner": top if ok else None, "unanimous": n == 3}

conv = agreed / len(IDS)
cov = Counter(p["level"] for p in points.values())
unresolved = [i for i, p in points.items() if not p["agreed"]]
own = {x: sum(1 for i in IDS if data[x].get(i) == x) for x in "ABC"}
wins = Counter(p["winner"] for p in points.values() if p["winner"])

out = [f"# Tally, round {rnd}", ""]
out += [f"- Points: {len(IDS)}; agreed (at least 2 of 3 advocates name the same winner): {agreed}; convergence: {conv:.4f}"]
out += [f"- Unanimous: {sum(1 for p in points.values() if p['unanimous'])}"]
out += [f"- Taxonomy coverage (all points): {dict(cov)}"]
out += [f"- Winners by token: {dict(wins)}"]
out += [f"- Unresolved ({len(unresolved)}): {', '.join(unresolved) or 'none'}"]
out += [f"- Own-variant picks (advocate x names variant x): {own}"]
out += [f"- Parse problems: { {x: problems[x] for x in 'ABC' if problems[x]} or 'none'}"]
out += [f"- Shared-assumption omissions: { {x: omit[x] for x in 'ABC' if omit[x]} or 'none'}", ""]
out += ["| Point | Lvl | A | B | C | Agreed | Winner |", "|---|---|---|---|---|---|---|"]
for i in IDS:
    p = points[i]
    out.append(f"| {i} | {p['level']} | {p['votes'][0]} | {p['votes'][1]} | {p['votes'][2]} | {'yes' if p['agreed'] else 'NO'} | {p['winner'] or '-'} |")
(debate / f"tally-round{rnd}.md").write_text("\n".join(out) + "\n")
(debate / f"tally-round{rnd}.json").write_text(json.dumps({"convergence": conv, "points": points, "omissions": omit, "problems": problems}, indent=1))
print("\n".join(out[:12]))
