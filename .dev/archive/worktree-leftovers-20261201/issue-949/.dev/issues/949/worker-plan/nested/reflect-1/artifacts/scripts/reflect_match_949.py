"""Deterministic containment matcher for sc:reflect UC-1 (Pass 2 rows). No LLM, pure string arithmetic."""
import re
import sys

import yaml

OUT = ".dev/issues/949/worker-plan/nested/reflect-1"
PKG = ".dev/tasks/to-do/TASK-WF-designReport-20261130-195848"
SPEC = f"{PKG}/source.md"
PLAN = f"{PKG}/TASK-WF-designReport-20261130-195848.md"

STOP = set(
    "a an the and or but nor of in on at to for from by with without into onto over under as is are was were be been being "
    "it its this that these those which who whom whose what when where why how not no do does did done has have had "
    "can could may might must shall should will would so than then there their they them we you your i he she his her "
    "also only any each every all both either neither if else such per via up out off".split()
)


def words(text):
    return {w for w in re.findall(r"[a-z0-9_]+", text.casefold()) if w not in STOP and len(w) > 1}


spec_lines = open(SPEC, encoding="utf-8").read().split("\n")
plan_text = open(PLAN, encoding="utf-8").read()
parts = re.split(r"(?m)^(?=## Task \d+:)", plan_text)
tasks = {}
for p in parts:
    m = re.match(r"## Task (\d+):", p)
    if m:
        tasks[int(m.group(1))] = p

rows = yaml.safe_load(open(f"{OUT}/artifacts/inferred-requirements.yaml", encoding="utf-8")) or []
valid, dropped = [], []
for r in rows:
    try:
        line = int(r["line"])
        quote = str(r["quote"])
        cite = str(r["citation"])
        ok = (
            cite == f"{SPEC}:{line}"
            and 1 <= line <= len(spec_lines)
            and quote.strip() != ""
            and len(quote) <= 300
            and quote in spec_lines[line - 1]
        )
    except Exception:
        ok = False
    (valid if ok else dropped).append(r)

matrix = []
for r in valid:
    qw = words(r["quote"])
    best = (0.0, None)
    for tid in sorted(tasks):
        tw = words(tasks[tid])
        ratio = len(qw & tw) / len(qw) if qw else 0.0
        if ratio > best[0]:
            best = (ratio, tid)
    if best[0] >= 0.6:
        matrix.append({"requirement_id": r["id"], "matched_task_ids": [best[1]], "match_method": "containment", "source": "inferred", "ratio": round(best[0], 3), "quote": r["quote"], "citation": r["citation"], "kind": r.get("kind")})
    else:
        matrix.append({"requirement_id": r["id"], "matched_task_ids": [], "match_method": "none", "source": "inferred", "ratio": round(best[0], 3), "best_task": best[1], "quote": r["quote"], "citation": r["citation"], "kind": r.get("kind")})

total = len(matrix)
matched = sum(1 for m in matrix if m["match_method"] != "none")
unmapped = [m["requirement_id"] for m in matrix if m["match_method"] == "none"]
summary = {
    "parsed_total": 0,
    "inferred_total": total,
    "inferred_dropped_invalid": [r.get("id") for r in dropped],
    "coverage_pct": None,
    "coverage_pct_union": round(matched / total, 4) if total else None,
    "matched": matched,
    "unmapped_requirements_union": unmapped,
    "S_dev_density": round(len(unmapped) / total, 4) if total else None,
    "total_tasks": len(tasks),
}
with open(f"{OUT}/artifacts/coverage-matrix.yaml", "w", encoding="utf-8") as f:
    yaml.safe_dump({"summary": summary, "matrix": matrix}, f, sort_keys=False, allow_unicode=True, width=200)
print(yaml.safe_dump(summary, sort_keys=False, width=200))
sys.exit(0)
