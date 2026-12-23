"""Render REPORT.md from the merged register and the coverage matrix (Wave 5; template refs/report-template.md)."""
import json
import re
import sys
from pathlib import Path

import yaml

RUN = Path(sys.argv[1])
reg = yaml.safe_load(re.search(r"```ya?ml\n(.*?)\n```", (RUN / "adversarial/merged-output.md").read_text(), re.S).group(1))
cm = json.loads((RUN / "artifacts/coverage-matrix.json").read_text())
S = cm["summary"]
F = reg["findings"]
PLAN = ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/TASK-WF-designSpec-20261222-194941.md"
SRC = ".dev/tasks/to-do/TASK-WF-designSpec-20261222-194941/source.md"
INFERRED_IDS = {"M-13", "M-14", "M-20"}  # claims whose harm rests on something not yet checked

TITLE = {
    "M-01": "Guard tasks come before the producer tasks",
    "M-02": "Task 15 requires a plugin copy that does not exist",
    "M-03": "The git skill's own text is edited by no task",
    "M-04": "Task 1 measures only part of the limits the later tasks read",
    "M-05": "The backup-ownership handoff is missing",
    "M-06": "No test that the archive lists the spool members",
    "M-07": "Per-slice checks and commits are not in the plan",
    "M-08": "The retry-diff half of the managed-run test is missing",
    "M-09": "The `--limits` option of `check` is in no task",
    "M-10": "`check` has no input for files that are written but not staged",
    "M-11": "Task 9 drops two design rules of the stage-plan check",
    "M-12": "Task 3 states the carriage-return rule wrongly",
    "M-13": "Task 15 has no stop rule if the branch's own history is refused",
    "M-14": "The policy lookup order and the missing-policy stop are untested",
    "M-15": "Two `-qq` mentions are not named in Task 8",
    "M-16": "A vacuous clause in Task 9",
    "M-17": "Small gaps in wording and names",
    "M-18": "A frozen command-roster test fails when Task 6 registers `evidence`",
    "M-19": "Task 1 on this repository's real data",
    "M-20": "This run's own raw evidence reaches the end commit",
    "M-21": "Task 7 names no test update for the worktrees command text",
}
VERIFIER = {
    "M-01": "Read the plan: the stage-planner task is numbered after the last producer-wording task, every `Depends on:` line names a lower number, and the workflow plan gate passes.",
    "M-02": "Grep the plan for `byte-identical` in Task 15: it is conditional on a tracked copy.",
    "M-03": "Grep the plan for `sc-git-protocol/refs/commit.md`: a task edits it, with its tracked mirror.",
    "M-04": "Run the Task 1 script: its table lists every limit Tasks 2 and 5 read, each with a number or an insufficient-samples stop.",
    "M-05": "Grep Task 7 for `unavailable` and `- Start state:`; the wording tests for the worker and coordinator text pass.",
    "M-06": "Grep the plan for `saved-paths`; the archive test asserts each spool member is listed.",
    "M-07": "Read the Constraints: a task-to-slice map and the three checks at each slice end, with a named commit owner.",
    "M-08": "Grep the plan for `20,000-line`; the managed-run fixture covers the retry step.",
    "M-09": "Grep Task 6 for `--limits`; command tests cover a valid and an invalid file.",
    "M-10": "Grep Tasks 6 and the two executor tasks for a work-tree input; a test uses an unstaged bulky file.",
    "M-11": "Grep the stage-planner task for `LIST_CAP` and for the skip of an absent or directory path; two tests exist.",
    "M-12": "Grep Task 3 for `tab-free`: no match; the CR rule and two Task 5 cases are present.",
    "M-13": "Read Task 15: it states what happens when the range check refuses an earlier blob of the branch.",
    "M-14": "Read Task 6's acceptance lines: lookup order with sentinel copies and the `E-EVIDENCE-POLICY-MISSING` stop with an empty home folder.",
    "M-15": "Re-read Task 8 and the two mentions.",
    "M-16": "Re-read Task 9's last clause.",
    "M-17": "Re-read Tasks 4, 7 and 10 for the five small edits.",
    "M-18": "Grep Task 6 for `tests/cli/test_cli_registration.py`; `uv run pytest tests/cli/test_cli_registration.py` passes.",
    "M-19": "Grep Task 1 for `.jsonl` and for a named stop path.",
    "M-20": "Read Task 17: it says how this run's raw evidence is made compliant before the end commit.",
    "M-21": "Grep Task 7 for `tests/commands/test_worktrees_command.py`.",
}
FILE = {
    "M-01": PLAN, "M-02": PLAN, "M-03": PLAN, "M-04": PLAN, "M-05": PLAN, "M-06": PLAN, "M-07": PLAN, "M-08": PLAN,
    "M-09": PLAN, "M-10": PLAN, "M-11": PLAN, "M-12": PLAN, "M-13": PLAN, "M-14": PLAN, "M-15": PLAN, "M-16": PLAN,
    "M-17": PLAN, "M-18": PLAN, "M-19": PLAN, "M-20": PLAN, "M-21": PLAN,
}


