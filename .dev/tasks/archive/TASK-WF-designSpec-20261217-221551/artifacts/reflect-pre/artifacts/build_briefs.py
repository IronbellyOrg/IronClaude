"""Wave 3B.0: assemble the two self-contained reviewer briefs from verbatim file ranges. Run: uv run --no-project python -I <this file>."""
import re

ROOT = "/home/coder/workspaces/worktrees/IronClaude/issue-1298"
PKG = ".dev/tasks/to-do/TASK-WF-designSpec-20261217-221551"
OUT = ROOT + "/" + PKG + "/artifacts/reflect-pre"
PLAN = PKG + "/TASK-WF-designSpec-20261217-221551.md"
SRC = PKG + "/source.md"
CARD = OUT + "/reflection-card.yaml"

FINDINGS_LINE = (
    'End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block '
    '(the code fence\'s label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. '
    'Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), '
    'category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", '
    'claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role '
    'plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: '
    '{"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.",'
    '"refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. '
    "After the block add a reviewer_model_self_report line stating the model you are running as in one line."
)
STATE = (
    "codegraph run state: index_state=fresh checked_at=2026-12-17T22:19:38Z "
    "worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1298 "
    "projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1298"
)


def lines_of(path):
    return open(ROOT + "/" + path, encoding="utf-8").read().splitlines()


def hunk(path, a, b, lang):
    body = "\n".join(lines_of(path)[a - 1 : b])
    fence = "`````" if "```" in body else "```"
    return f"### {path}:{a}-{b}\n\n{fence}{lang}\n{body}\n{fence}\n"


def card_slice(keys):
    text = open(CARD, encoding="utf-8").read().splitlines()
    out, keep = [], False
    for ln in text:
        m = re.match(r"^([a-z_]+):", ln)
        if m:
            keep = m.group(1) in keys
        if keep:
            out.append(ln)
    return "\n".join(out)


def matrix_rows(ids=None):
    import json

    d = json.load(open(OUT + "/artifacts/coverage-matrix.json", encoding="utf-8"))
    rows = ["| Requirement | Source | Status | Grounding |", "|---|---|---|---|"]
    for m in d["matrix"]:
        st = "covered" if m["method"] != "none" else "UNMAPPED"
        g = ", ".join(m["tasks"]) if m["tasks"] else f"best {m.get('best','')} {m.get('ratio','')}"
        rows.append(f"| {m['id']} | {m['source']} | {st} | {g} |")
    return "\n".join(rows)


def brief(n, keys, hunks):
    parts = ["## T1 card excerpt\n", "```yaml\n" + card_slice(keys) + "\n```\n", FINDINGS_LINE + "\n",
             "## Grounding hunks\n", STATE + "\n"] + hunks + ["## Coverage slice\n", matrix_rows() + "\n"]
    open(f"{OUT}/reviewer-briefs/reviewer-{n}.md", "w", encoding="utf-8").write("\n".join(parts))


# reviewer 1: analyzer (deviation and root-cause lens); hunks that decide findings F1 to F4
h1 = [
    hunk(PLAN, 30, 75, "markdown"),
    hunk(SRC, 283, 290, "markdown"),
    hunk(PLAN, 157, 178, "markdown"),
    hunk("tests/skills/test_issue_estimate_claim_wiring.py", 213, 229, "python"),
    hunk("src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md", 1, 33, "markdown"),
    hunk(PLAN, 255, 263, "markdown"),
    hunk(PLAN, 289, 297, "markdown"),
    hunk(PLAN, 357, 404, "markdown"),
    hunk(SRC, 341, 349, "markdown"),
]
brief(1, {"mode", "findings", "domains_touched", "S_scope", "S_domains"}, h1)

# reviewer 2: qa (coverage and acceptance lens); the whole spec body is injected (D13), plus plan goal, constraints and the REQ tasks
n_src = len(lines_of(SRC))
h2 = [
    hunk(SRC, 1, n_src, "markdown"),
    hunk(PLAN, 1, 31, "markdown"),
    hunk(PLAN, 110, 135, "markdown"),
    hunk(PLAN, 345, 417, "markdown"),
]
brief(2, {"mode", "coverage", "unmapped_notes", "findings"}, h2)
print("briefs written; spec lines", n_src)
