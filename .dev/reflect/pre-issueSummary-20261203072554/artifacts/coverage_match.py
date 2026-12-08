"""Pass-2 inferred rows: verify quote-pins and run the deterministic containment match (D13)."""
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

# (id, spec line number, verbatim quote)
ROWS = [
    ("INF-001", 11, "the substring marker comparison in the sweep detector"),
    ("INF-002", 11, "the loose and one-time C5 `sleep 240` check"),
    ("INF-003", 11, "the automation timing window that lets spend escape the budget"),
    ("INF-004", 11, "make the test coordinator print the `[ASK-RELAY]` line"),
    ("INF-005", 11, "run the paid cases C1 to C6 to a recorded PASS or FAIL"),
    ("INF-006", 11, "so work starts from integration"),
    ("INF-007", 11, "The owner comment lifts the budget cap (unlimited budget for this issue's paid runs)."),
    ("INF-008", 18, 'needs the "Use A" vs "Use A or B?" test'),
    ("INF-009", 22, "where tests for findings 2 to 4 belong without paid spend"),
    ("INF-010", 7, "the open question of how the test coordinator prints the `[ASK-RELAY]` line must be decided before any paid rerun"),
]

# task items = each "## Task N" section
parts = re.split(r"(?m)^(?=## Task \d+:)", plan)
tasks = {}
for p in parts:
    m = re.match(r"## Task (\d+):", p)
    if m:
        tasks["Task " + m.group(1)] = p


def words(text):
    toks = re.findall(r"[a-z0-9_`\[\]-]+", text.casefold())
    out = set()
    for t in toks:
        t = t.strip("`[]-")
        if t and t not in STOP:
            out.add(t)
    return out


# containment is by content word; compare case-folded text tokens with identical normalisation
task_words = {k: words(v) for k, v in tasks.items()}
task_text = {k: v.casefold() for k, v in tasks.items()}
result = []
for rid, line, quote in ROWS:
    pinned = quote in spec[line - 1]
    w = words(quote)
    best = ("none", 0.0)
    for k in tasks:
        hit = sum(1 for x in w if x in task_words[k] or x in task_text[k])
        ratio = hit / len(w) if w else 0.0
        if ratio > best[1] + 1e-9:
            best = (k, ratio)
    ok = best[1] >= 0.6
    result.append(
        {
            "requirement_id": rid,
            "source": "inferred",
            "citation": f"source.md:{line}",
            "quote_pinned": pinned,
            "content_words": len(w),
            "best_task": best[0] if ok else None,
            "ratio": round(best[1], 4),
            "match_method": "containment" if ok else "none",
        }
    )
matched = sum(1 for r in result if r["match_method"] == "containment")
print(json.dumps({"rows": result, "matched": matched, "total": len(result), "coverage_pct_union": round(matched / len(result), 4)}, indent=1))