def prio(g):
    return "P0" if g.startswith("Blocking") else ("P1" if g == "Medium" else "P2")


def loc(f):
    if not f["citations"]:
        return "(no single location: see the plan tasks named in the claim)"
    c = f["citations"][0]
    return f"{c['path']}:{c['line_start']}" + (f"-{c['line_end']}" if c["line_end"] != c["line_start"] else "")


def ev(f):
    if not f["citations"]:
        return "(no quoted evidence; the finding rests on the Tier 1 verdicts of both cards)"
    return f"\"{f['citations'][0]['quote']}\" ({loc(f)}, re-Read 2026-12-22)"


n = {"b": sum(1 for f in F if f["grade"].startswith("Blocking")), "m": sum(1 for f in F if f["grade"] == "Medium"), "n": sum(1 for f in F if f["grade"] == "Note")}
out = []
out.append(f"""```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.76
citations_total: 97
citations_revalidated: 97
citations_dropped: 0
citations_inferred: {len(INFERRED_IDS)}
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
verdict: FAIL
finding_counts: {{blocking: {n['b']}, label_high: 0, medium: {n['m']}, note: {n['n']}}}
```

> **Zero-drop flag.** The evidence validator dropped 0 of 97 citations. A zero-drop pass on a report this size is an audit flag, not a clean signal (`zero-drop-flag: true`): the validator was a sonnet-class agent, the citation list was built by the orchestrator, and 36 of the 97 are one-line spec quotes.
> **Citation budget.** 97 citations exceed the 20 of the default full-re-read bound; all 97 were re-Read by choice (`full_reread`), in two validator shares of 49 and 48.

# Reflect report (UC-1, pre-execution): plan TASK-WF-designSpec-20261222-194941 against its design spec

## In plain words

Background: This is an automated review of a 17-task plan to keep bulky test and CI evidence out of git commits (issue 1591), checked against the design spec it was built from, before anyone runs the plan. Two reviewers on different model classes read the plan, a debate settled their disagreements, and a separate fault-finder probed the proposed repairs.
What each answer does: No answer needed from a person. The verdict is FAIL: {n['b']} Blocking findings, {n['m']} Medium and {n['n']} Notes. `/sc:workflow` reads this report next and repairs the plan (more than six Blocking findings at a first review routes to a regeneration of the plan with this report as feedback); nothing in the plan was changed by this review.
Risks: The review rests on reading, nothing was run. Three findings (M-13, M-14, M-20) depend on facts not yet checked and are marked `[INFERRED]`. Four findings came from one fault-finder plus a re-check (M-18 to M-21). Reviewer 1 reported itself as a different model than the one it was pinned to; its findings were checked line by line instead of being taken on its word.

## Run summary

- Mode and inputs: `--mode pre`; spec `{SRC}`; tasklist `{PLAN}`. Input tree hash c68d3669...6174d (2 files); no drift at Wave 5.
- Tier decision (`artifacts/tier_decision.yaml`): Tier 1 card calibrated at C = 0.76; the parse-density guard fired (36 inferred rows against 4 parsed ids), which forbids a Tier 1 stop; rule 4 fired (S_domains = 5); Tier 2.
- Tier 2 engine: requested `panel` (the default), effective `legacy`: `superclaude review panel resolve --template @wonsol --hard-exclude-class sonnet` returned ExclusionExhausted for the anchor slot (rule D4). Reviewers after removing the executor class (sonnet): reviewer 1 analyzer on haiku (claude-gw-tier2), reviewer 2 qa on opus (claude-gw-tier1a). Model-class diversity full (3 aliases), vendor diversity single, calibrator class sonnet (disjoint from the reviewers; it equals the executor class).
- Identity: reviewer 1 self-reported "OpenAI ChatGPT" against its pin (`identity_mismatch_suspected`); reviewer 2 matched its pin.
- Calibration (blind): Tier 1 card 0.76; reviewer cards 0.77 and 0.85.
- Adversarial merge (`sc-adversarial-protocol`, Mode A, depth standard): convergence 0.909 (20 of 22 points), base Variant A by tiebreaker level 1, status partial because 4 HIGH invariants of the probe stayed UNADDRESSED in the probe table; each was accepted into the findings below. Merged register: `adversarial/merged-output.md`.
- Coverage: parsed ids 4 of 4 matched (`coverage_pct` 1.0); union 37 of 40 (`coverage_pct_union` 0.925); `S_dev_density` 0.075. The three unmatched rows (INF-005, INF-018, INF-034) were read one by one: INF-005 and INF-018 are covered in substance by Tasks 9 and 10 (lexical misses); INF-034 is finding M-01. Three matched rows are loose matches the debate showed to be real gaps: INF-029 (M-03), INF-035 (M-07), INF-019 (M-09).
- Verification run: not applicable in UC-1 (no diff); `verification_ran: false`.""")

