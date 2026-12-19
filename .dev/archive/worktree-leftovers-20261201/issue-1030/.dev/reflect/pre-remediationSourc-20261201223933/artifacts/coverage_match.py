"""Deterministic coverage matcher (refs/coverage-mapping.md, containment rule, D13).

Pure string arithmetic: case-fold, drop a fixed stopword set, match an inferred row to the
single plan item with the highest content-word containment ratio (>= 0.6), ties broken by the
first item in plan order. No model is used anywhere in this file.
"""
import json
import re
import sys
from pathlib import Path

out_dir, spec_path, plan_path = map(Path, sys.argv[1:4])
rows = json.loads((out_dir / "artifacts" / "inferred-rows.json").read_text(encoding="utf-8"))
spec_lines = spec_path.read_text(encoding="utf-8").splitlines()

STOP = set(
    "a an the and or of to in on at by for with from as is are was were be been being it its "
    "that this these those then than but if so no do does did has have had will would can could "
    "may might must should shall also any each every per via into out up over under about after "
    "before only same one".split()
)


def words(text: str) -> set:
    toks = re.findall(r"[a-z0-9_]+", text.casefold())
    return {t for t in toks if t not in STOP and len(t) > 1}


# Verify every quote is a verbatim substring of its cited line (citation validity).
bad = []
for r in rows:
    line = spec_lines[r["line"] - 1]
    if r["quote"] not in line:
        bad.append(r["id"])

# Plan items: each "## Task N:" section and each bullet of "## Constraints".
plan = plan_path.read_text(encoding="utf-8").splitlines()
items, cur_id, cur_buf, section = [], None, [], ""
for ln in plan:
    if ln.startswith("## "):
        if cur_id:
            items.append((cur_id, " ".join(cur_buf)))
        cur_id, cur_buf = None, []
        m = re.match(r"## Task (\d+):", ln)
        section = "task" if m else ("constraints" if ln.startswith("## Constraints") else "")
        if m:
            cur_id, cur_buf = f"Task {m.group(1)}", [ln]
        continue
    if section == "task" and cur_id:
        cur_buf.append(ln)
    elif section == "constraints" and ln.startswith("- "):
        items.append((f"C-{sum(1 for i, _ in items if i.startswith('C-')) + 1}", ln))
if cur_id:
    items.append((cur_id, " ".join(cur_buf)))

item_words = [(i, words(t)) for i, t in items]
matrix = []
for r in rows:
    qw = words(r["quote"])
    best_id, best = None, 0.0
    for i, iw in item_words:
        ratio = len(qw & iw) / len(qw) if qw else 0.0
        if ratio > best + 1e-12:
            best_id, best = i, ratio
    ok = best >= 0.6
    matrix.append(
        {
            "requirement_id": r["id"],
            "source": "inferred",
            "citation": f"source.md:{r['line']}",
            "matched_task_ids": [best_id] if ok else [],
            "best_item": best_id,
            "ratio": round(best, 4),
            "match_method": "containment" if ok else "none",
        }
    )

total = len(matrix)
matched = sum(1 for m in matrix if m["match_method"] != "none")
summary = {
    "parsed_count": 0,
    "inferred_count": total,
    "quote_citation_failures": bad,
    "plan_items": [i for i, _ in items],
    "matched_count": matched,
    "total_count": total,
    "coverage_pct_union": round(matched / total, 4) if total else None,
    "unmapped_requirements_union": [m["requirement_id"] for m in matrix if m["match_method"] == "none"],
    "matrix": matrix,
}
(out_dir / "artifacts" / "coverage-matrix.json").write_text(
    json.dumps(summary, indent=1), encoding="utf-8"
)
print(
    json.dumps(
        {k: summary[k] for k in summary if k != "matrix"}, indent=1
    )
)
print("low ratios:", [(m["requirement_id"], m["best_item"], m["ratio"]) for m in matrix if m["ratio"] < 0.75])
