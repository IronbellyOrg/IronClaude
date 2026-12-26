"""Step 3B.0: write the two reviewer briefs from files on disk (verbatim excerpts)."""
import re
import sys

out = sys.argv[1]
root = "/home/coder/workspaces/worktrees/IronClaude/issue-1418"
pkg = ".dev/tasks/to-do/TASK-WF-issueSummary-20261226-012023"
plan = f"{pkg}/TASK-WF-issueSummary-20261226-012023.md"
spec = f"{pkg}/source.md"
card = open(f"{out}/t1-card.md").read()

LINE = (
    'End your card with the exact heading line "## Findings block" (not "## Findings"), then one '
    'fenced findings-v2 block (the code fence\'s label is exactly "findings-v2", never "json"): JSON '
    "lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or "
    "MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of "
    "contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "
    '"reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and '
    "citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end "
    'and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":'
    '"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],'
    '"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add '
    "a reviewer_model_self_report line stating the model you are running as in one line."
)


def section(name):
    m = re.search(rf"(?ms)^## {re.escape(name)}\n(.*?)(?=^## |\Z)", card)
    return f"### {name}\n\n{m.group(1).strip()}\n"


def hunk(path, a=None, b=None, lang="markdown"):
    lines = open(f"{root}/{path}").read().splitlines()
    a = a or 1
    b = b or len(lines)
    body = "\n".join(lines[a - 1 : b])
    fence = "~~~~"
    return f"### {path}:{a}-{b}\n\n{fence}{lang}\n{body}\n{fence}\n"


RUN = (
    "codegraph run state: index_state=fresh checked_at=2026-12-26T00:31:23Z "
    f"worktree_root={root} projectPath={root}"
)
COMMON = [
    hunk(plan),
    hunk(f"{pkg}/artifacts/guide-section-draft.md"),
    hunk("src/superclaude/core/HOW-WE-WORK.md", 410, 418),
    hunk("tests/core/test_how_we_work_worktree_policy.py", 19, 233, "python"),
    hunk("CLAUDE.md", 126, 156),
    hunk("tests/core/test_project_claude_md_absolute_rules.py", 28, 110, "python"),
    hunk("tests/skills/test_issue_protocol.py", 2816, 2842, "python"),
    hunk("src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md", 13, 34),
]
COV = """| Requirement | Tasks | Method | Source |
|---|---|---|---|
| REQ-1418001 | Task 2 | exact | parsed |
| REQ-1418002 | Tasks 3, 4, 5 | exact | parsed |
| REQ-1418003 | Tasks 5, 6 | exact | parsed |
| REQ-1418004 | Task 7 | exact | parsed |
| REQ-1418005 | Task 8 | exact | parsed |
| REQ-1418006 | Task 9 | exact | parsed |
| REQ-1418007 | Tasks 1, 9 | exact | parsed |
| REQ-1418008 | Tasks 2, 5, 9 | exact | parsed |
| INF-001 (source.md:43, keep the guide section as the one place) | Task 2 | containment 0.750 | inferred |
| INF-002 (source.md:43, other files point to it, old prefixes dropped) | Task 3 | containment 0.733 | inferred |
| INF-003 (source.md:43, skills warn, other instructions refer to the rule) | none | none 0.529 | inferred |
| INF-004 (source.md:43, one small test) | none | none 0.583 | inferred |
| INF-005 (source.md:61, claim worktree name kept unchanged) | Task 7 | containment 0.833 | inferred |
| INF-006 (source.md:93, refresh the one checksum as a written exception) | Task 7 | containment 0.667 | inferred |
| INF-007 (source.md:94, no edit inside the locked CLAUDE.md section; list not headed "exceptions") | none | none 0.481 | inferred |
| INF-008 (source.md:95, at most 61 bytes added to CLAUDE.md, run that test) | Task 3 | containment 0.650 | inferred |
| INF-009 (source.md:96, excused range reaches the last task that adds a pointer) | none | none 0.545 | inferred |
| INF-010 (source.md:97, both stop-and-ask states stay) | none | none 0.524 | inferred |
| INF-011 (source.md:101, name who runs lint, formatting and the whole-diff review) | none | none 0.364 | inferred |
"""
HEAD = (
    "# Reviewer brief: reviewer-{n} (persona: {persona})\n\n"
    "You review a plan before it is carried out (pre-execution review). The plan is the first "
    "grounding hunk; the document it must satisfy is `" + spec + "`. You are read-only: run nothing, "
    "change nothing. Look for concrete defects in the plan (a missing requirement, a contradiction, an "
    "acceptance check that cannot pass, a wrong statement about a file) and give evidence by file and "
    "line. A review with no finding is valid: then say what you checked. Paths are relative to "
    + root
    + ". {extra}\n\n"
)
PERSONAS = {
    1: ("analyzer", ["Root cause and deviation candidates", "Structure and risk"], "", COMMON),
    2: (
        "qa",
        ["Coverage and acceptance", "Recommendations"],
        "Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any "
        "requirement-bearing span absent from the matrix (parsed or inferred) as a finding.",
        [hunk(spec)] + COMMON,
    ),
}
for n, (persona, secs, extra, hunks) in PERSONAS.items():
    text = HEAD.format(n=n, persona=persona, extra=extra)
    text += "## T1 card excerpt\n\n" + "\n".join(section(s) for s in secs) + "\n" + LINE + "\n\n"
    text += "## Grounding hunks\n\n" + RUN + "\n\n" + "\n".join(hunks) + "\n"
    text += "## Coverage slice\n\n" + COV
    open(f"{out}/reviewer-briefs/reviewer-{n}.md", "w").write(text)
    print(n, persona, len(text.splitlines()))
