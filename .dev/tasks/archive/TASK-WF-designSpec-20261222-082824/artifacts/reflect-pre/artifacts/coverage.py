"""Deterministic UC-1 coverage matcher (refs/coverage-mapping.md; D13 two-pass).

Pass 1 (parsed IDs) and the matching loop are pure string arithmetic: no model
is called here. Pass 2 rows come from pass2-inferred.json (quote + citation).
Usage: uv run python -I coverage.py <package-dir> <output-artifacts-dir>
"""
import json
import pathlib
import re
import sys

ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
STOP = set(
    "a an the and or but nor so yet for of in on at to from by with without into onto over under "
    "as is are was were be been being am do does did done have has had having will would shall "
    "should can could may might must this that these those it its their there then than if else "
    "not no each every any all per via up out about after before between within".split()
)


def words(text):
    toks = re.findall(r"[a-z0-9_]+", text.casefold())
    return {t for t in toks if t not in STOP and len(t) > 1}


def strip_fences(text):
    out, fence = [], None
    for line in text.splitlines():
        m = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if m:
            fence = None if fence == m.group(1)[0] else (fence or m.group(1)[0])
            out.append("")
            continue
        out.append("" if fence else line)
    return out


def main(pkg, art):
    pkg, art = pathlib.Path(pkg), pathlib.Path(art)
    plan = (pkg / (pkg.name + ".md")).read_text(encoding="utf-8")
    src_lines = (pkg / "source.md").read_text(encoding="utf-8").splitlines()
    visible = strip_fences("\n".join(src_lines))
    parsed = []
    for line in visible:
        for tok in ID_REGEX.findall(line):
            if tok not in parsed:
                parsed.append(tok)
    plan_vis = strip_fences(plan)
    tasks = {}
    current = None
    for line in plan_vis:
        m = re.match(r"^## Task (\d+):", line)
        if m:
            current = "Task " + m.group(1)
            tasks[current] = [line]
        elif re.match(r"^## ", line):
            current = None
        elif current:
            tasks[current].append(line)
    task_text = {k: "\n".join(v) for k, v in tasks.items()}
    rows = []
    for rid in parsed:
        hit = [k for k, t in task_text.items() if re.search(r"\b" + re.escape(rid) + r"\b", t)]
        rows.append({"requirement_id": rid, "source": "parsed",
                     "matched_task_ids": sorted(hit, key=lambda s: int(s.split()[1])),
                     "match_method": "exact" if hit else "none"})
    inferred = json.loads((art / "pass2-inferred.json").read_text(encoding="utf-8"))
    dropped_invalid = []
    for r in inferred:
        line_no = r.get("line")
        quote = r.get("quote", "")
        if not quote or not isinstance(line_no, int) or quote not in src_lines[line_no - 1]:
            dropped_invalid.append(r.get("id"))
            continue
        qw = words(quote)
        best, best_ratio = None, 0.0
        for k, t in task_text.items():
            ratio = len(qw & words(t)) / len(qw) if qw else 0.0
            if ratio > best_ratio:
                best, best_ratio = k, ratio
        ok = best is not None and best_ratio >= 0.6
        rows.append({"requirement_id": r["id"], "source": "inferred", "quote": quote,
                     "citation": r["citation"], "matched_task_ids": [best] if ok else [],
                     "match_method": "containment" if ok else "none",
                     "ratio": round(best_ratio, 4), "best_task": best})
    parsed_rows = [r for r in rows if r["source"] == "parsed"]
    inf_rows = [r for r in rows if r["source"] == "inferred"]
    matched_parsed = sum(1 for r in parsed_rows if r["matched_task_ids"])
    matched_all = sum(1 for r in rows if r["matched_task_ids"])
    summary = {
        "parsed_count": len(parsed_rows), "inferred_count": len(inf_rows),
        "dropped_invalid_inferred": dropped_invalid,
        "coverage_pct": round(matched_parsed / len(parsed_rows), 4) if parsed_rows else None,
        "coverage_pct_union": round(matched_all / len(rows), 4) if rows else None,
        "unmapped_requirements": [r["requirement_id"] for r in parsed_rows if not r["matched_task_ids"]],
        "unmapped_requirements_union": [r["requirement_id"] for r in rows if not r["matched_task_ids"]],
        "coverage_degraded": "parsed-sparse" if len(inf_rows) > len(parsed_rows) else None,
        "total_tasks": len(task_text),
        "task_covers_lines": {k: re.findall(r"REQ-\d+", " ".join(l for l in v if l.startswith("Covers:")))
                              for k, v in tasks.items()},
    }
    unmapped_u = len(summary["unmapped_requirements_union"])
    summary["S_dev_density"] = round(min(1.0, unmapped_u / len(rows)), 4) if rows else None
    (art / "coverage-matrix.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1),
                                              encoding="utf-8")
    print(json.dumps(summary, indent=1))


main(sys.argv[1], sys.argv[2])
