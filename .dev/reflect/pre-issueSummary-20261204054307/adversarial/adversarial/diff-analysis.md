# Diff Analysis: reviewer-card comparison (pre-execution audit of plan TASK-WF-issueSummary-20261204-053637)

## Metadata

- Generated: 2026-12-04T05:56:00Z
- Variants compared: 3 (variant-1 = analyzer / sonnet alias, variant-2 = qa / haiku alias, variant-3 = refactorer / opus alias)
- Mode: A (`--compare`), `--depth standard`, focus: correctness, coverage, deviation-classification
- Total differences found: 26 diff points that enter the debate
- Categories: structural (4), content (15), contradictions (4), unique (see U table; 6 high-value), shared assumptions (3 promoted)
- Taxonomy tags (AD-5): L1 surface = S-001, S-002, S-004; L2 structural = S-003, C-005, C-006, C-012, C-013, C-015, X-001, A-002; L3 state mechanics = C-001, C-002, C-003, C-004, C-007, C-008, C-009, C-010, C-011, C-014, X-002, X-003, X-004, A-001, A-003

## Structural Differences

| # | Area | Variant 1 (analyzer) | Variant 2 (qa) | Variant 3 (refactorer) | Severity |
|---|------|----------------------|----------------|------------------------|----------|
| S-001 | Verdict statement | none stated; findings only | "Verdict: FAIL" in header | "Verdict: FAIL, 4 blocking" in header | Low |
| S-002 | Deviation-class label on each finding | none | every finding starts "Drift" although the plan is not code | none | Medium |
| S-003 | Extra sections | none | "Adherence summary" (13 units, 11 adherent) | "Correctness gaps (advisory)" table | Low |
| S-004 | Grade cell contents | grade plus scope text in one cell (F1, F2) | grade only | grade, with a parenthetical `(consumer-unknown)` once | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Task 6: how `KEPT_AT_SLACK` is evidenced and bounded | F1 Blocking (Decision): the fixtures hold a worker report time equal to `dispatch.completedAt`, so the "stop as blocked" branch is never reached and the executor would set a near-zero slack; the upper bound is a plan invention | not addressed (QA-2 covers only the skip case) | F1 touches it only through Task 8's dependency, and predicts the fixtures hold no admit time so Task 6 is "likely" to stop blocked | High |
| C-002 | Task 7: kept copies reaching the wrong row through the old `_contract_for` path logic | F2 Blocking (Decision): `under` fallback and named-path logic still see kept copies; `_rule_finished` never compares `kept_dispatch` with the row | not addressed (Task 7 listed as sound) | F5 Blocking (Decision): same defect, same fix | High |
| C-003 | Task 5: what "parses as a mapping through `_contract_from_text`" really enforces | not addressed (symbol listed as existing) | QA-3 Blocking (Decision): helper turns bad YAML into `{}` and a null status equals a null admitted status | F6 Medium: writer should reuse the reader's parsing so both normalise `worker_status` the same way | High |
| C-004 | `receipt.yaml` serialisation: unquoted `kept_at` loads as a datetime and `parse_time` returns None | F3 Medium | not addressed | F7 Medium (with the missing round-trip test) | Medium |
| C-005 | Task 8 dependency on Task 6 | not addressed | not addressed | F1 Blocking (Decision): add Task 6 to `Depends on:` | Medium |
| C-006 | Task 9 and the pinned phrase in tests/skills/test_worker_contract.py | "no existing test pins lines 292-293" (sound-check) | not addressed | F3 Blocking (Missing): the phrase "the coordinator merges the child branch into the feature branch, then removes the child" is pinned and the planned edit breaks it | High |
| C-007 | Task 5: the `worktree removed: contract gone` source row staying beside an accepted copy | not addressed | not addressed | F4 Blocking (Decision): the row forces could not determine through `_source_flags` | High |
| C-008 | The "sweep writes no file" acceptance wording versus the sweep's own report under `.dev/sweeps/` | not addressed | QA-1 Blocking (Decision): Task 8 and Task 10 checks can pass while the sweep writes files | F10 Note: constraint wording about `.dev/issues/` and `.dev/tasks/` | Medium |
| C-009 | "A kept failed or blocked contract is never finished" versus the guard-refused branch of `_rule_finished` | F4 Medium | not addressed | not addressed | Medium |
| C-010 | New "never run the removal before `--check`" rule versus "a discarded experiment is removed without merging" | not addressed | not addressed | F9 Medium (consumer-unknown) | Medium |
| C-011 | New rule phrase "bound to" is vacuous (already in WORKER-CONTRACT.md lines 93 and 367) | not addressed | not addressed | F8 Medium | Low |
| C-012 | Task 10 `Depends on:` omits Tasks 4 and 8 | not addressed | not addressed | F2 Medium | Low |
| C-013 | Source routing statement (`/sc:design`) absent from the coverage matrix | not addressed | QA-4 Note | not addressed | Low |
| C-014 | Kept copy `mtime` is the keep time, so blocked wait age is wrong | F7 Note | not addressed | not addressed | Low |
| C-015 | Task 4 `.gitignore` test must skip comment and `!` lines | F6 Note | not addressed | F11 Note | Low |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Is `WORKER-CONTRACT.md:292` pinned by a test? | "Task 9: no existing test pins lines 292-293" | not addressed | `test_worker_contract.py:488-496` pins the phrase; Task 9's own acceptance check fails | High |
| X-002 | Will the Task 6 "stop as blocked" branch be reached? | never reached: the fixtures contain a worker report time | not addressed | likely reached: no admit time in the fixtures | High |
| X-003 | Grade of the Task 6 skip-text mismatch (skip when either timestamp is absent but the text says "dispatch_ended absent") | not addressed | Blocking (Decision) (QA-2) | Note (F13) | Medium |
| X-004 | Grade of the Task 5 gone-row issue: Variant 3 grades Blocking (Decision), while Variant 2 states Task 5 covers its checks and Variant 1 states the source row logic is sound | sound (`_source_flags` note) | sound (Task 5 explicitly covers) | Blocking (Decision) | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|--------------|------------------|
| U-001 | 1 | Fixture evidence that `completedAt` equals the worker report time, so Task 6's evidence cannot measure admit delay | High |
| U-002 | 1 | `_rule_finished` guard-refused branch finishes a row with no contract | Medium |
| U-003 | 2 | Missing-start branch of the window check and parser behaviour of `_contract_from_text` | High |
| U-004 | 2 | Source routing line (`/sc:design`) not dispositioned | Low |
| U-005 | 3 | Pinned rule-phrase test and the vacuous "bound to" phrase | High |
| U-006 | 3 | Gone-row interaction with `_source_flags`, dependency-graph gaps, partial/partial correctness gap | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | The plan executor runs tasks in numeric order, so a missing `Depends on:` edge only matters when an earlier task stops blocked | Variants 1-3 all treat numeric order as safe; Variant 3 F1 depends on it | Medium | UNSTATED, promoted |
| A-002 | The sweep writing its own report files under `.dev/sweeps/` is compatible with the acceptance wording "the sweep writes no file" | Variants 1 and 3 do not flag it; Variant 2 does (QA-1) | Medium | UNSTATED, promoted |
| A-003 | Every reviewer's plan line numbers still match the plan file as it stood when the briefs were written (plan not edited since 05:42) | all three cite plan line numbers | Low | UNSTATED, promoted |

## Summary

- Total structural differences: 4
- Total content differences: 15
- Total contradictions: 4
- Total unique contributions: 6
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-003, C-006, C-007, X-001, X-002
- Debate points counted: S 4 + C 15 + X 4 + A 3 = 26
