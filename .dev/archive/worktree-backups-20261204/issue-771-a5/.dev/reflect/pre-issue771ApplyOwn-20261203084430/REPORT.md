# Reflect report (UC-1, pre-execution) - issue 771 amendment A5 plan

status: partial (see Not run)
Spec: .dev/tasks/to-do/TASK-WF-issue771ApplyOwn-20261203-084224/source.md
Plan reviewed: .dev/tasks/to-do/TASK-WF-issue771ApplyOwn-20261203-084224/TASK-WF-issue771ApplyOwn-20261203-084224.md
Tier: 2 (rule 4, S_domains = 3). Reviewers: analyzer (sonnet), qa (haiku), refactorer (opus). Tier 1 calibrated confidence C = 0.57.
Verdicts: analyzer PASS (no blocking), qa FAIL (1 blocking), refactorer FAIL (2 blocking).

## Findings (merged by the orchestrator; each re-read in the files by the orchestrator)

- B1. Blocking (Decision): Task 1's acceptance bullet requires `uv run pytest tests/issue_pipeline -q` to pass "after Tasks 2 and 3", but Tasks 2 and 3 depend on Task 1. Evidence: plan Task 1 acceptance; `tests/issue_pipeline/test_handoff.py:816` asserts `SUBMIT_AUTHORIZED is False`; `tests/issue_pipeline/test_handoff_cli.py:237` asserts `blocked` / `submit-not-authorized`. After Task 1 alone those tests fail, so a per-task check on Task 1 cannot pass. Fix: move the suite check to Task 3 (it is already in Task 3).
- B2. Blocking (Missing): after the switch opens, `src/superclaude/core/WORKER-CONTRACT.md` line 23 (a governed work agent "keeps every outward action off (WC-9)"), line 24 (`/sc:pr-submit` stays off workers while decision D3 keeps it off), WC-9 at line 42 ("no brief can turn it on"), and the brief head lines 22 and 25 of `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` ("Local commit: not authorized", "Outward actions: none") forbid exactly what a level `full-submit` agent must do. The plan changes none of them, so the "notice and merge check run" sentences would be false in effect. The owner ruled "Yes" on 2026-12-03: reconcile them in this pull request. Fix: add Phase 5 with three tasks (contract exception, brief head for `full-submit`, tests).
- B3. Blocking (Decision): Task 4's new H3 sentence says `handoff-mark` refuses `full-submit` at H3 before `adopt-create`. In the code the refusal is in the H7 `handoff-mark --to start-reserved` (`src/superclaude/cli/issue_pipeline/handoff.py:616-623`), after the H6 adoption row exists, so Task 4 would write a false mechanism and Task 6 would pin it with a test. Fix: delete the H3 refusal sentence and recast Task 6 to drop the H3 pin and the `full-submit-after-adopt-create` mutation.
- M1. Medium: Task 7 gives the manual-launch `--submit` ban a new reason that does not fit its paragraph (`refs/claim.md:183`, "No coordinator will start this agent").
- M2. Medium: Task 9 puts current line numbers in design row F12 whose header says all line numbers are of the baseline commit (`docs/designs/issue-closeout-coordinator-route.md:3`).
- M3. Medium: Task 3 does not state that the post-refusal path of `mark` needs nothing extra (low risk; the non-submit levels already reach `written` with the same sets, `tests/issue_pipeline/test_handoff.py:843-848`).
- Notes: Task 4's word "keep" for a sentence that does not exist yet; Task 6 must copy the new sentence verbatim.

follow-up candidates (Medium, not repaired): M1, M2, M3.

## Not run

Per-card blind calibration of the three reviewer cards, the sc-adversarial merge (Wave 4), the evidence-validator pass (Wave 5) and the promotion wave were not run: the run stopped at the owner decision on B2 and was then handed to the plan repair. `merge_method` is therefore not set and `evidence_validator_ran` is false. The findings above were verified by the orchestrator reading the cited lines directly.
