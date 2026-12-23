"""Deterministic UC-1 coverage map (refs/coverage-mapping.md): Pass 1 regex, Pass 2 quote-pinned rows, containment match.

Usage: coverage_map.py <spec.md> <tasklist.md> <out-dir>
Pass 2 rows are listed in INFERRED below by the orchestrator (reading the whole spec); this script only
verifies each quote against its cited line, drops rows that overlap a parsed span, and matches by containment.
"""
import json
import re
import sys
from pathlib import Path

spec_path, plan_path, out_dir = map(Path, sys.argv[1:4])
spec_lines = spec_path.read_text().splitlines()
plan_text = plan_path.read_text()

ID = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
STOP = set(
    "a an the and or but of to in on at by for with from as is are was were be been being it its this that these "
    "those so than then if when which who will shall can may each any".split()
)
TOK = re.compile(r"[a-z0-9]+(?:[-_.][a-z0-9]+)*")


def words(s):
    return {w for w in TOK.findall(s.casefold()) if w not in STOP}


# Pass 1 (outside fenced blocks)
fence = False
parsed = []  # (id, line_no)
for i, line in enumerate(spec_lines, 1):
    if line.lstrip().startswith("```"):
        fence = not fence
        continue
    if fence:
        continue
    for m in ID.finditer(line):
        if m.group(1) not in [p[0] for p in parsed]:
            parsed.append((m.group(1), i))
spans = {pid: (ln, ln) for pid, ln in parsed}  # list-item-borne: one line each (verified by reading lines 145-148)

# tasks
tasks = {}
for m in re.finditer(r"^## Task (\d+): (.*?)\n(.*?)(?=^## (?:Task|Phase) |\Z)", plan_text, re.S | re.M):
    tasks[int(m.group(1))] = m.group(2) + "\n" + m.group(3)

INFERRED = json.loads((out_dir / "inferred_rows.json").read_text())

rows = []
for pid, ln in parsed:
    hit = sorted(n for n, t in tasks.items() if re.search(r"\b" + re.escape(pid) + r"\b", t))
    rows.append({"id": pid, "source": "parsed", "line": ln, "tasks": hit, "method": "exact" if hit else "none"})

dropped = []
for r in INFERRED:
    line_txt = spec_lines[r["line"] - 1]
    if r["quote"] not in line_txt:
        dropped.append({**r, "reason": "quote-not-verbatim-on-cited-line"})
        continue
    if any(a <= r["line"] <= b for a, b in spans.values()):
        dropped.append({**r, "reason": "overlaps-parsed-span"})
        continue
    qw = words(r["quote"])
    best = (0.0, None)
    for n in sorted(tasks):
        ratio = len(qw & words(tasks[n])) / len(qw) if qw else 0.0
        if ratio > best[0]:
            best = (ratio, n)
    ok = best[0] >= 0.6
    rows.append(
        {
            "id": r["id"],
            "source": "inferred",
            "line": r["line"],
            "quote": r["quote"],
            "tasks": [best[1]] if ok else [],
            "ratio": round(best[0], 3),
            "method": "containment" if ok else "none",
            "nearest_task": best[1],
        }
    )

parsed_rows = [r for r in rows if r["source"] == "parsed"]
inf_rows = [r for r in rows if r["source"] == "inferred"]
m_p = sum(1 for r in parsed_rows if r["tasks"])
m_all = sum(1 for r in rows if r["tasks"])
summary = {
    "parsed_total": len(parsed_rows),
    "parsed_matched": m_p,
    "coverage_pct": round(m_p / len(parsed_rows), 4) if parsed_rows else None,
    "inferred_total": len(inf_rows),
    "union_total": len(rows),
    "union_matched": m_all,
    "coverage_pct_union": round(m_all / len(rows), 4) if rows else None,
    "unmapped_requirements": [r["id"] for r in parsed_rows if not r["tasks"]],
    "unmapped_requirements_union": [r["id"] for r in rows if not r["tasks"]],
    "S_dev_density": round(sum(1 for r in rows if not r["tasks"]) / len(rows), 4) if rows else None,
    "coverage_degraded": "parsed-sparse" if len(inf_rows) > len(parsed_rows) else None,
    "task_count": len(tasks),
    "dropped_at_emission": dropped,
}
(out_dir / "artifacts" / "coverage-matrix.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1) + "\n")

md = ["| id | source | spec line | match | tasks | ratio |", "|---|---|---|---|---|---|"]
for r in rows:
    md.append(
        f"| {r['id']} | {r['source']} | {r['line']} | {r['method']} | {','.join('T%d' % t for t in r['tasks']) or '-'} | {r.get('ratio', '-')} |"
    )
(out_dir / "artifacts" / "coverage-matrix.md").write_text("\n".join(md) + "\n")
print(json.dumps({k: v for k, v in summary.items() if k != "dropped_at_emission"}, indent=1))
print("dropped:", [(d["id"], d["reason"]) for d in dropped])
for r in inf_rows:
    if not r["tasks"]:
        print("UNMAPPED", r["id"], r["line"], r["ratio"], "nearest T%s" % r["nearest_task"], "|", r["quote"][:90])
