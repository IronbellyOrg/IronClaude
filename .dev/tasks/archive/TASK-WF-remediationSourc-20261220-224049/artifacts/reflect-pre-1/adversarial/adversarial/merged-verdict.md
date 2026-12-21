<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 3 (reviewer-3-card.yaml) -->
<!-- Merge date: 2026-12-20 -->

<!-- Source: Base (original, modified) - restructured from the YAML card into a verdict document per Change #1 -->
# Merged review verdict

Plan (cited as `plan:N`): `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/TASK-WF-remediationSourc-20261220-224049.md`. Spec (cited as `source.md:N`): `.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/source.md`.
Grading rule: Blocking only when correcting the text would change a named decision, required behaviour, acceptance check or number the plan rests on, or a required deliverable or step is absent, or following the plan would lose or expose data, break a safety boundary or act outside scope, with the reason (Decision, Missing or Safety) and affected action named; a real weakness in substance that nothing named rests on is Medium; a defect of form only is a Note; the reviewer's own label is information, not the grade.
Plan lines cited were re-read in this run.

<!-- Source: Base (original, modified) - findings merged per Changes #2 to #8 -->
## Final findings

<!-- Source: Variant 3 (reviewer-3-card.yaml), finding R3-1 (base) merged with R1-F1 and qa-1 - merged per Change #2 -->
### F-1

- id: F-1
- final grade: Blocking
- blocking_reason: Decision
- affected action: Task 3 acceptance check and its per-task QA in /sc:implement
- claim: Task 3's second acceptance bullet requires running the new tests against the code from before Tasks 1 and 2, but Task 3 depends on Task 2 and edits no production file, so the check cannot be observed in task order and /sc:implement would give that acceptance criterion the verdict cannot-verify.
- grade note: the calibrators rated the pre-fix-run finding Medium or borderline, the advocates all Blocking (Decision), final Blocking (Decision) by the orchestrator's adjudication in refactor-plan.md (weakest Blocking; the fix is one deleted clause).
- evidence:
  - plan:45 (Task 2 depends on Task 1)
  - plan:62 (Task 3 depends on Task 2)
  - plan:68 (the bullet "Run against the code before Tasks 1 and 2, the None cases fail")
  - plan:69 (no production file is edited in Task 3)
  - ~/.claude/skills/sc-implement-protocol/refs/qa.md:121 (an acceptance criterion not observable from the diff, with no check, log or test added, gets `cannot-verify`)
  - ~/.claude/skills/sc-implement-protocol/refs/qa.md:245 and :247 (a non-compliant first QA leads to one fix pass, then the Repair round, and a terminal halt gives HALT `E-HALT-QA`)
  - ~/.claude/skills/sc-implement-protocol/refs/qa.md:350 (the QA reviewer may not read `.dev/troubleshoot/`; a citation into it gives `cannot-verify`)
  - .dev/troubleshoot/bug-sweep-labels-refused-implement-briefs-20261220222645/artifacts/probe_before.txt:1-6 (six of the nine None cases print `policy=frozen` before the fix; line 12 is a control that stays frozen)
  - src/superclaude/cli/sweep/classify.py:189-190 and :533-539 (all nine None cases are frozen before the fix by code reading)
- applies to: Task 3, acceptance bullet 2 (plan:68)
- suggested_fix: Replace the bullet with "Run against the current code (Tasks 1 and 2 applied), every case passes: `uv run pytest tests/sweep/test_classify.py -q -k test_policy_of_follows_the_contract_freeze_exemption` passes." and cite no `.dev/troubleshoot/` path in any acceptance criterion. An optional pre-edit probe log saved to `./artifacts/` in Task 1 may be added as extra evidence (it covers six of nine cases and cannot be an acceptance-criterion citation unless it sits in `./artifacts/`).
- merged from: R1-F1 (Variant 1), qa-1 (Variant 2), R3-1 (Variant 3, base); invariant probe INV-005 (supports the fix)

