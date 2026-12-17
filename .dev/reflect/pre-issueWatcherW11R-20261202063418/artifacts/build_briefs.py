"""Materialize the three Tier-2 reviewer briefs (reflect Step 3B.0). Verbatim hunks come from the files on disk.
Run: uv run python -I build_briefs.py   (from the repo root)"""

import json
import re
from pathlib import Path

ROOT = Path("/home/coder/workspaces/worktrees/IronClaude/issue-819")
OUT = ROOT / ".dev/reflect/pre-issueWatcherW11R-20261202063418"
PKG = ROOT / ".dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844"
SRC = (PKG / "source.md").relative_to(ROOT).as_posix()
PLAN = (PKG / "TASK-WF-issueWatcherW11R-20261202-062844.md").relative_to(ROOT).as_posix()
CG = ("codegraph run state: index_state=fresh checked_at=2026-12-02T06:28:44Z "
      f"worktree_root={ROOT} projectPath={ROOT}")


def hunk(path, a, b):
    lines = (ROOT / path).read_text(encoding="utf-8").splitlines()
    lang = "python" if path.endswith(".py") else "markdown"
    body = "\n".join(lines[a - 1 : b])
    return f"### {path}:{a}-{b}\n\n````{lang}\n{body}\n````\n"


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
            status = "covered" if r["tasks"] else "UNMAPPED"
            out.append(f'| {name} | {r["line"]} | {status} | {r["tasks"]} | {r["method"]} |')
    return "\n".join(out)


RETURN = (
    "Return one reflection card in your reply (the orchestrator saves it). Begin with a line `persona: <persona>`. "
    "List findings as `F<n> [Blocking|Medium|Note] <claim>` with a file:line citation each and the consequence "
    "(what changes if the text is corrected). Blocking only for Decision, Missing or Safety consequences, and say which. "
    "Audit only what is supplied here plus what you can Read, Grep or Glob under the worktree. A zero-finding result is valid "
    "if you state what you checked. End with `calibrated self-confidence: <0-1>`."
)

QA_LINE = ("Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span "
           "absent from the matrix (parsed or inferred) as a finding.")

src_sections = [(1, 10), (11, 28), (29, 72), (73, 129), (130, 180), (181, 263), (264, 307), (308, 327), (328, 341),
                (342, 363), (364, 380), (381, 389), (390, 409), (410, 417), (418, 443)]

briefs = {
    1: dict(
        persona="analyzer",
        card=card_slice("Root cause / deviation section"),
        hunks=[hunk(SRC, 130, 180), hunk(SRC, 264, 307), hunk(PLAN, 25, 56), hunk(PLAN, 117, 130),
               hunk("src/superclaude/cli/issue_watch/cycle.py", 1027, 1062)],
        cov=rows(lambda r: r["source"] == "parsed" or not r["tasks"]),
    ),
    2: dict(
        persona="qa",
        card=card_slice("Coverage / acceptance section") + "\n\n" + QA_LINE,
        hunks=[hunk(SRC, a, b) for a, b in src_sections] + [hunk(PLAN, 1, 177)],
        cov=rows(lambda r: True),
    ),
    3: dict(
        persona="refactorer",
        card=card_slice("Structural / tech-debt section"),
        hunks=[hunk(PLAN, 59, 80), hunk(PLAN, 106, 116), hunk(SRC, 73, 129),
               hunk("src/superclaude/cli/issue_watch/record.py", 72, 125),
               hunk("src/superclaude/cli/issue_watch/cycle.py", 1261, 1369)],
        cov=rows(lambda r: any(t in (4, 6, 8, 9) for t in r["tasks"])),
    ),
}

d = OUT / "reviewer-briefs"
d.mkdir(exist_ok=True)
for n, b in briefs.items():
    text = (f"## T1 card excerpt\n\n{b['card']}\n\n{RETURN.replace('<persona>', b['persona'])}\n\n"
            f"## Grounding hunks\n\n{CG}\n\n" + "\n".join(b["hunks"]) +
            f"\n## Coverage slice\n\n{b['cov']}\n")
    (d / f"reviewer-{n}.md").write_text(text, encoding="utf-8")
    print(n, b["persona"], len(text.splitlines()), "lines")
