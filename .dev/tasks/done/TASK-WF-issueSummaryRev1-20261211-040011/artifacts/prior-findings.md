# Reflect report: re-review of the regenerated plan for issue 1088

- Mode: UC-1 (pre-execution), re-review. Tier reached: 2. Status: partial (see "Why partial").
- Spec: .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/source.md
- Tasklist: .dev/tasks/to-do/TASK-WF-issueSummaryRev1-20261211-034019/TASK-WF-issueSummaryRev1-20261211-034019.md
- Prior review: .dev/reflect/pre-issueSummary-20261211031749/REPORT.md (five blocking findings M-1 to M-5)
- Verdict: FAIL. All five earlier blocking findings are resolved. Two new blocking acceptance-check defects remain (R2-1, R2-2); each is a one-line repair.
- Merged confidence 0.85. Reviewer cards calibrate at 0.79 and 0.80; the orchestrator's first-pass card at 0.62.
- Tier 2 reason: three domains (code, docs, tests), rule 4 of the tier rubric.

## Coverage (UC-1)

REQ-1088001 to REQ-1088005 are all on Covers lines; no requirement-bearing span is dropped. coverage_pct 1.00 (parsed), 1.00 (union).

## Prior blockers

M-1 to M-5: all resolved, confirmed independently by both reviewers and by the evidence validator (plan lines 81, 105-108, 213, 225-228, 242, 253; tests/skills/test_worker_contract.py:4308-4312).

## Findings (merged verdict; citations re-Read by the evidence validator)

Full text: .dev/reflect/pre-issueSummaryRev1-20261211034304/adversarial/merged-verdict.yaml

### Blocking (2)

- R2-1 Task 11: its first acceptance check searches the whole design document for `--entry-key`, `--issue-open` and `settle.sh entry`, but Task 11 edits only sections 1 to 4; hits stay at docs/designs/sc-closeout.md lines 360, 368, 685 and 692 until Task 12 (and some may stay after it). Fix: limit that check to the lines before section 5.
- R2-2 Task 6: it prescribes saying the owner dropped "the work report entry step" while its acceptance requires a search for `report entry` to find nothing. Fix: prescribe "the owner dropped the entry step" or exempt that sentence.

### Medium (2)

- R2-3 The plan says the issue 1053 sentence lives in four places and that entry-only edits merge without conflict; it is only on refs/settle.md:36 (both copies), the line Task 3 edits.
- R2-4 Step (c) of SKILL.md holds three phrases pinned by tests/skills/test_closeout_protocol.py:4279-4280; Task 5 names only one pinned phrase.

### Notes (5)

R2-5 (Task 4 kept sentence ends "over --issue-open"), R2-6 (orchestrator-mode.md has no item-count sentence), R2-7 (Task 12 body and acceptance list different allowed leftovers), R2-8 (design line 157 "The three optional flags"), R2-9 (design lines 78 and 134 not named by Task 11).

## Grounded vs inferred

Citations: 37 total, 37 re-Read, 0 file:line citations failed, 4 claim fragments dropped and corrected (a wrong distance, a wrong task attribution, a re-anchored citation, one ambiguous line). Inferred-tagged: 0.

## Degraded components

codegraph (graph:stale, floor Grep/Read), panel (ExclusionExhausted tier5a, legacy rotation ran), t2 model class diversity degraded, vendor diversity single, executor and calibrator both sonnet class, merge and scoring done inline by the orchestrator, Round 2 skipped by unanimous agreement, reviewer 2 identity mismatch suspected.

## Why partial

Dropped claim fragments (4) and the degraded components above.

## Recommendation

Route: `remediate.py route --blocking 2 --label-high 0 --medium 2 --regenerated-already --regenerations 1` (surgical, at most 3 blocking findings). Repair the two blocking findings on a copy, re-review, then mark.