<!-- Source: Variant 2 (reviewer-2-card.yaml), finding qa-2, with invariant probe INV-001, INV-002, INV-003, INV-004, INV-014 - merged per Change #3 -->
### F-2

- id: F-2
- final grade: Blocking
- blocking_reason: Missing
- affected action: Task 5 final verification, spec source.md:32
- claim: The spec acceptance item "No new lint or type errors introduced" has no plan step for the type half, because Task 5 runs pytest, make lint (architecture check plus ruff) and ruff format only and no gate in the repository runs mypy.
- evidence:
  - source.md:32 ("No new lint or type errors introduced.")
  - plan:96-98 (Task 5 acceptance: pytest, `make lint`, `ruff format --check`, diff scope; no type check)
  - Makefile:48-50 (`lint` runs `lint-architecture` and `uv run ruff check .`)
  - pyproject.toml:45 and :55 (`mypy>=1.0` sits in the optional `dev` extra, unpinned)
  - pyproject.toml:210-218 (`[tool.mypy]` block; it sets no `files`)
  - .github/workflows/test.yml:100-106 (CI runs ruff check and ruff format only)
  - .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/artifacts/reflect-pre-1/artifacts/coverage-matrix.md:15 and :29 (INF-009, the spec line source.md:32, has match `none` and no task)
- applies to: Task 1 (first step) and Task 5
- suggested_fix: (1) First step of Task 1: install the `dev` extra once through `uv` so mypy and the pinned ruff are both present, then run the type-check command on `src/superclaude/cli/sweep/classify.py` and `tests/sweep/test_classify.py` and save `./artifacts/t1-mypy-before.txt` with the command, mypy version, exit status and error count. (2) In Task 5 run the identical command and save `./artifacts/t5-mypy-after.txt`, which must itself state the baseline count, the after count, the mypy version and the exit status, so the Task 5 reviewer sees the comparison in that task's own files. (3) Add an acceptance bullet: no normalized error message (line numbers removed) in the after log is absent from the baseline log. (4) No waiver, because the item comes from the spec. The exact install command form is not verified here and must be confirmed by the plan author under the plan's "only through `uv run`" rule (plan:22).
- merged from: qa-2 (Variant 2); invariant probe INV-001, INV-002, INV-003, INV-004, INV-014

<!-- Source: Variant 1 (reviewer-1-card.yaml), finding R1-F2, with invariant probe INV-009 - merged per Change #4 -->
### F-3

