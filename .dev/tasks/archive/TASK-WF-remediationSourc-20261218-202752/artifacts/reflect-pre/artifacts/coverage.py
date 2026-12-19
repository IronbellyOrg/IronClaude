"""Pass-2 rows + containment matching (reflect step 1B.0); run: uv run python -I coverage.py"""
import json
import os
import re

PKG = "/home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752"
OUT = PKG + "/artifacts/reflect-pre/artifacts"
SPEC_REL = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/source.md"
spec = open(PKG + "/source.md", encoding="utf-8").read().split("\n")
plan = open(PKG + "/TASK-WF-remediationSourc-20261218-202752.md", encoding="utf-8").read()

# Pass 1: ID_REGEX over spec outside fences
ID_RE = re.compile(r"\b(R-\d+|REQ-\d+|SPEC-\d+|T-\d+)\b")
fenced = False
parsed = []
for line in spec:
    if line.strip().startswith("```"):
        fenced = not fenced
        continue
    if not fenced:
        parsed += ID_RE.findall(line)

# Pass 2 rows: (id, 1-based spec line, start marker, end marker); quote = text from start through end, same line
ROWS = [
    ("INF-001", 34, "A transcript with one marker question", "sends exactly one message for it"),
    ("INF-002", 35, "A person's reply between two equal", "stay two asks."),
    ("INF-003", 36, "A question in a session whose last activity", "never as reply_observed"),
    ("INF-004", 36, "the new tests carry the word stale", "is not sent twice."),
    ("INF-005", 37, "At exactly 72 hours", "the ask is not expired."),
    ("INF-006", 38, "Three ticks of the decision-ledger forward reader", "gives two."),
    ("INF-007", 39, "The test tests/sweep/test_asks.py test", "names the earliest bad copy"),
    ("INF-008", 39, "tests/sweep/test_report.py, tests/sweep/test_relay_contract.py", "carry the new expired key."),
    ("INF-009", 40, "The change is limited to the files listed under Files", "make verify-sync)."),
    ("INF-010", 41, "The diff stays under 400 changed lines", "say so in the pull request description."),
    ("INF-011", 11, "Only marker asks are merged", "dispatch, selection and file asks are not"),
    ("INF-012", 12, "`send` skips expired pending rows", "lists them in `summary[\"expired\"]`."),
    ("INF-013", 13, "The skipped ask writes no `asked` event", "the old pending view stays waiting."),
    ("INF-014", 12, "The text report keeps the ask in its table", "`Ask coverage unknown`."),
    ("INF-015", 12, "In src/superclaude/cli/sweep/contract.py add", "to `CONSUMED_FIELDS`."),
    ("INF-016", 65, "The new plan states that at sweep level", "its tests assert each at its own level."),
    ("INF-017", 66, "The new plan lists them in its Constraints:", "the limits listed under the Medium findings below."),
    ("INF-018", 70, "The plan says so in its Constraints", "pull request description duties."),
    ("INF-019", 71, "the plan measures the diff.", "before the decision-ledger guard task starts."),
    ("INF-020", 72, "the full checks (make test", "tests/asks/test_decision_view.py)."),
    ("INF-021", 73, "the test \"five equal marker copies relay one message\"", "with a fake sender."),
    ("INF-022", 74, "the guard task has a fourth test", "for the first ask."),
    ("INF-023", 75, "the first task states this as a `shortcut:` comment", "names it."),
    ("INF-024", 76, "the guard task states that two-writer limit", "`shortcut:` comment."),
    ("INF-025", 77, "The key of a marker ask is its normalised block", "the repairs link is kept;"),
    ("INF-026", 78, "`own_project_asks` and `expired_rows` use one strict check", "closed or skipped too;"),
    ("INF-027", 79, "the new tests are named by test id", "the run command lists those ids,"),
    ("INF-028", 80, "the first task also tests that an empty question block never merges", "stay separate."),
    ("INF-029", 81, "one test feeds a real sweep payload", "`summary[\"expired\"]`."),
    ("INF-030", 85, "M24: the optional `check` skip is dropped", "already closed the expired rows)."),
]
rows = []
for rid, ln, a, b in ROWS:
    text = spec[ln - 1]
    i = text.find(a)
    j = text.find(b, i)
    ok = i >= 0 and j >= 0
    quote = text[i : j + len(b)] if ok else None
    rows.append({"id": rid, "line": ln, "quote": quote, "quote_valid": ok and len(quote.split(". ")) <= 2})

# tasklist items = Task sections
parts = re.split(r"(?m)^## (?=Task \d+:)", plan)[1:]
items = {}
for p in parts:
    m = re.match(r"Task (\d+):", p)
    items["Task %s" % m.group(1)] = p.casefold()

STOP = set("a an the and or but nor of in on at to for from by with without as is are was were be been being it its this that "
           "these those then than so if not no only also each every any all one into per via has have had will would should can "
           "may must does do did there their them they which who whom what when where while after before between over under "
           "up out off both either other such same more most".split())


def words(t):
    return {w for w in re.findall(r"[a-z0-9_]+", t.casefold()) if w not in STOP}


matrix = []
for r in rows:
    if not r["quote_valid"]:
        matrix.append({**r, "source": "inferred", "dropped": "invalid quote", "match": "none", "tasks": [], "ratio": 0})
        continue
    w = words(r["quote"])
    best, bt = 0.0, None
    for t, body in items.items():
        ratio = len(w & words(body)) / len(w)
        if ratio > best:
            best, bt = ratio, t
    hit = best >= 0.6
    matrix.append({**r, "source": "inferred", "dropped": None, "match": "containment" if hit else "none",
                   "tasks": [bt] if hit else [], "ratio": round(best, 3)})

valid = [m for m in matrix if not m["dropped"]]
matched = [m for m in valid if m["match"] == "containment"]
res = {
    "parsed_count": len(parsed), "inferred_count": len(valid), "union_total": len(valid) + len(parsed),
    "matched_count": len(matched),
    "coverage_pct": None if not parsed else 0,
    "coverage_pct_union": round(len(matched) / len(valid), 4) if valid else None,
    "unmapped_requirements_union": [m["id"] for m in valid if m["match"] == "none"],
    "S_dev_density": round(1 - len(matched) / len(valid), 4) if valid else None,
    "coverage_degraded": "parsed-sparse" if len(valid) > len(parsed) else None,
    "matrix": matrix,
}
with open(OUT + "/coverage-matrix.json", "w", encoding="utf-8") as fh:
    json.dump(res, fh, indent=1)
print({k: v for k, v in res.items() if k != "matrix"})
for m in matrix:
    print(m["id"], m["line"], m["match"], m["tasks"], m["ratio"], m["dropped"] or "")
