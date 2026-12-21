"""Wave 5 synthesis: REPORT.md.draft body (no header). Everything is rendered from the merged card, the matrix and the validated scoring."""
import json
import pathlib
import re

import yaml

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
OUT = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450"
PLAN = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/TASK-WF-remediationSourc-20261220-234135.md"
SPEC = ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md"
merged = (OUT / "adversarial/merged-output.md").read_text()
findings = yaml.safe_load(re.search(r"```yaml\n(.*?)\n```", merged, re.S).group(1))["merged_findings"]
_cmtext = (OUT / "artifacts/coverage-matrix.yaml").read_text()
cm = yaml.safe_load("inferred_rows:" + _cmtext.split("inferred_rows:", 1)[1])  # the matrix: rows are line records, not strict yaml
rows = {}
for l in (OUT / "artifacts/coverage-matrix.yaml").read_text().splitlines():
    m = re.match(r"\s+- id: (INF-\d+)\s+source: inferred\s+spec_line: (\d+)\s+method: (\w+)\s+matched: (\[.*?\])\s+best_ratio: (\S+)\s+best_task: (None|Task \d+)", l)
    if m:
        rows[m.group(1)] = m.groups()

L = []
w = L.append
w("# Reflect report: plan for issue 1153 (pre-execution review)\n")
w("## In plain words\n")
w("Background: this review checked the seven-task plan that fixes issue 1153 (the pull-request tool pushed repairs to merged or closed pull requests) against its source text, before anyone runs the plan. Two reviewers on different model families audited it and a debate merged what they found.")
w("What each answer does: No answer needed. The plan workflow's repair step reads this report next: it repairs the one blocking finding (M1) and the six Medium findings (M2 to M7) on a copy of the plan and leaves the three Notes (M8 to M10) unchanged.")
w("Risks: the plan as written breaks its own scope rule (it edits two test files the source does not allow) and two acceptance checks could not pass when their tasks end. Run unrepaired, an executor meets red tests mid-run. Reviewer independence is not proven: one reviewer's own report named a different model than the one requested, and the executor's model class could not be resolved.\n")
w("## Review summary\n")
w("- Mode pre (UC-1). Tier 2, because the spec has only 2 labelled requirement ids against 21 inferred requirement rows (parse-density guard) and the calibrated confidence of the first-pass card was 0.62 (`.dev/reflect/pre-remediationSourc-20261220234450/artifacts/tier1-calibration.yaml:10`).")
w("- Panel (template wonsol, anthropic-only): reviewer 1 analyzer on sonnet, reviewer 2 qa on haiku; blind calibration on opus (calibrated confidence 0.75 and 0.71); adversarial merge with two sonnet advocates, two rounds and an invariant probe.")
w("- Merged verdict: FAIL, one blocking finding (M1). Convergence 0.80 (12 of 15 debate points agreed) but blocked by two HIGH unaddressed invariants (INV-001, INV-007), so the adversarial run's own status is partial (`.dev/reflect/pre-remediationSourc-20261220234450/adversarial/adversarial/return-contract.yaml:1-19`).")
w("- Base selection: reviewer 1 card, 22 of 30 criteria, combined score 0.7917 against 0.6125 (`.dev/reflect/pre-remediationSourc-20261220234450/adversarial/adversarial/base-selection.md:126-127`).\n")
w("## Coverage\n")
w(f"- Parsed requirement ids: 2 (REQ-1153001 and REQ-1153002 at `{SPEC}:26-27`); neither appears in the plan, so parsed coverage_pct is 0.0 (`.dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml:4-11`).")
w("- Inferred rows: 21; union coverage_pct_union 0.6522 (15 of 23 matched); S_dev_density 0.3478; coverage_degraded parsed-sparse.")
w("- Unmapped in the union: REQ-1153001, REQ-1153002, INF-002, INF-005, INF-006, INF-019, INF-020, INF-021. The matcher reads only the Task sections; INF-002, INF-019, INF-020 and INF-021 are carried by the Constraints list and the Pipeline Hardening block of the plan (`" + PLAN + ":19-24` and `" + PLAN + ":112-120`). INF-005 and INF-006 are not carried anywhere (finding M2 covers INF-006).\n")
w("## Inferred requirements (Pass 2)\n")
w("| INF id | Verbatim quote | Citation | Match result |")
w("|---|---|---|---|")
for q in cm["inferred_rows"]:
    iid = q["id"]
    ln = re.search(r":(\d+)$", q["citation"]).group(1)
    r = rows[iid]
    res = f"{r[2]} ({r[5]}, {r[4]})" if r[2] != "none" else f"none (best {r[5]}, {r[4]})"
    quote = q["quote"].replace("|", "\\|")
    w(f"| {iid} | {quote} | `{SPEC}:{ln}` | {res} |")
w("")
w("## Merged findings\n")
for f in findings:
    grade = f["grade"].capitalize()
    w(f"### {f['id']} ({grade}, {f['category']})\n")
    w(f"- Claim: {f['claim']}")
    w(f"- Repair: {f['repair']}")
    w(f"- Sources: {', '.join(f['sources'])}")
    cites = [f"`{c['path']}:{c['line_start']}" + (f"-{c['line_end']}" if c['line_end'] != c['line_start'] else "") + "`" for c in f["citations"]]
    w("- Citations: " + "; ".join(cites))
    w("")
