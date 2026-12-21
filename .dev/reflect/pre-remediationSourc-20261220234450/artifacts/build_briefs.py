"""Step 3B.0: materialize the two reviewer briefs with verbatim source hunks (no LLM)."""
import pathlib
import re

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
OUT = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450"
PKG = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135"
PLAN = f"{PKG}/TASK-WF-remediationSourc-20261220-234135.md"
SPEC = f"{PKG}/source.md"
S = "src/superclaude/skills/sc-pr-submit-protocol"
T = "tests/pr_submit"

FINDINGS_LINE = (
    'End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block '
    '(the code fence\'s label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. '
    "Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), "
    "category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens \"reflect-pre\", "
    "claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, "
    "a repo-relative path, line_start, line_end and an optional quote). Example line: "
    '{"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.",'
    '"refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. '
    "After the block add a reviewer_model_self_report line stating the model you are running as in one line."
)

RUNSTATE = (
    "codegraph run state: index_state=fresh checked_at=2026-12-20T23:47:10Z "
    f"worktree_root={ROOT} projectPath={ROOT}"
)

COMMON = [
    (PLAN, 1, None),
    (f"src/superclaude/pr_submit/fsm.py", 630, 690),
    ("src/superclaude/pr_submit/conflicts.py", 119, 182),
    (f"{S}/SKILL.md", 338, 340),
    (f"{S}/SKILL.md", 384, 396),
    (f"{S}/refs/conflict-mechanical.md", 150, 200),
    (f"{S}/refs/conflict-mechanical.md", 280, 306),
    (f"{S}/refs/merge-guard.md", 150, 170),
    (f"{S}/refs/state-machine.md", 205, 222),
    ("tests/skills/test_worker_contract.py", 3240, 3250),
    ("tests/skills/test_worker_contract.py", 3283, 3296),
    (f"{T}/test_static_grep.py", 107, 147),
    (f"{T}/test_static_grep.py", 668, 698),
    (f"{T}/test_conflict_sync_protocol.py", 160, 172),
    (f"{T}/test_conflict_sync_protocol.py", 625, 648),
    (f"{T}/test_conflict_sync_protocol.py", 773, 790),
    (f"{T}/test_merge_guard_protocol.py", 645, 690),
    (f"{T}/test_merge_guard_protocol.py", 845, 860),
    (f"{T}/test_merge_guard_scenarios.py", 55, 120),
    (f"{T}/test_merge_guard_scenarios.py", 285, 300),
    (f"{T}/test_conflict_scripts.py", 155, 200),
    (f"{T}/test_conflicts_core.py", 1300, 1316),
]


def hunk(path, a, b):
    lines = (ROOT / path).read_text().splitlines()
    b = len(lines) if b is None else min(b, len(lines))
    lang = {"py": "python", "md": "markdown"}.get(path.rsplit(".", 1)[-1], "")
    body = "\n".join(lines[a - 1 : b])
    return f"### {path}:{a}-{b}\n\n````{lang}\n{body}\n````\n"


card = (OUT / "artifacts/tier1-card.md").read_text()


def section(name):
    m = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", card, re.S | re.M)
    return f"## {name}\n" + m.group(1).rstrip() + "\n"


matrix = (OUT / "artifacts/coverage-matrix.yaml").read_text().splitlines()
rows = [l for l in matrix if l.startswith("  - id:") and "method:" in l]


def cov_rows(pred):
    out = ["| Row | Source | Spec line | Match | Best task (ratio) |", "|---|---|---|---|---|"]
    for l in rows:
        d = dict(re.findall(r"(\w+): (\[.*?\]|\S+)", l))
        bt = re.search(r"best_task: (None|Task \d+)", l).group(1)
        if pred(d["id"]):
            out.append(f"| {d['id']} | {d['source']} | {d['spec_line']} | {d['method']} | {bt} ({d['best_ratio']}) |")
    return "\n".join(out)


def num(i):
    return int(i.split("-")[1]) if i.startswith("INF") else 0


PERSONA = {
    1: (
        "analyzer",
        "You are the ANALYZER reviewer. Audit whether each task of the plan is TRUE to the repository and executable as written: "
        "every file, line number, symbol, test name and test pin the plan names must exist and say what the plan says; the order and "
        "`Depends on:` links must let a fresh executor do the tasks in order without a red suite in between that the plan does not allow for; "
        "no step may require editing a sentence that a test pins. Read the repository files in your hunks and Read more when a claim needs it.",
        [section("Claim"), section("Findings"), section("Grounding done (all re-read this run)")],
        lambda i: i.startswith("INF") and 7 <= num(i) <= 18,
        False,
    ),
    2: (
        "qa",
        "You are the QA reviewer. Audit whether the plan's Acceptance criteria are observable and sufficient: every acceptance criterion of the spec "
        "must be delivered by a task with a check that would fail if the behaviour broke; the tests the plan asks for must be able to fail for the "
        "stated reason (negative witnesses), and the plan must not leave a source requirement without a verifier. "
        "Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding.",
        [section("Claim"), section("Coverage (Step 1B.0, deterministic; artifacts/coverage-matrix.yaml)"), section("Findings")],
        lambda i: i.startswith("REQ") or (i.startswith("INF") and (num(i) <= 6 or num(i) >= 19)),
        True,
    ),
}

RULES = (
    "Rules for every reviewer. You are read-only: do not edit or write any file, run no shell and no git. Return your card as your reply text; the orchestrator saves it. "
    "Ground every claim in a real file and line you have Read; a finding without a real citation is dropped. Grade each finding by what changes if the text is corrected: "
    "BLOCKING only when correcting it would change a named decision, required behaviour, outcome or acceptance check the plan rests on, or a required deliverable is absent in substance, "
    "or following the plan would lose data, expose a secret or break a safety boundary; a real defect that nothing named rests on is MAJOR with blocking false; a defect of wording or form only is MINOR. "
    "The label is not the grade. A card with zero findings is valid when you state what you checked and why no defect exists. Do not invent findings. "
    "Card shape: `## Verdict` (one line PASS or FAIL, PASS when no blocking finding), `## What I checked` (scope and claims verified), `## Findings` (prose, one short paragraph each, with file:line), then the final `## Findings block`."
)

for n in (1, 2):
    persona, lens, slices, pred, with_spec = PERSONA[n]
    parts = [f"# Reviewer brief {n}: {persona}\n", f"Persona: {persona}\n\n{lens}\n\n{RULES}\n"]
    parts.append("## T1 card excerpt\n")
    for s in slices:
        parts.append(s.replace("## ", "### ", 1) + "\n")
    parts.append(FINDINGS_LINE + "\n")
    parts.append("## Grounding hunks\n")
    parts.append(RUNSTATE + "\n")
    hunks = [hunk(p, a, b) for p, a, b in COMMON]
    if with_spec:
        hunks.insert(1, hunk(SPEC, 1, None))
        cm = (OUT / "artifacts/coverage-matrix.yaml").read_text().rstrip()
        hunks.append(f"### {OUT.relative_to(ROOT)}/artifacts/coverage-matrix.yaml:1-{len(cm.splitlines())}\n\n````yaml\n{cm}\n````\n")
    else:
        parts.append(f"The spec is {SPEC} (read it when a claim needs it).\n")
    parts.extend(hunks)
    parts.append("## Coverage slice\n")
    parts.append(cov_rows(pred) + "\n")
    (OUT / f"reviewer-briefs/reviewer-{n}.md").write_text("\n".join(parts))
    print(n, persona, len("\n".join(parts)))