- id: F-3
- final grade: Medium
- blocking_reason: null
- claim: WORKER-CONTRACT.md line 362 says the sweep label still reads the exempt rows as frozen, which is false for the four exempt codes after Tasks 1 and 2, and a test pins that sentence, but the plan records no follow-up.
- evidence:
  - src/superclaude/core/WORKER-CONTRACT.md:362 ("it still reads the exempt rows above as frozen")
  - src/superclaude/core/WORKER-CONTRACT.md:355 (the exemption for the four codes)
  - tests/skills/test_worker_contract.py:7525 (pins the sentence "it still reads the exempt rows above as frozen")
  - source.md:31 (no edit to WORKER-CONTRACT.md)
  - plan:19 (the plan's constraint forbids editing WORKER-CONTRACT.md)
- applies to: plan Constraints and the final report
- suggested_fix: Add one line to the final report naming a separate follow-up that changes WORKER-CONTRACT.md:362 and tests/skills/test_worker_contract.py:7525 together.
- merged from: R1-F2 (Variant 1); invariant probe INV-009

<!-- Source: Base (original), finding R3-2, with invariant probe INV-008 and contradiction X-002 - merged per Change #5 -->
### F-4

- id: F-4
- final grade: Medium
- blocking_reason: null
- claim: Task 5's second test does not say where D2's contract file goes, so with the helper's default path and two rows in /w1 no contract is attached to D2, its policy is None and the "D2 frozen" assertion fails.
- evidence:
  - plan:92 (Task 5 test 2 names D2's report folder `/w1/.dev/reports/run2` and its reason `E-QA-FAIL` but no contract path)
  - tests/sweep/test_classify.py:154-159 (the `contract()` helper defaults to `/sweep-root/.dev/reports/run/return-contract.yaml`)
  - src/superclaude/cli/sweep/classify.py:728-736 (a contract joins a row only when its folder equals a report folder named in the row's text, or its path is named in the text)
  - src/superclaude/cli/sweep/classify.py:739 (the fallback join needs exactly one row in the worktree; `/w1` has two)
- applies to: Task 5, second test
- suggested_fix: State D2's contract as `contract("failed", path="/w1/.dev/reports/run2/return-contract.yaml", reason="E-QA-FAIL")`, and require both tests to assert that D1's row carries the exempt contract (reason `E-NO-SOURCE`) so test 1 cannot pass without joining it; the attribute name is not given because it was not read.
- merged from: R3-2 (Variant 3, base); invariant probe INV-008; contradiction X-002 (Variant 1 "required and present")

<!-- Source: Base (original), finding R3-3, with invariant probe INV-006 and INV-007 - merged per Change #6 -->
### F-5

- id: F-5
- final grade: Medium
- blocking_reason: null
- claim: The rule "compare whole tokens, never by substring" (plan:20, plan:35) has no test, so an implementation that matches by substring would pass every planned case.
- evidence:
  - plan:20 (never match by substring)
  - plan:35 (`_freeze_codes` compares by equality, never by substring)
  - plan:64 (the planned cases use the four exact codes or codes that share no part with them)
  - src/superclaude/cli/sweep/classify.py:109 (`_STOP_CODE` returns a whole token, so `E-NO-SOURCES` is one code that is not in the exempt tuple)
  - src/superclaude/cli/sweep/classify.py:184-190 (`_stop_codes` and `_freeze_codes`)
- applies to: Task 3 case list and its count bullet (plan:64, plan:67)
- suggested_fix: Add one `failed` case with reason `E-NO-SOURCES` expecting `"frozen"` (the regex returns it as one token that is not in the tuple); update the counts to nine None and nine frozen (eight that must stay frozen plus the pinned E-RESUME-NEEDED case).
- merged from: R3-3 (Variant 3, base); invariant probe INV-006, INV-007

<!-- Source: Variant 1 (reviewer-1-card.yaml), finding R1-F3 - merged per Change #7 -->
### F-6

- id: F-6
- final grade: Note
- blocking_reason: null
- claim: No planned case covers a blocked record that names only an exempt code and no /sc:implement command, a path that also flips from frozen to None.
- dissent: invariant probe INV-012 argued Medium.
- evidence:
  - plan:64 (every blocked case carries command `/sc:implement x`)
  - src/superclaude/cli/sweep/classify.py:533-539 (a blocked record with an exempt code and no command reaches None through `other_codes`, not through the new `refused` term)
- applies to: Task 3 case list
- suggested_fix: Optionally add `blocked`, reason `E-NO-SOURCE`, no command, expecting None.
- merged from: R1-F3 (Variant 1); invariant probe INV-012 (dissent)

<!-- Source: Variant 2 (reviewer-2-card.yaml), finding qa-3 - merged per Change #8, re-graded Note -->
### F-7

- id: F-7
- final grade: Note
- blocking_reason: null
- claim: The coverage matrix omits two spans of the spec (source.md:9 "never replaces an earlier freezing record" and the "unknown, never not frozen" wording at source.md:17), which is a gap in the review's own traceability artifact, not in the plan.
- evidence:
  - source.md:9 (an exempt record never replaces an earlier freezing record)
  - source.md:17 (a non-frozen row prints `unknown`, never "not frozen")
  - .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/artifacts/reflect-pre-1/artifacts/coverage-matrix.md:5-15 and :21-29 (neither span has a row)
  - plan:92 (Task 5 test 2 pins the property that an exempt row never lifts a freeze)
  - src/superclaude/cli/sweep/report.py:652 (the existing `unknown` output; the code already prints it)
- applies to: the review's coverage matrix, not the plan
- suggested_fix: Add both spans to the matrix when it is next regenerated; no plan change.
- merged from: qa-3 (Variant 2)

<!-- Source: Base (original, modified) - verdict block per Change #9 -->
## Verdict

VERDICT: FAIL (two Blocking findings stand: F-1 and F-2)
PASS would require no Blocking finding.

<!-- Source: Base (original, modified) - convergence per Change #9 -->
## Convergence

convergence_score: 1.00 (19 of 19 diff points agreed; 18 unanimous, 1 by majority)
Convergence status is BLOCKED_BY_INVARIANTS: the HIGH unaddressed invariants INV-001 and INV-003 concern the F-2 fix text; they are folded into F-2 and were not re-debated, because depth standard has no Round 3.
Base variant: reviewer-3-card.yaml (combined score and margin are in base-selection.md).

<!-- Source: Base (original, modified) - merged-from map per Change #9 -->
## Which reviewers' findings were merged into each

V1 = reviewer-1 (analyzer), V2 = reviewer-2 (qa), V3 = reviewer-3 (refactorer, base). Each cell shows the reviewer's own finding id and label; a dash means that reviewer did not raise the finding.

| Final | V1 reviewer-1 | V2 reviewer-2 | V3 reviewer-3 | Invariant probe | Final grade |
|-------|---------------|---------------|---------------|-----------------|-------------|
| F-1 | R1-F1 (Blocking, Decision) | qa-1 (Blocking, Missing) | R3-1 (Blocking, Decision) | INV-005 | Blocking (Decision) |
| F-2 | - | qa-2 (Blocking, Missing) | - | INV-001, INV-002, INV-003, INV-004, INV-014 | Blocking (Missing) |
| F-3 | R1-F2 (Medium) | - | - | INV-009 | Medium |
| F-4 | - | - | R3-2 (Medium) | INV-008, contradiction X-002 | Medium |
| F-5 | - | - | R3-3 (Medium) | INV-006, INV-007 | Medium |
| F-6 | R1-F3 (Note) | - | - | INV-012 (dissent, Medium) | Note |
| F-7 | - | qa-3 (Medium) | - | - | Note |

<!-- Source: Base (original, modified) - corrections per Change #9 -->
## Corrections to reviewer claims

- (a) R1-F1 and R3-1 say probe_before.txt shows these cases as frozen: it holds six None-case rows (probe_before.txt:1-6); line 12 is a control; the other three hold by code reading (classify.py:189-190, :533-539).
- (b) R1 `checked` says the spec is fully covered: source.md:32 has no task.
- (c) R1-F2 uses post-execution deviation terms ("Necessary deviation or Authorized expansion") in a pre-execution review.
- (d) qa-1's reason Missing becomes Decision, because the consensus fix deletes a named acceptance check instead of adding a deliverable.
- (e) qa-3 Medium becomes Note, because the defect is in the review's own matrix and no plan text changes.
- (f) R3-1's two fix options are dropped: option 1 cites a path the QA reviewer may not read (qa.md:350), and option 2 reorders Tasks 3 and 4 ahead of Tasks 1 and 2.

<!-- Source: Base (original, modified) - accepted risks per Change #9 -->
## Accepted risks and non-findings

- INV-010 (UNVERIFIED): a real blocked panel-FAIL question text may carry other `E-` tokens, which would keep that record frozen; no real question was read. Recorded for the owner of the sweep, not a finding.
- INV-011: the label is dropped for any failed record with these codes, not only /sc:implement records; this is consistent with how E-RESUME-NEEDED is handled. Accepted, not a finding.
