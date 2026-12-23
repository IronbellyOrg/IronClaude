"""Materialize the two Tier 2 reviewer briefs (Step 3B.0). Hunks are copied verbatim by line range."""
import json
import re
import sys
from pathlib import Path

ROOT = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1591")
OUT = ROOT / ".dev/reflect/pre-TASK-WF-designSpecR1-20261222-204658-20261222205009"
PKG = ".dev/tasks/to-do/TASK-WF-designSpecR1-20261222-204658"
PLAN = f"{PKG}/TASK-WF-designSpecR1-20261222-204658.md"
SPEC = f"{PKG}/source.md"
REQ = ".dev/brainstorms/20261222-181959-issue-1591-evidence-guard/merged-requirements.md"
FENCE = "`````"


def hunk(path, a, b):
    lines = (ROOT / path).read_text().splitlines()
    body = "\n".join(lines[a - 1 : b])
    return f"### {path}:{a}-{b}\n\n{FENCE}markdown\n{body}\n{FENCE}\n"


card = (OUT / "t1-card.md").read_text()


def card_section(title):
    m = re.search(rf"^## {re.escape(title)}\n(.*?)(?=^## |\Z)", card, re.S | re.M)
    return f"## {title}\n{m.group(1).rstrip()}\n"


matrix = json.loads((OUT / "artifacts/coverage-matrix.json").read_text())
rows = matrix["rows"]


def table(selected):
    out = ["| Requirement | Source | Spec line | Match | Tasks | Ratio |", "|---|---|---|---|---|---|"]
    for r in selected:
        out.append(
            f"| {r['id']}{(': ' + r['quote'][:70]) if r.get('quote') else ''} | {r['source']} | {r['line']} | {r['method']} | "
            f"{','.join('T%d' % t for t in r['tasks']) or '-'} | {r.get('ratio', '-')} |".replace("|:", ":")
        )
    return "\n".join(out) + "\n"


RUBRIC = """Grade every finding by what changes if the flawed text is corrected, never by a label.
- Blocking (state which limb and the affected action): Decision (correcting it would change a named decision, recommendation, order, destination, required behaviour, acceptance check or quoted number the plan or a later task rests on; an acceptance line that cannot be met as written counts here); Missing (a required deliverable, section, behaviour or step named by the spec, the requirements or the acceptance criteria is absent in substance); Safety (following the text would lose or expose data or a secret, break a safety boundary, or act outside the declared scope).
- Medium: a real defect in substance that nothing named rests on.
- Note: a defect of form only (wording, a wrong label or line number on a true statement).
Unknown is not no: if you cannot establish who consumes a flawed item, say `consumer-unknown` and keep your own grade."""

OUTPUT = """Return ONLY one YAML document (no prose outside it) with these keys:
reviewer_model_self_report: <one line naming the model you are running as>
findings:            # at most 12, most severe first
  - id: R<N>-1
    grade: Blocking(Decision) | Blocking(Missing) | Blocking(Safety) | Medium | Note
    claim: <one or two sentences>
    citations:       # 1 to 4; every one must be Read by you before you write it
      - {path: <repo-relative>, line_start: <n>, line_end: <n>, quote: "<verbatim, at most 200 chars>"}
    affected_action: <what an executor or a later task does wrongly because of this>
    fix: <one concrete edit: file, task number, the change>
t1_findings_verdicts:   # one row for each of F1 to F6 of the card (F6 is the "verified clean" claim: check it)
  - {id: F1, verdict: agree | disagree | regrade, your_grade: <grade>, evidence: "<what you Read and saw, with path:line>"}
coverage_audit:         # what you found outside the card
  - <one line each, or an empty list>
Rules: a finding whose citation you did not Read is dropped. Do not agree with a card finding before you Read its cited line. Do not invent a requirement the spec does not state. You are read-only: you run no command and edit no file; you only Read, Grep and Glob."""

