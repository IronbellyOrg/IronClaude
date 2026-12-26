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
    (15, None, None),
    (19, None, None),
    (20, None, None),
    (21, None, None),
    (22, None, None),
    (23, None, None),
    (24, None, None),
    (26, None, None),
    (32, None, None),
    (36, None, None),
    (38, "It counts only when", "talks to the server)."),
    (42, None, None),
    (43, None, None),
    (44, None, None),
    (46, None, None),
    (52, "Before any key code is written", "environment values."),
    (52, "Show that the server receives", "from loading."),
    (52, "Record the Claude Code", "version."),
    (54, None, None),
    (56, "Only the key change stops", "stay as they are."),
    (56, "C-0531 (the key", "to the coordinator."),
    (56, "The rest of this work", "still ships."),
    (60, None, None),
    (66, None, None),
    (67, None, None),
    (68, None, None),
    (69, None, None),
    (70, None, None),
    (71, None, None),
    (72, None, None),
    (76, "**A dry run returns success", "what is missing."),
    (77, None, None),
    (78, None, None),
    (79, "After this change they cannot", "pull request."),
    (81, None, None),
    (85, "`_run_command` (", "list directly."),
    (87, "The function returns exit code 127", "at start."),
    (88, "The second function that starts programs", "stays"),
    (89, None, None),
    (95, None, None),
    (96, None, None),
    (97, None, None),
    (98, None, None),
    (99, "The message says to keep", "Claude Code starts"),
    (106, None, None),
    (107, "First move its one unique line", "file header."),
    (128, None, None),
    (129, None, None),
    (130, None, None),
    (131, None, None),
    (141, None, None),
    (142, None, None),
    (143, None, None),
    (144, None, None),
    (145, None, None),
    (146, None, None),
    (147, None, None),
    (148, None, None),
    (149, None, None),
    (150, None, None),
    (151, None, None),
    (152, None, None),
    (153, None, None),
    (154, None, None),
    (155, None, None),
    (156, None, None),
    (157, None, None),
    (158, None, None),
    (162, "Never run the installer", "real `~/.claude`."),
    (162, "Every run and every test", "is imported."),
    (162, "No test uses the network", "`claude` program."),
    (163, None, None),
    (164, "Run the new tests before the fix", "pull request."),
    (165, "New tests go in new files", "where possible."),
    (165, "Nobody edits", "`tests/unit/test_cli_install.py`"),
    (166, "When a later deliverable", "pull request."),
    (167, "Merge `origin/integration`", "before each commit"),
    (168, None, None),
    (169, None, None),
    (181, None, None),
    (200, None, None),
    (204, "Add to this part's plan", "stays a follow-up."),
    (215, None, None),
    (219, "Whether it may be run", "that step is run"),
    (219, "the plan must make the proof", "cannot be run."),
]
# The list above is the copied part 05 run's; this run's source (issue 1766, part 10) has these requirement lines.
ROWS = [(n, None, None) for n in (17, 19, 22, 23, 24, 25, 29, 31, 34, 35, 36, 37, 41, 44, 45, 46, 50, 52, 57, 58, 59, 60, 61, 65, 66, 67, 68, 69, 70, 71, 75, 79)]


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