w("## Recommendations\n")
RECS = [
    ("R-001", "M1", "P0", PLAN, "Repair Tasks 2, 4 and 7 so no task edits a file outside the source's Files list: create tests/pr_submit/test_pr_open_check.py in Task 4 and have Task 7 append to it (change Task 7's \"Create\" wording); move Task 2's HALT_REASONS membership test into tests/pr_submit/test_pre_pr_checks.py, add `Depends on: Task 1` to Task 2 and rewrite its acceptance text to name that file.", "grep of the plan finds no task that edits tests/pr_submit/test_conflicts_core.py or tests/pr_submit/test_conflict_sync_protocol.py, and Task 2 carries `Depends on: Task 1`; when the plan is run, `uv run pytest tests/pr_submit -q` passes at the end of each of Tasks 2, 4 and 7."),
    ("R-002", "M2", "P1", PLAN, "Add one acceptance line to Task 7 that runs the repository's `make lint`.", "grep of the plan for `make lint` finds the line; at run time `make lint` exits 0."),
    ("R-003", "M3", "P1", PLAN, "Cite REQ-1153001 in the Acceptance criteria of Tasks 3 and 4, REQ-1153002 in Tasks 6 and 7, and both in the Goal line.", "grep of the plan for REQ-1153001 and REQ-1153002 finds each in the named tasks."),
    ("R-004", "M4", "P1", PLAN, "In Tasks 3 and 4 write the remote read as `git ls-remote origin \"refs/heads/<HEAD_BRANCH>\"` and state that the step 10(d) fence holds exactly two plain command lines.", "`uv run pytest tests/pr_submit/test_conflict_sync_protocol.py -q` passes after Task 4, including test_allowed_tools_cover_every_program."),
    ("R-005", "M5", "P1", PLAN, "Add `tests/skills/test_worker_contract.py` to Task 5's acceptance and tell Tasks 3 and 4 to key every new line that matches the write-verb pattern.", "`uv run pytest tests/skills/test_worker_contract.py -q` passes after Tasks 3, 4 and 5."),
    ("R-006", "M6", "P1", PLAN, "State in Task 4 (step 10(d) or the re-drive row) that a re-drive of kind merge, sync or ci runs the open check before its push, and add it to Task 7's consumer assertions.", "Task 7's consumer test fails when the re-drive coverage is removed."),
    ("R-007", "M7", "P1", PLAN, "In Task 1 say Python None (not the string \"None\") and, in Task 4, list the open check as the fourth delta at line 156.", "grep of the plan finds `Python None` in Task 1 and `four deltas` with the open check named in Task 4."),
    ("R-008", "M8", "P2", ".dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml", "Add rows for source.md lines 48-50 and 57 in the next reflect run's matrix; no plan change.", "A rerun's matrix lists both spans."),
    ("R-009", "M9", "P2", PLAN, "Reword Task 6 so the driver parses view.json and takes its state field.", "grep of the plan finds the reworded sentence."),
    ("R-010", "M10", "P2", PLAN, "Name one position for the new SKILL.md bullet in Task 3: directly after the Wave 6 L3 only bullet and before the Wave 6 merge guard bullet.", "grep of Task 3 finds one position."),
]
for rid, m, pr, path, ch, ver in RECS:
    TITLES = {"R-001": "Keep every task inside the source's Files list", "R-002": "Add a lint check to Task 7", "R-003": "Trace REQ-1153001 and REQ-1153002 in the tasks",
              "R-004": "Write the fenced remote read with a leading git", "R-005": "Run the write-verb classification test in Task 5 and key every new line",
              "R-006": "Cover the Branch B re-drive in step 10(d) and Task 7", "R-007": "Say Python None in Task 1 and list four deltas in Task 4",
              "R-008": "Add the two missing rows to the coverage matrix", "R-009": "Reword Task 6's state read", "R-010": "Name one position for the Task 3 bullet"}
    w(f"### Recommendation {rid}: {TITLES[rid]}\n")
    w(f"- **File:** {path}")
    w(f"- **Change:** {ch}")
    w(f"- **Verifier:** {ver}")
    w(f"- **Linked deviation(s):** {m}")
    w(f"- **Priority:** {pr}\n")
w("## Not adopted\n")
for l in re.search(r"## Not adopted\n\n(.*?)\n\n## Merged findings block", merged, re.S).group(1).splitlines():
    w(l)
w("")
w("## Reviewer identity and independence\n")
w("- identity_source requested-pinned: neither reviewer's model id was read from a transcript. Reviewer 1 reported itself as claude-gw-tier1b and reviewer 2 as \"OpenAI ChatGPT\" while the panel pinned claude-sonnet-5-5 and claude-haiku-5-5 (`.dev/reflect/pre-remediationSourc-20261220234450/panel/resolution.json:1-40`; self-reports at `.dev/reflect/pre-remediationSourc-20261220234450/panel/cards/reviewer-1.md:4` and `.dev/reflect/pre-remediationSourc-20261220234450/panel/cards/reviewer-2.md:4`). identity_mismatch_suspected is true.")
w("- executor_class_resolved false: no executor flag, env variable or log hint existed, so the anti-self-confirmation guarantee is weakened and no claim of verified independence is made.")
w("- The panel resolved 2 of 3 requested reviewers (the template's third slot had no model under anthropic-only); the floor of 2 is met.\n")
(OUT / "REPORT.md.draft").write_text("\n".join(L))
print(len(L), "lines")
