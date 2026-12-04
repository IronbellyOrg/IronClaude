"""Materialize the three Tier-2 reviewer briefs (second review, scoped re-review of the regenerated plan).
Run: uv run python -I <this file>   (from the repo root)"""

import json
import re
from pathlib import Path

ROOT = Path("/home/coder/workspaces/worktrees/IronClaude/issue-819")
OUT = ROOT / ".dev/reflect/pre-issueWatcherW11R-20261202065600"
PKG = ROOT / ".dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-065326"
SRC = (PKG / "source.md").relative_to(ROOT).as_posix()
PLAN = (PKG / "TASK-WF-issueWatcherW11R-20261202-065326.md").relative_to(ROOT).as_posix()
DIFF = (OUT / "artifacts/plan.diff").relative_to(ROOT).as_posix()
PRIOR = ".dev/reflect/pre-issueWatcherW11R-20261202063418/merged-card.md"
CG = ("codegraph run state: index_state=fresh checked_at=2026-12-02T06:28:44Z "
      f"worktree_root={ROOT} projectPath={ROOT}")


def hunk(path, a, b):
    lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
    lang = "python" if path.endswith(".py") else "markdown"
    return f"### {path}:{a}-{b}\n\n````{lang}\n" + "\n".join(lines[a - 1 : b]) + "\n````\n"


def whole(path):
    n = len((ROOT / path).read_text(encoding="utf-8").splitlines())
    return hunk(path, 1, n)


card = (OUT / "t1-card.md").read_text(encoding="utf-8")


def card_slice(title):
    m = re.search(rf"^## {re.escape(title)}.*?(?=^## |\Z)", card, re.S | re.M)
    return m.group(0).strip()


matrix = json.loads((OUT / "artifacts/coverage-matrix.json").read_text(encoding="utf-8"))


def rows(pred):
    out = ["| Requirement | Source line | Status | Tasks | Method |", "|---|---|---|---|---|"]
    for r in matrix["matrix"]:
        if pred(r):
            name = r["id"] if r["source"] == "parsed" else f'{r["id"]}: {r["quote"][:70]}'
            out.append(f'| {name} | {r["line"]} | {"covered" if r["tasks"] else "UNMAPPED"} | {r["tasks"]} | {r["method"]} |')
    return "\n".join(out)


SCOPE = (
    "This is a scoped re-review. The plan was regenerated after a first review (prior merged card: "
    f"{PRIOR}, 6 blocking findings B1-B6 are listed in {SRC} lines 445-465 as the Revision 1 section). The plan diff against "
    f"the first plan is in {DIFF}. For each of the six prior blocking findings decide `resolved`, `open` or `regressed` by comparing "
    "the defect with the changed text, and grade any NEW finding by the rule below. Do not re-raise the Medium findings M-07..M-15 unless the "
    "new text makes one worse."
)
RETURN = (
    "Return one reflection card in your reply (the orchestrator saves it). Begin with `persona: <persona>`. First list the six prior "
    "blockers B1..B6 with a verdict each (resolved|open|regressed) and one line of evidence with a file:line. Then new findings as "
    "`F<n> [Blocking|Medium|Note] <claim>` with a file:line citation and the consequence (what changes if the text is corrected). "
    "Blocking only for Decision (a named decision, acceptance check or quoted number would change), Missing (a spec-named deliverable absent) "
    "or Safety (data loss, exposure, or acting outside declared scope); say which. Check any file:line you cite by reading it. "
    "A zero-new-finding result is valid if you state what you checked. End with `calibrated self-confidence: <0-1>`."
)
QA_LINE = ("Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span "
           "absent from the matrix (parsed or inferred) as a finding.")

briefs = {
    1: dict(persona="analyzer", card=card_slice("Root cause / deviation section"),
            hunks=[hunk(DIFF, 1, 57), hunk(SRC, 445, 465), hunk("src/superclaude/cli/issue_watch/cycle.py", 1385, 1420),
                   hunk("src/superclaude/cli/issue_watch/cli.py", 120, 190)],
            cov=rows(lambda r: r["source"] == "parsed" or not r["tasks"])),
    2: dict(persona="qa", card=card_slice("Coverage / acceptance section") + "\n\n" + QA_LINE,
            hunks=[hunk(SRC, a, b) for a, b in [(1, 72), (73, 180), (181, 307), (308, 389), (390, 465)]] + [whole(PLAN)],
            cov=rows(lambda r: True)),
    3: dict(persona="refactorer", card=card_slice("Structural / tech-debt section"),
            hunks=[hunk(DIFF, 1, 57), hunk(PLAN, 25, 60), hunk("src/superclaude/cli/issue_watch/record.py", 255, 300),
                   hunk("src/superclaude/cli/issue_watch/record.py", 385, 410)],
            cov=rows(lambda r: any(t in (4, 8, 9, 14) for t in r["tasks"]))),
}

d = OUT / "reviewer-briefs"
d.mkdir(exist_ok=True)
for n, b in briefs.items():
    text = (f"## T1 card excerpt\n\n{b['card']}\n\n{SCOPE}\n\n{RETURN.replace('<persona>', b['persona'])}\n\n"
            f"## Grounding hunks\n\n{CG}\n\n" + "\n".join(b["hunks"]) + f"\n## Coverage slice\n\n{b['cov']}\n")
    (d / f"reviewer-{n}.md").write_text(text, encoding="utf-8")
    print(n, b["persona"], len(text.splitlines()), "lines")
