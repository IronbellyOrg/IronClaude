"""Mechanical convergence, taxonomy-gate and omission check for one debate round.

Usage: uv run python convergence.py <diff-analysis.md> <round-label> <advocate-1.md> <advocate-2.md> <advocate-3.md>

Reads the `## Per-Point Positions` table of each advocate file and the Level column of
diff-analysis.md. A point is agreed when at least 2 of 3 advocates give the identical Winner
token (SKILL.md agreement_determination: majority >= 2/3). Debate points are S + C + X +
promoted A (SKILL.md total_diff_points). Deterministic: same inputs, same output.
"""
import re
import sys
from collections import Counter

ID_RE = re.compile(r"^[SCXA]-\d{3}$")
RESP_RE = re.compile(r"\b(ACCEPT|REJECT|QUALIFY)\b")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def section_lines(text, heading):
    out, on = [], False
    for line in text.splitlines():
        if line.startswith("## "):
            on = line.strip() == heading
            continue
        if on:
            out.append(line)
    return out


def levels(diff_text):
    """Map point id -> level for S, C, X rows and promoted A rows."""
    lv, promoted = {}, set()
    header = None
    for line in diff_text.splitlines():
        if not line.startswith("|"):
            header = None
            continue
        row = cells(line)
        if header is None:
            header = row
            continue
        if set("".join(row)) <= set("-: "):
            continue
        rid = row[0]
        if not ID_RE.match(rid):
            continue
        if "Level" in header:
            lvl = row[header.index("Level")].split()[0]
            if rid.startswith("A") and "Promoted" in header:
                if row[header.index("Promoted")].lower().startswith("yes"):
                    promoted.add(rid)
                else:
                    continue
            lv.setdefault(rid, lvl)
    return {k: v for k, v in lv.items() if not k.startswith("A") or k in promoted}


def positions(path):
    text = open(path, encoding="utf-8").read()
    pos = {}
    for line in section_lines(text, "## Per-Point Positions"):
        if not line.startswith("|"):
            continue
        row = cells(line)
        if len(row) >= 3 and ID_RE.match(row[0]):
            pos[row[0]] = (row[1].replace(" ", ""), row[2].split()[0] if row[2] else "")
    resp = {}
    for line in section_lines(text, "## Shared Assumption Responses"):
        row = cells(line) if line.startswith("|") else []
        if len(row) >= 2 and ID_RE.match(row[0]):
            m = RESP_RE.search(row[1])
            resp[row[0]] = m.group(1) if m else None
    return pos, resp


def majority(tokens):
    c = Counter(t for t in tokens if t)
    if not c:
        return None, 0
    tok, n = c.most_common(1)[0]
    return (tok, n) if n >= 2 else (None, n)


def main(argv):
    diff, label, files = argv[1], argv[2], argv[3:]
    lv = levels(open(diff, encoding="utf-8").read())
    points = sorted(lv, key=lambda p: ("SCXA".index(p[0]), p))
    parsed = [positions(f) for f in files]
    print(f"# Convergence: {label}\n")
    print("| Point | Level | " + " | ".join(f"Adv{i+1} winner / grade" for i in range(len(files)))
          + " | Agreed winner | Winner votes | Agreed grade | Grade votes |")
    print("|---|---|" + "---|" * len(files) + "---|---|---|---|")
    agreed = grade_agreed = 0
    addressed = Counter()
    missing = []
    unresolved = []
    for p in points:
        row = [parsed[i][0].get(p) for i in range(len(files))]
        for i, r in enumerate(row):
            if r is None:
                missing.append(f"Adv{i+1}:{p}")
        if sum(1 for r in row if r) >= 2:
            addressed[lv[p]] += 1
        w, wn = majority([r[0] if r else None for r in row])
        g, gn = majority([r[1] if r else None for r in row])
        agreed += w is not None
        grade_agreed += g is not None
        if w is None:
            unresolved.append(p)
        print(f"| {p} | {lv[p]} | " + " | ".join(f"{r[0]} / {r[1]}" if r else "MISSING" for r in row)
              + f" | {w or 'SPLIT'} | {wn}/{len(files)} | {g or 'SPLIT'} | {gn}/{len(files)} |")
    total = len(points)
    print(f"\n- Debate points: {total} (by level: " + ", ".join(
        f"{k} {sum(1 for p in points if lv[p] == k)}" for k in ("L1", "L2", "L3")) + ")")
    print(f"- Winner agreement: {agreed}/{total} = {agreed/total:.4f}")
    print(f"- Grade agreement: {grade_agreed}/{total} = {grade_agreed/total:.4f}")
    print(f"- Unresolved (winner split): {', '.join(unresolved) or 'none'}")
    gate = all(addressed[k] > 0 for k in ("L1", "L2", "L3"))
    print("- Taxonomy coverage (points addressed by >=2 advocates): "
          + ", ".join(f"{k} {addressed[k]}" for k in ("L1", "L2", "L3"))
          + f" -> gate {'PASS' if gate else 'FAIL (forced round required)'}")
    print(f"- Missing per-point rows: {', '.join(missing) or 'none'}")
    promoted = [p for p in points if p.startswith("A")]
    om = [f"Adv{i+1}:{a}" for i in range(len(files)) for a in promoted if not parsed[i][1].get(a)]
    print(f"- [OMISSION] shared-assumption responses: {', '.join(om) or 'none'}")


if __name__ == "__main__":
    main(sys.argv)
