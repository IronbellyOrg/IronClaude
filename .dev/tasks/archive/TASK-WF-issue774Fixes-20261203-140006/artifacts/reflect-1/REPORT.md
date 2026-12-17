# Reflect report: pre-execution review of the regenerated issue 774 plan

Plan: `.dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/TASK-WF-issue774Fixes-20261203-140006.md`
Spec: `.dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/source.md`

```yaml
contract_version: 1.9.0
status: success          # the run completed with every gate; the plan itself does not pass (see Verdict)
mode: pre
tier_reached: 2
confidence_calibrated: 0.78   # mean of the three reviewer-card calibrations (0.83, 0.72, 0.80); the Tier 1 card scored 0.69
citations_total: 62
citations_revalidated: 62
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread   # total is above 20, but the validator re-read every row of the merged verdict
coverage_degraded: parsed-sparse
reachability_gate_ran: false          # UC-1: the reachability block does not apply
reachability_skip_reason: no-side-effect-requirements
```

## Verdict

**FAIL: 3 Blocking findings, 4 Medium, 4 Note.** The regenerated plan fixes all four blocking findings and all seven Medium defects of the first review. It has three new blocking problems, all fixable in the plan text. A zero-drop evidence pass is flagged as suspect by the protocol (`zero-drop-flag: true`); the validator did note three wording imprecisions (below), which were corrected here instead of dropped.

Why Tier 2 ran: the spec has no labelled requirement IDs (0 parsed, 26 inferred), so the parse-density guard forbids a Tier 1 stop. Debate: depth quick, one round, convergence 94.12% (16 of 17 points), 3 reviewers and 3 advocates.

## Blocking findings

| # | Finding | Evidence |
|---|---------|----------|
| C-101 | Task 1 states the owner's rule that a stalled live worker waits for a person and that an ended turn alone is never proof of death (plan:22, :31, :35), but keeps the cause classes at :201 and forbids hunks outside lines 196-201 and 442 (plan:37). The untouched S3 row (:159, "L4 only with a stall proof"), the S6 row (:162, "if the turn ends without `worker_done`, L4 within the budget") and the "stall proof" wording at :85 and :87 still permit an L4 restart after an ended turn; :199 today counts "a transcript whose final agent turn sent no `worker_done`" as a positive proof. The contract would contradict itself. Fix: widen Task 1 to cover :159 and :162 (and :85, :87), or state that those restarts are person-directed (WC-6, :87). Dissent: one advocate and reviewer 3 graded it Medium, because :87 gates a live attempt on a person (the L4 row at :196 also allows an Orca stall proof). Debate: 2 of 3 Blocking. | plan:22,31,35,37; WORKER-CONTRACT.md:85,87,159,162,196,199,201 |
| C-102 | Task 8's acceptance grep `always none\|always passes none\|only none` cannot match the stale text, which reads "the issue watcher always passes `--pipeline none`" (a backtick and `--pipeline` sit between "passes" and "none"). The check passes with no edit. Fix: a pattern such as ``always passes `--pipeline none` ``. | docs/designs/sc-issue-claim-pipeline-flag.md:21,43,45,66,78,87; plan:109; source.md:29 |
| C-103 | The architecture reference repeats the restart cap Task 1 removes ("1 per rolling 60 minutes and 2 per lineage" at :665 and :864, "1 per rolling 60 min, 2 per lineage" at :1748), and Task 5 does not list those lines, so after Task 1 the reference contradicts the owner answer. Fix: add the three lines to Task 5 and an acceptance grep for "rolling 60". | docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:665,864,1748; plan:15,78-81; source.md:11,28 |

## Medium findings (warnings; follow-up candidates)

| # | Finding | Evidence |
|---|---------|----------|
| C-104 | "Replace the pin at lines 443-447" is too wide: it takes in the dict key at :443 and the L1 pin at :446; the pin at :448 pins sentences at contract line 199 that Task 1 rewrites, and the plan does not say to keep it. | tests/skills/test_worker_contract.py:443-450; WORKER-CONTRACT.md:193,199; plan:182 |
| C-105 | Line 77 is pinned by `test_the_coordinator_section_does_not_require_a_person_opened_coordinator` ("These bind the coordinator", "whether a person opened it or a script started it"); Task 2 qualifies that sentence with no keep-list. Dissent: one advocate graded it Note. | tests/skills/test_worker_contract.py:4603-4608; WORKER-CONTRACT.md:77; plan:45,48 |
| C-106 | The acceptance bullet "positive Orca proof as the only trigger" could be satisfied by deleting the person-directed trigger at :196 and :199, which S6 (:162) and WC-6 (:87) rely on. Dissent: one advocate graded it Note. | WORKER-CONTRACT.md:87,162,196,199; plan:35 |
| C-107 | Task 1's `git diff` hunk check cannot hold once Task 2 edits line 77 and the area after 473 of the same file (consumer unknown). Dissent: one advocate graded it Note. | plan:37,43-45 |

## Notes

