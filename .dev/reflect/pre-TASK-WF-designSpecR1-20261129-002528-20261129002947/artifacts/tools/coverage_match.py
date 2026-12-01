"""Deterministic UC-1 coverage matcher for Step 1B.0 Pass 2 rows (stdlib only).

Checks each inferred row's quote against the cited spec lines (a row whose
quote is absent is dropped at emission), then applies the containment rule of
refs/coverage-mapping.md: case-fold, strip a fixed stopword set, match when
>= 0.6 of the quote's content words appear in ONE item (best ratio wins, first
item in document order breaks ties). Items are every '## Task N' block plus the
'## Constraints' block. Pure string arithmetic, no model in any path.

Run: uv run python coverage_match.py --spec S --tasklist T --rows R --out O
"""
import argparse
import json
import re
import sys

STOP = set("""a an the and or but nor of in on at to for from by with without as is are
was were be been being it its this that these those which who whom whose not no
only also then than so such into onto over under up down out off per via each
every any all both either neither if when where while after before because do
does did done has have had can could may might must shall should will would there
their they them he she his her we our you your i me my one two""".split())
THRESHOLD = 0.6


def words(text):
    return {t for t in re.findall(r"[a-z0-9]+", text.casefold())
            if t not in STOP and (len(t) > 1 or t.isdigit())}


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def items(tasklist_text):
    out, cur = [], None
    for line in tasklist_text.splitlines():
        if line.startswith("## "):
            head = line[3:].strip()
            m = re.match(r"Task (\d+):", head)
            if m:
                cur = ["Task " + m.group(1), line + "\n"]
                out.append(cur)
            elif head == "Constraints":
                cur = ["Constraints", line + "\n"]
                out.append(cur)
            else:
                cur = None
        elif cur is not None:
            cur[1] += line + "\n"
    return [(i, t, words(t)) for i, t in out]


def main():
    ap = argparse.ArgumentParser()
    for a in ("spec", "tasklist", "rows", "out"):
        ap.add_argument("--" + a, required=True)
    a = ap.parse_args()
    spec_lines = open(a.spec, encoding="utf-8").read().splitlines()
    rows = json.load(open(a.rows, encoding="utf-8"))
    its = items(open(a.tasklist, encoding="utf-8").read())
    matrix, dropped = [], []
    for r in rows:
        cited = norm(" ".join(spec_lines[r["line_start"] - 1:r["line_end"]]))
        if norm(r["quote"]) not in cited:
            dropped.append({"id": r["id"], "reason": "quote not found at cited lines"})
            continue
        q = words(r["quote"])
        best_id, best = None, 0.0
        for iid, _text, w in its:
            ratio = len(q & w) / len(q) if q else 0.0
            if ratio > best:
                best_id, best = iid, ratio
        hit = best >= THRESHOLD
        matrix.append({
            "requirement_id": r["id"], "source": "inferred", "scope": r["scope"],
            "citation": "%s:%d%s" % (a.spec, r["line_start"],
                                     "" if r["line_end"] == r["line_start"]
                                     else "-%d" % r["line_end"]),
            "quote": r["quote"], "content_words": len(q),
            "matched_task_ids": [best_id] if hit else [],
            "best_item": best_id, "best_ratio": round(best, 4),
            "match_method": "containment" if hit else "none"})
    total = len(matrix)
    matched = sum(1 for m in matrix if m["matched_task_ids"])
    p0 = [m for m in matrix if m["scope"] == "P0"]
    p0m = sum(1 for m in p0 if m["matched_task_ids"])
    summary = {
        "parsed_total": 0, "coverage_pct": None,
        "inferred_total": total, "inferred_dropped_at_emission": dropped,
        "matched_union": matched,
        "coverage_pct_union": round(matched / total, 4) if total else None,
        "unmapped_requirements_union": [m["requirement_id"] for m in matrix
                                        if not m["matched_task_ids"]],
        "S_dev_density": round((total - matched) / total, 4) if total else None,
        "p0_scope": {"total": len(p0), "matched": p0m,
                     "coverage_pct": round(p0m / len(p0), 4) if p0 else None,
                     "unmapped": [m["requirement_id"] for m in p0
                                  if not m["matched_task_ids"]]},
        "deferred_scope_P1_P3": {
            "total": total - len(p0), "matched": matched - p0m},
        "coverage_degraded": "parsed-sparse" if total > 0 else None,
        "threshold": THRESHOLD}
    json.dump({"summary": summary, "matrix": matrix}, open(a.out, "w"), indent=1)
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
