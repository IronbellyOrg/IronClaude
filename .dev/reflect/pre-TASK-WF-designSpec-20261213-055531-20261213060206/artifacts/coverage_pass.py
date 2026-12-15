"""UC-1 coverage pass (Step 1B.0 / coverage-mapping.md): deterministic, no LLM in matching.

Pass 1: regex ID extraction (fenced code skipped). Pass 2: inferred rows are quote-pinned:
each row is (id, line, start_marker, end_marker); the quote is sliced verbatim from the cited
spec line, so a row whose markers do not match is INVALID and dropped at emission.
Matching: parsed rows by exact ID; inferred rows by case-folded, stopword-stripped content-word
containment >= 0.6 against a single task item (best ratio, first task wins ties).
"""
import json
import re
import sys
from pathlib import Path

SPEC, PLAN, OUT = (Path(p) for p in sys.argv[1:4])
spec_lines = SPEC.read_text().splitlines()
plan_text = PLAN.read_text()

ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
STOP = set("""a an the and or but if then else of to in on at by for with from as is are was were be been
being has have had do does did not no nor so that this these those it its into onto out up down over
under than too very can will would should could may might must shall which who whom whose what when
where why how all any each every both either neither some such only own same other another more most
less least about after before between during through until while there here also just per via""".split())


def words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.casefold()) if w not in STOP}


# ---- Pass 1 (parsed) ----
parsed, in_fence, parsed_lines = [], False, set()
for i, line in enumerate(spec_lines, 1):
    if line.strip().startswith("```"):
        in_fence = not in_fence
        continue
    if in_fence:
        continue
    for m in ID_REGEX.finditer(line):
        parsed_lines.add(i)
        if m.group(1) not in parsed:
            parsed.append(m.group(1))

# ---- tasks (items) ----
tasks = []
for m in re.finditer(r"^## Task (\d+):.*?(?=^## |\Z)", plan_text, re.S | re.M):
    tasks.append((int(m.group(1)), m.group(0)))
plan_ids = set(ID_REGEX.findall(plan_text))

# ---- Pass 2 rows ----
ROWS = json.loads(Path(sys.argv[4]).read_text())
inferred, invalid, dropped_span = [], [], []
for n, (line, start, end) in enumerate(ROWS, 1):
    rid = "INF-%03d" % n
    text = spec_lines[line - 1]
    a = text.find(start)
    if a < 0:
        invalid.append((rid, line, "start not found", start))
        continue
    if end is None:
        q = text[a:]
    else:
        b = text.find(end, a)
        if b < 0:
            invalid.append((rid, line, "end not found", end))
            continue
        q = text[a:b + len(end)]
    if line in parsed_lines:
        dropped_span.append((rid, line))
        continue
    inferred.append({"id": rid, "line": line, "quote": q})

# ---- matching ----
matrix = []
for rid in parsed:
    hit = sorted(t for t, body in tasks if re.search(r"\b%s\b" % re.escape(rid), body))
    matrix.append({"requirement_id": rid, "source": "parsed", "matched_task_ids": hit,
                   "match_method": "exact" if hit else "none"})
for row in inferred:
    w = words(row["quote"])
    best_t, best_r = None, 0.0
    for t, body in tasks:
        r = len(w & words(body)) / len(w) if w else 0.0
        if r > best_r:
            best_t, best_r = t, r
    ok = best_r >= 0.6
    matrix.append({"requirement_id": row["id"], "source": "inferred",
                   "matched_task_ids": [best_t] if ok else [],
                   "match_method": "containment" if ok else "none",
                   "ratio": round(best_r, 4), "best_task": best_t, "line": row["line"],
                   "quote": row["quote"]})

pm = [r for r in matrix if r["source"] == "parsed"]
im = [r for r in matrix if r["source"] == "inferred"]
pm_ok = sum(1 for r in pm if r["match_method"] != "none")
im_ok = sum(1 for r in im if r["match_method"] != "none")
union_total = len(pm) + len(im)
union_ok = pm_ok + im_ok
summary = {
    "parsed_total": len(pm), "parsed_matched": pm_ok,
    "coverage_pct": round(pm_ok / len(pm), 4) if pm else None,
    "inferred_total": len(im), "inferred_matched": im_ok,
    "coverage_pct_union": round(union_ok / union_total, 4) if union_total else None,
    "unmapped_requirements": [r["requirement_id"] for r in pm if r["match_method"] == "none"],
    "unmapped_requirements_union": [r["requirement_id"] for r in matrix if r["match_method"] == "none"],
    "S_dev_density": round((union_total - union_ok) / union_total, 4) if union_total else None,
    "coverage_degraded": "parsed-sparse" if len(im) > len(pm) else None,
    "tasks": len(tasks), "invalid_rows": invalid, "span_dropped": dropped_span,
    "plan_req_ids": sorted(plan_ids),
}
(OUT / "inferred-requirements.json").write_text(json.dumps(inferred, indent=1))
(OUT / "coverage-matrix.json").write_text(json.dumps({"summary": summary, "matrix": matrix}, indent=1))
print(json.dumps(summary, indent=1))
print("--- unmapped inferred rows (ratio, best task, line, quote)")
for r in im:
    if r["match_method"] == "none":
        print(r["requirement_id"], r["ratio"], r["best_task"], "L%d" % r["line"], r["quote"][:110])
print("--- lowest-ratio matched rows")
for r in sorted((x for x in im if x["match_method"] != "none"), key=lambda x: x["ratio"])[:8]:
    print(r["requirement_id"], r["ratio"], r["best_task"], "L%d" % r["line"], r["quote"][:90])