| # | Finding | Evidence |
|---|---------|----------|
| C-108 | Task 11 describes pending approver and restart questions at requirements.md lines 105-106, but those lines hold statements about manual gates and automatic enabling; the acceptance bullet allows leaving them unchanged with a reason. | plan:134-139; .dev/releases/backlog/issue-watcher-zero-setup/requirements.md:103-107; source.md:68 |
| C-109 | The coverage matrix omits the end-of-work restart boundary (source.md:45); the plan covers it in Constraints. | source.md:45; artifacts/reflect-1/t1-card.md:8-39; plan:25 |
| C-110 | The four prior blockers and the first review's Medium defects are fixed in the plan text (the card confirmations are the reviewers', not separately cited). | plan:19,21,22,23,31,37,45,88,171,180,182 |
| C-111 | Task 3's edit points match HOW-WE-WORK.md lines 371, 374 and 377; Task 2 is safe against the brief tests (the regex takes only the first text block after the section 5 heading, brief.py swaps the line 463 string). | HOW-WE-WORK.md:371,374,377; tests/issue_pipeline/test_brief.py:306-315,388-408; src/superclaude/cli/issue_pipeline/brief.py:121-127 |

## Shared assumptions

- A-101 (the restart cap needs changing only in WORKER-CONTRACT.md): REJECT; the architecture reference repeats it (C-103).
- A-102 (the plan's greps and pins match the live text): QUALIFY; true for Tasks 2 and 3, false for Task 8's grep, imprecise for Task 16's range.

## Evidence-validator result

The validator re-read all 62 citations of the merged verdict and dropped none. Wording corrections made in this report: C-101 quotes the plan's own words and notes that :196 also allows an Orca stall proof; C-106 places "the only trigger" in the acceptance bullet (plan:35), not the Task 1 body; the "all three cards confirm" statement in C-110 and the "Pins on the Never bullet survive" and "no new permission" statements of reviewer 3 were not given line citations and were not checked by the validator, so they are reviewer statements. The HEAD claim was checked with `git rev-parse` earlier in this run.

## Inferred requirements (Pass 2)

The 26 rows INF-001 to INF-026 are the same as in the first review of this issue (source.md lines 11 to 39 are unchanged) and are listed in `artifacts/reflect-1/t1-card.md` with their tasks; all map to Tasks 1 to 16 or the Constraints, and INF-026 (re-read latest integration) now maps to the fetch step in the Constraints (plan:21). `coverage_pct` (parsed): null. `coverage_pct_union`: 26 of 26 = 1.0. `unmapped_requirements_union`: none. The inferred quotes were not re-checked by the validator in this run; they are the verbatim source lines used in the first review, whose quotes the orchestrator compared with source.md.

## Telemetry and limits

- Reviewers requested: sonnet (analyzer), haiku (qa), opus (refactorer); the harness reported other identities (`identity_mismatch_suspected: true`, `identity_source: requested-pinned`); no claim of verified model independence. Executor class unknown.
- Calibration: per card 0.83, 0.72, 0.80; Tier 1 card 0.69; all on the sonnet class, also a reviewer class (`calibrator_diversity: degraded`).
- Debate: depth quick; the adversarial steps 1, 3 and 4 were run by the orchestrating session with a reduced rubric (recorded in `adversarial/adversarial/base-selection.md`); advocates and the merge executor were agents.
- Reviewer 2 graded the plan PASS; reviewers 1 and 3 FAIL; all three advocates rejected the PASS.
- No tests were run; claims about tests come from reading their sources, and three of the findings were also confirmed by the orchestrator with Grep.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 62` = 0.00

## Recommendations

### Recommendation R-001: Reconcile Task 1 with the rows that still route to L4

- **File:** .dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/TASK-WF-issue774Fixes-20261203-140006.md (Task 1)
- **Change:** Widen Task 1 and its diff check to cover WORKER-CONTRACT.md lines 85, 87, 159 and 162 (or state that those restarts are person-directed under WC-6), and say positive Orca proof is the only trigger for restarting a dead worker while a person-directed cancellation of a live attempt stays.
- **Verifier:** Grep the plan for "159" and "162"; re-run `/sc:reflect --mode pre` and confirm C-101 and C-106 are gone.
- **Linked deviation(s):** C-101, C-106, C-107
- **Priority:** P0

### Recommendation R-002: Make Task 8's acceptance grep match the real sentence

- **File:** .dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/TASK-WF-issue774Fixes-20261203-140006.md (Task 8)
- **Change:** Replace the grep pattern with ``always passes `--pipeline none` `` (and apply the same pattern in Task 16's wording test).
- **Verifier:** The grep finds the six stale lines before the edit and none after it.
- **Linked deviation(s):** C-102
- **Priority:** P0

### Recommendation R-003: Add the architecture-reference restart cap lines to Task 5

- **File:** .dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/TASK-WF-issue774Fixes-20261203-140006.md (Task 5)
- **Change:** List docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md lines 665, 864 and 1748 and add an acceptance grep for "rolling 60".
- **Verifier:** `grep -n "rolling 60" docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` finds nothing after Task 5.
- **Linked deviation(s):** C-103
- **Priority:** P0

### Recommendation R-004: Name the pins to keep in Tasks 2 and 16

- **File:** .dev/tasks/to-do/TASK-WF-issue774Fixes-20261203-140006/TASK-WF-issue774Fixes-20261203-140006.md (Tasks 2 and 16)
- **Change:** Task 2: keep the phrases pinned at tests/skills/test_worker_contract.py:4603-4608 in line 77. Task 16: replace only the pin at line 447 and keep the pins at 446, 448 and 449 (adjusting :448 only if Task 1's rewrite changes its sentence).
- **Verifier:** `uv run pytest tests/skills/test_worker_contract.py -q` passes after the future edits.
- **Linked deviation(s):** C-104, C-105
- **Priority:** P1
