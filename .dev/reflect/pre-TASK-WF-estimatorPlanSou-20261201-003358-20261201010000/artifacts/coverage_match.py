"""Deterministic coverage matcher of refs/coverage-mapping.md (Pass 1 regex, Pass 2 containment rule).

Usage: coverage_match.py <spec> <tasklist> <inferred-rows.json> <out-dir>
No LLM, no network. Writes coverage.json and coverage-matrix.md into <out-dir>.
"""
import json
import re
import sys
from pathlib import Path

STOP = set(
    "a an the and or but nor if so as of in on at by for to from with without into onto over under up down out off "
    "is are was were be been being am do does did done has have had having will would shall should can could may "
    "might must it its this that these those there their them they we our you your he she his her not no than then "
    "which who whom whose what when where while also only each every any all both such per via".split()
)
ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")


def words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.casefold()) if w not in STOP}


def main(spec_p, plan_p, rows_p, out_d):
    spec_lines = Path(spec_p).read_text(encoding="utf-8").splitlines()
    plan = Path(plan_p).read_text(encoding="utf-8")
    rows = json.loads(Path(rows_p).read_text(encoding="utf-8"))
    out = Path(out_d)

    # Pass 1: labelled ids outside fenced code
    parsed, fenced = [], False
    for n, line in enumerate(spec_lines, 1):
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            parsed += [(m, n) for m in ID_REGEX.findall(line)]
    # tasklist items
    tasks = []
    for m in re.finditer(r"^## Task (\d+): (.*?)(?=^## |\Z)", plan, re.M | re.S):
        tasks.append((int(m.group(1)), m.group(0)))
    task_words = {n: words(t) for n, t in tasks}

    # validate quotes (verbatim, within the cited line)
    problems = []
    for r in rows:
        if r["quote"] not in spec_lines[r["line"] - 1]:
            problems.append(f"{r['id']}: quote not on line {r['line']}")
    if problems:
        print("INVALID ROWS:", *problems, sep="\n  ")
        return 2

    matrix = []
    for r in rows:
        q = words(r["quote"])
        scored = sorted(((len(q & task_words[n]) / len(q), n) for n, _ in tasks), key=lambda x: (-x[0], x[1]))
        best_ratio, best_task = scored[0]
        hit = best_ratio >= 0.6
        matrix.append({
            "requirement_id": r["id"], "source": "inferred", "line": r["line"], "quote": r["quote"],
            "matched_task_ids": [best_task] if hit else [], "match_method": "containment" if hit else "none",
            "best_ratio": round(best_ratio, 3), "best_task": best_task,
            "runner_up": [round(scored[1][0], 3), scored[1][1]],
        })
    total = len(matrix)
    matched = sum(1 for m in matrix if m["match_method"] != "none")
    unmapped = [m["requirement_id"] for m in matrix if m["match_method"] == "none"]
    summary = {
        "parsed_total": len(parsed), "parsed_ids": parsed, "inferred_count": total,
        "coverage_pct": None if not parsed else None, "coverage_pct_union": round(matched / total, 4),
        "matched_count": matched, "total_count": total, "unmapped_requirements_union": unmapped,
        "S_dev_density": round((total - matched) / total, 4), "task_count": len(tasks),
        "coverage_degraded": "parsed-sparse" if total > len(parsed) else None,
    }
    (out / "coverage.json").write_text(json.dumps({"summary": summary, "matrix": matrix}, indent=1) + "\n", encoding="utf-8")
    lines = ["| id | source | spec line | match | tasks | best ratio (task) | runner-up |", "|---|---|---|---|---|---|---|"]
    for m in matrix:
        lines.append(
            f"| {m['requirement_id']} | inferred | source.md:{m['line']} | {m['match_method']} | "
            f"{', '.join(map(str, m['matched_task_ids'])) or '-'} | {m['best_ratio']} (Task {m['best_task']}) | "
            f"{m['runner_up'][0]} (Task {m['runner_up'][1]}) |"
        )
    (out / "coverage-matrix.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:5]))