out.append("\n## Findings\n")
out.append(f"{n['b']} Blocking, {n['m']} Medium, {n['n']} Note. Each finding is a deviation of the plan from its spec or requirements, or a defect that stops the plan from reaching its stated outcome. Ids M-01 to M-21 are the ids of the merged register; the full claim, all citations, fix text and any dissent are there.\n")
for order in ("Blocking", "Medium", "Note"):
    for f in F:
        if not f["grade"].startswith(order):
            continue
        tag = "[INFERRED] " if f["id"] in INFERRED_IDS else ""
        out.append(f"""### Finding {f['id']}: {TITLE[f['id']]}

- **Location:** {loc(f)}
- **Mapped task:** see the claim ({', '.join(f['sources'])} in the reviewer cards)
- **Grade:** {f['grade']}
- **Claim:** {tag}{f['claim']}
- **Evidence:** {ev(f)}
- **Classification rationale:** graded by what changes if the text is corrected (Decision, Missing, Medium or Note rule of the review); sources {', '.join(f['sources'])}.{(' Dissent: ' + f['dissent']) if f.get('dissent') else ''}
- **Default remediation:** {f['fix']}
""")

out.append("## Inferred requirements (Pass 2)\n")
out.append("| INF id | Verbatim quote | Citation (file:line) | Match result |\n|---|---|---|---|")
for r in cm["rows"]:
    if r["source"] == "inferred":
        q = r["quote"].replace("|", "\\|")
        res = ("matched Task %d (containment %.3f)" % (r["tasks"][0], r["ratio"])) if r["tasks"] else ("unmatched (best Task %d at %.3f)" % (r["nearest_task"], r["ratio"]))
        out.append(f"| {r['id']} | {q} | {SRC}:{r['line']} | {res} |")
out.append("\nPostscript: no inferred row was dropped by the evidence validator (36 of 36 held).\n")

out.append("## Repair constraints for the plan reviser\n")
for rc in reg["repair_constraints"]:
    out.append(f"- **{rc['id']}** ({rc['from']}, applies to {rc['applies_to']}): {rc['constraint']}" + (f" Number map: {rc['number_map']}." if rc.get("number_map") else ""))

out.append("\n## Inferred-claim audit\n")
out.append(f"- `citations_inferred: {len(INFERRED_IDS)}`\n- Inferred-fraction: `{len(INFERRED_IDS)} / 97` = 0.03\n")

out.append("## Recommendations\n")
k = 0
for p in ("P0", "P1", "P2"):
    for f in F:
        if prio(f["grade"]) != p:
            continue
        k += 1
        out.append(f"""### Recommendation R-{k:03d}: {TITLE[f['id']]}

- **File:** {FILE[f['id']]}
- **Change:** {f['fix']}
- **Verifier:** {VERIFIER[f['id']]}
- **Linked deviation(s):** {f['id']}
- **Priority:** {p}
""")
(RUN / "REPORT.md").write_text("\n".join(out) + "\n")
print("report lines", len("\n".join(out).splitlines()), "recommendations", k)