COMMON_HEAD = lambda n, persona, extra: f"""# Reviewer {n} brief (persona: {persona})

You are reviewer {n} of 2 in a Tier 2 reflection review (UC-1, pre-execution). Under review: a plan (tasklist) against the design spec it was built from, BEFORE anyone runs it. The question: if an executor carries out this plan task by task, does it deliver the spec and the acceptance criteria REQ-1591001 to REQ-1591004, and does anything in the plan fail, contradict the spec or its rollout order, or cannot be met as written?

Repository root: {ROOT} (read-only for you). This is the SECOND review: the plan was regenerated after a first review (report .dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/REPORT.md, merged register .dev/reflect/pre-TASK-WF-designSpec-20261222-194941-20261222195347/adversarial/merged-output.md; its 21 findings M-01 to M-21 are also listed in the spec's section Revision 1). Besides the usual question, check that each of those findings is fixed in the plan and that the regeneration introduced no new defect. Plan: {PLAN}. Spec: {SPEC}. Requirements the spec was derived from: {REQ}.
{extra}
## How to grade
{RUBRIC}

## What to return
{OUTPUT}

---
"""

STATE = f"codegraph run state: index_state=error (graph:parse_failed) checked_at=2026-12-22T19:40:05Z worktree_root={ROOT} projectPath={ROOT}\n\nThe codegraph index is not usable; audit with Read, Grep and Glob only.\n"

# Reviewer 1: analyzer
b1 = COMMON_HEAD(
    1,
    "analyzer",
    "Your lens: root cause and deviation. Look for tasks that contradict the spec or the requirements, ordering and dependency errors, false statements about the repository, and acceptance lines that cannot pass.",
)
b1 += "## T1 card excerpt\n\n" + card_section("Findings (each tagged Grounded with file:line, or [INFERRED])").replace(
    "## Findings (each tagged Grounded with file:line, or [INFERRED])", "### Findings (each tagged Grounded with file:line, or [INFERRED])"
)
b1 += "\n" + card_section("Recommendation").replace("## ", "### ") + "\n"
b1 += "## Grounding hunks\n\n" + STATE + "\n"
for p, a, b in [
    (PLAN, 20, 37),
    (PLAN, 117, 131),
    (PLAN, 149, 162),
    (PLAN, 218, 234),
    (PLAN, 290, 303),
    (REQ, 304, 314),
    (SPEC, 150, 186),
]:
    b1 += hunk(p, a, b) + "\n"
sel = [r for r in rows if r["id"] in ("INF-005", "INF-034", "INF-037", "INF-047")]
b1 += "## Coverage slice\n\nRows of the coverage matrix that need a judgement (the 4 unmatched rows):\n\n" + table(sel)

# Reviewer 2: qa
b2 = COMMON_HEAD(
    2,
    "qa",
    "Your lens: coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check whether each task's acceptance criteria can actually be met and would catch a failure.",
)
b2 += "## T1 card excerpt\n\n" + card_section("Coverage (deterministic script, artifacts/coverage_map.py; matrix in artifacts/coverage-matrix.md and .json)").replace(
    "## Coverage", "### Coverage"
)
b2 += "\n" + card_section("Structural signals").replace("## ", "### ") + "\n"
b2 += "## Grounding hunks\n\n" + STATE + "\n"
spec_total = len((ROOT / SPEC).read_text().splitlines())
b2 += hunk(SPEC, 1, spec_total) + "\n"
for p, a, b in [(PLAN, 1, 38), (PLAN, 263, 276), (PLAN, 290, 303), (REQ, 304, 314)]:
    b2 += hunk(p, a, b) + "\n"
b2 += "## Coverage slice\n\nAll rows of the coverage matrix (4 parsed, 55 inferred; a row matched by containment is matched by word overlap only, not proof of coverage):\n\n" + table(rows)

(OUT / "reviewer-briefs").mkdir(exist_ok=True)
(OUT / "reviewer-briefs/reviewer-1.md").write_text(b1)
(OUT / "reviewer-briefs/reviewer-2.md").write_text(b2)
print(len(b1.splitlines()), len(b2.splitlines()))
