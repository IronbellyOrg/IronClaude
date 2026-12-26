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
    (25, None, None),
    (26, None, None),
    (27, None, None),
    (29, None, None),
    (45, None, None),
    (46, None, None),
    (54, None, None),
    (55, None, None),
    (56, None, None),
    (57, None, None),
    (61, "Never run the installer", "real `~/.claude`."),
    (61, "Every run and every test", "is imported."),
    (61, "Never run `superclaude install`", "at all."),
    (62, "`superclaude install`, `update` and `doctor`", "on this machine."),
    (62, "No test uses the network", "`claude` program."),
    (63, "run the new tests before the fix", "pull request."),
    (64, "New tests go in new files", "where possible."),
    (64, "Nobody edits", "`tests/unit/test_cli_install.py`"),
    (65, None, None),
    (66, "Merge `origin/integration`", "before each commit"),
    (67, None, None),
    (68, None, None),
    (69, None, None),
    (78, "Issue 1785 also changes", "pull request open."),
    (94, "This deliverable goes first", "after it."),
    (98, "Here each installer", "missing warning."),
    (109, "A scaffold target is refused when", "is true."),
    (131, "The test `test_scaffold_refuses_a_link_into_the_claude_folder` has four cases", "has four cases"),
    (136, "Each case records every path under `.claude/`", "does not exist."),
    (137, "the failing-first run shows seven failing cases", "five passing ones."),
    (138, "The Goal, the Constraints and the changelog entry state the limit of the check", "is not checked."),
    (141, "Then delete `~/.codegraph/current`", "`fresh` false."),
    (141, "A second `cg.acquire(run)` succeeds", "holds the launcher path."),
    (141, "Last, set `fresh` false", "`bin/codegraph`."),
    (143, "set `other = row.victims(target)[-1]`", "before the plain install."),
    (143, "the list under the note holds exactly", "the count says 2"),
    (145, "the test asserts that `.dev/superclaude/context-audit.md` does not exist", "before and after"),
    (147, "When the receipt as read was not `complete`", "left as it is."),
    (149, "no test writes outside `tmp_path`", "none uses the network."),
    (153, "The by-hand command's `HOME` is that seeded home", "before and after"),
    (154, "`tests/cli/test_init_lite.py` and `tests/cli/test_install_keep.py` each gain", "names it."),
    (155, "the same command without `--scaffold`", "writes the report."),
    (159, "the \"Skipped\" block", "`:101-106`."),
    (161, "The plan states this reason", "reason."),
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
