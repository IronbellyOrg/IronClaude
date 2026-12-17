"""Pass-2 inferred rows for the regenerated plan: pin each quote to its source line, then run the
deterministic containment match (D13). Word matching follows refs/coverage-mapping.md: case-fold,
stopwords removed, a row matches the single task item that holds >= 0.6 of its content words."""
import json
import re
import sys
from pathlib import Path

pkg = Path(sys.argv[1])
spec = (pkg / "source.md").read_text().splitlines()
plan = (pkg / f"{pkg.name}.md").read_text()

STOP = set(
    "a an the and or but nor of in on at to for from by with as into onto than that this these those is are was were be been being "
    "it its their his her our your has have had do does did will would can could may might must shall should not no so if then "
    "which who whom whose when where while per via only also each any all both up out over under about after before until".split()
)

QUOTES = [
    "the substring marker comparison in the sweep detector",
    "the loose and one-time C5 `sleep 240` check",
    "the automation timing window that lets spend escape the budget",
    "make the test coordinator print the `[ASK-RELAY]` line",
    "run the paid cases C1 to C6 to a recorded PASS or FAIL",
    "so work starts from integration",
    "The owner comment lifts the budget cap (unlimited budget for this issue's paid runs).",
    'needs the "Use A" vs "Use A or B?" test',
    "where tests for findings 2 to 4 belong without paid spend",
    "the open question of how the test coordinator prints the `[ASK-RELAY]` line must be decided before any paid rerun",
    "The fix: assert two conditions.",
    "size it longer than 300 s plus the worker lag plus the margin (about 540 s) with an explicit Bash timeout of at most 600000 ms in the prompt",
    "compare the first line of the marker's body (the text after `DECISION NEEDED:`) with the first line of the Bash question",
    "make `ADMIT_USD` and `ADMIT_CALLS` overridable too (or derived from the raised caps)",
    "or a search of the global `automations list` for `ironclaude-ask-net-c5-*`",
    "acceptance requires PASS or FAIL for each of C1 to C6",
    "Match the sleep followed by end of command, whitespace, `&&` or `;`",
    "The new plan states that the owner's approval of this plan is that decision",
    "Name the rerun (a new process for the halted cases), the carry-over variables, and whether the reported cost and call totals are per attempt or cumulative.",
    "State one behaviour: raise a `ValueError` naming the variable",
    "set the variable to the absolute path of this package's `artifacts/paid-run` directory",
]

parts = re.split(r"(?m)^(?=## Task \d+:)", plan)
tasks = {}
for p in parts:
    m = re.match(r"## Task (\d+):", p)
    if m:
        tasks["Task " + m.group(1)] = p


def words(text):
    out = set()
    for t in re.findall(r"[a-z0-9_`\[\]-]+", text.casefold()):
        t = t.strip("`[]-")
        if t and t not in STOP:
            out.add(t)
    return out


task_words = {k: words(v) for k, v in tasks.items()}
task_text = {k: v.casefold() for k, v in tasks.items()}
rows = []
for n, quote in enumerate(QUOTES, start=1):
    line = next((i for i, s in enumerate(spec, start=1) if quote in s), None)
    w = words(quote)
    best = ("none", 0.0)
    for k in tasks:
        hit = sum(1 for x in w if x in task_words[k] or x in task_text[k])
        ratio = hit / len(w) if w else 0.0
        if ratio > best[1] + 1e-9:
            best = (k, ratio)
    ok = best[1] >= 0.6
    rows.append(
        {
            "requirement_id": f"INF-{n:03d}",
            "source": "inferred",
            "citation": f"source.md:{line}",
            "quote_pinned": line is not None,
            "content_words": len(w),
            "best_task": best[0] if ok else None,
            "ratio": round(best[1], 4),
            "match_method": "containment" if ok else "none",
        }
    )
matched = sum(1 for r in rows if r["match_method"] == "containment")
print(json.dumps({"rows": rows, "matched": matched, "total": len(rows), "coverage_pct_union": round(matched / len(rows), 4)}, indent=1))
