"""Step 1B.0 coverage map for this reflect run (UC-1).

Pass 1: ID_REGEX over the spec outside code fences.
Pass 2: rows listed in ROWS, each cut verbatim from one spec line (start..end markers).
Matching: containment rule of refs/coverage-mapping.md (>= 0.6 of content words in one task).
Run: uv run python coverage.py <spec> <tasklist> <out-dir>
"""
import json
import re
import sys

ID_REGEX = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
STOP = set(
    "a an the and or but nor so yet if then else of in on at to from by with without for as into "
    "onto over under between is are was were be been being am do does did has have had can could "
    "will would shall should may might must that this these those it its not no than".split()
)
# (line, start marker or None for whole line, end marker or None)
ROWS = [
    (28, "Move it into the pinned marketplace", "40-character `sha`."),
    (28, "The default key becomes", "@ironclaude`."),
    (28, "Remove the old plugin key", "from the defaults."),
    (30, "Add one line", "that map."),
    (34, None, None),
    (35, None, None),
    (36, None, None),
    (37, None, None),
    (39, "So whenever both ids are on", "remove understand-anything`."),
    (41, "The notice is printed before that return", "both copies are on."),
    (41, "A test checks", "second run."),
    (43, "Checking it is the first step", "stop and report."),
    (47, "The person or agent doing it", "in the pull request."),
    (47, "Keep the field order", "`ref`, `sha`"),
    (48, None, None),
    (49, None, None),
    (50, None, None),
    (58, None, None),
    (63, None, None),
    (64, None, None),
    (65, None, None),
    (66, None, None),
    (74, None, None),
    (75, None, None),
    (76, None, None),
    (77, None, None),
    (78, None, None),
    (80, None, None),
    (83, "Never run the installer", "real `~/.claude`."),
    (83, "Every run and every test uses a temporary HOME", "is imported."),
    (83, "Never run `superclaude install`", "at all."),
    (84, "No test uses the network", "`claude` program."),
    (85, "Failing first:", "pull request."),
    (86, "Nobody edits `tests/unit/test_cli_install.py`", "open issues name"),
    (87, "When a later deliverable", "in the pull request."),
    (88, "Merge `origin/integration`", "before each commit"),
    (89, None, None),
    (90, None, None),
    (94, "The check described", "anything is built."),
    (118, "The owner's answer on it is pending", "leave that line alone."),
    (119, None, None),
    (120, None, None),
]


def words(text):
    return {w for w in re.findall(r"[a-z0-9_]+", text.casefold()) if w not in STOP}


def main(spec_path, plan_path, out_dir):
    spec = open(spec_path, encoding="utf-8").read().split("\n")
    plan = open(plan_path, encoding="utf-8").read()
    in_fence, parsed = False, []
    for line in spec:
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            parsed += ID_REGEX.findall(line)
    tasks = {}
    for m in re.finditer(r"^## Task (\d+):.*?(?=^## |\Z)", plan, flags=re.S | re.M):
        tasks["Task " + m.group(1)] = words(m.group(0))
    constraints = words(re.search(r"^## Constraints.*?(?=^## )", plan, flags=re.S | re.M).group(0))
    rows = []
    for n, (line_no, start, end) in enumerate(ROWS, 1):
        line = spec[line_no - 1]
        if start is None:
            quote = line.strip()
        else:
            i = line.index(start)
            quote = line[i : line.index(end, i) + len(end)]
        w = words(quote)
        best, ratio = max(((t, len(w & tw) / len(w)) for t, tw in tasks.items()), key=lambda x: x[1])
        rows.append(
            {
                "requirement_id": f"INF-{n:03d}",
                "source": "inferred",
                "citation": f"{spec_path}:{line_no}",
                "quote": quote,
                "matched_task_ids": [best] if ratio >= 0.6 else [],
                "match_method": "containment" if ratio >= 0.6 else "none",
                "best_task": best,
                "best_ratio": round(ratio, 2),
                "constraints_ratio": round(len(w & constraints) / len(w), 2),
            }
        )
    matched = sum(1 for r in rows if r["matched_task_ids"])
    summary = {
        "parsed_ids": parsed,
        "parsed_count": len(parsed),
        "inferred_count": len(rows),
        "total_tasks": len(tasks),
        "coverage_pct": None,
        "coverage_pct_union": round(matched / len(rows), 4),
        "unmapped_requirements": [],
        "unmapped_requirements_union": [r["requirement_id"] for r in rows if not r["matched_task_ids"]],
        "S_dev_density": round(1 - matched / len(rows), 4),
        "coverage_degraded": "parsed-sparse" if len(rows) > len(parsed) else None,
    }
    json.dump({"summary": summary, "rows": rows}, open(out_dir + "/coverage-matrix.json", "w"), indent=1)
    with open(out_dir + "/inferred-requirements.md", "w", encoding="utf-8") as f:
        f.write("| INF id | Verbatim quote | Citation (file:line) | Match result |\n|---|---|---|---|\n")
        for r in rows:
            q = r["quote"].replace("|", "\\|")
            res = (r["matched_task_ids"][0] if r["matched_task_ids"] else "none") + f" (best {r['best_task']} {r['best_ratio']}; constraints {r['constraints_ratio']})"
            f.write(f"| {r['requirement_id']} | {q} | {r['citation']} | {res} |\n")
    print(json.dumps(summary, indent=1))
    for r in rows:
        print(r["requirement_id"], r["citation"].rsplit(":", 1)[1], r["match_method"], r["best_task"], r["best_ratio"], r["constraints_ratio"])


if __name__ == "__main__":
    main(*sys.argv[1:4])
