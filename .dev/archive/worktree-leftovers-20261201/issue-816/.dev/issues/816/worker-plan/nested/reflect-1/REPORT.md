```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.83
citations_total: 30
citations_revalidated: 30
citations_dropped: 3
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Reflection report (UC-1, pre-execution): issue 816 plan

- Spec: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/source.md` (architecture design for the issue watcher alert after three bad cycles)
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md` (7 tasks, 5 phases)
- Verdict: **FAIL**. Three Blocking findings (B-1, B-2, B-3). Merge method: adversarial (3 reviewer cards, 2 debate rounds), convergence 0.71 (12 of 17 debated points), unresolved conflicts 5, all about the grade of B-3.
- Reviewers: card 1 analyzer (sonnet class) FAIL, card 2 qa (haiku class, model identity unverified: `identity_mismatch_suspected`) FAIL, card 3 refactorer (opus class) PASS. Card 3's own advocate withdrew the PASS in round 2 because it never read the spec spans that hold the Blocking items.
- Calibration: C 0.77, 0.86, 0.87; calibrator_diversity degraded (all classes were used by reviewers).
- Merged verdict file: `/home/coder/workspaces/worktrees/IronClaude/issue-816/.dev/issues/816/worker-plan/nested/reflect-1/adversarial/merged-verdict.yaml`.

## Inferred requirements (Pass 2)

38 rows `INF-001` to `INF-038` were extracted; each quote was verified by script against its cited line of `source.md` at emission (0 dropped). Union coverage 35 of 39 (0.8974). The four unmapped rows (`R-1`, `INF-002`, `INF-009`, `INF-030`) were checked by all three reviewers against the plan and are matcher misses, not gaps. The full table is `artifacts/coverage-matrix.json`.

## Findings

### Blocking

**B-1. Task 7: the W6 snippet is not required to pass `complete`.**
- **Location:** plan lines 124 and 129 (acceptance), against spec line 221.
- **Evidence:** `TASK-WF-designReport-20261201-114648.md:97` says no production code reads the cron log and the Task 7 snippet does; `:101` tests the reducer only with `complete=False` passed in; `:124` and `:127-131` never mention `complete`. `source.md:221` says the caller derives `complete` as `not tail.exhausted and tail.read_error is None` for each source.
- **Consequence:** a snippet that takes the default `complete=True` passes every Task 7 bullet and turns off the `truncated_coverage` guard that Task 5 builds, so W6 can report pass over cut evidence.
- **Fix:** Task 7 must require the snippet to read each source through `AuditLog.read_tail`, derive `complete` per source, pass it to `cycle.shadow_acceptance`, and add an acceptance bullet that shows the derivation.

**B-2. Task 2: the acceptance bullet contradicts the required token `unknown_reason`.**
- **Location:** plan line 58 against plan line 51.
- **Evidence:** `TASK-WF-designReport-20261201-114648.md:51` says `last_bad_reason` is a key of `audit.REASONS`, else the fixed token `unknown_reason`; `:58` says it never carries text that is not a key of `audit.REASONS`; `:54` tests only an unknown exit-0 reason. `src/superclaude/cli/issue_watch/audit.py:112` sets `REASONS = frozenset(REASON_TABLE)`, which does not contain the token. `source.md:203` carries the same token rule.
- **Consequence:** a build that follows the task text and the spec fails the acceptance check as written, and no test covers a bad line with an unknown reason.
- **Fix:** reword plan line 58 to allow the token and null, and add a bad-line-with-unknown-reason case to plan line 54.

**B-3. Task 1: nothing checks that the byte budget is counted across both files (contested grade).**
- **Location:** plan lines 36 to 43 (bullets 36 and 38).
- **Evidence:** `TASK-WF-designReport-20261201-114648.md:36` uses one 10 MiB file, which spends the whole budget before `.1` is considered; `:38` tests only when `.1` opens. `source.md:135` bounds total bytes across both files; `source.md:349` lists "budget counted across both handles" as a required reader test.
- **Consequence:** a reader that gives `.1` a fresh budget passes every Task 1 bullet and breaks the bound the plan states.
- **Fix:** add a case with a small non-empty `audit.jsonl` under budget and a large `audit.jsonl.1`, and assert the combined bytes read.
- **Grade note:** cards 1 and 2 hold Blocking (70 to 75%), card 3 holds Medium (50%). Decided Blocking by the "required deliverable absent in substance" arm. The FAIL verdict does not depend on B-3.

### Medium

- **M-1 (Task 1 and Task 2):** no bullet asserts the reader's `exhausted` value or a rotation between the two opens, and plan line 56 says rows E6, E7, E15, E21 and E23 are covered by Tasks 1 and 4, which is false for E15 (rotation) only (`TASK-WF-designReport-20261201-114648.md:56`; `source.md:133`; `source.md:148`).
- **M-2 (Task 7):** the runbook list that explains exit 1 keeps the old diagnosis, and plan line 124 never edits it (`docs/designs/issue-watcher-setup.md:332`; `TASK-WF-designReport-20261201-114648.md:124`).
- **M-3 (Task 7):** the runbook `status --json` field table gets no `cycle_streak` row, while Task 6 adds it only to the design document (`docs/designs/issue-watcher-setup.md:434`; `TASK-WF-designReport-20261201-114648.md:112`).
- **M-4 (Task 6):** the required 10.3 sentence says the SLO helper reads through `AuditLog.read_tail`, which contradicts `docs/designs/issue-watcher.md:752` and a reader that never opens `.2` to `.4` (`TASK-WF-designReport-20261201-114648.md:112`; `source.md:132`).

### Notes

N-1 `docs/designs/issue-watcher.md:367` is a stale rationale, still true for the health rule. N-2 Task 3 names no test file for its real-`AuditLog` test and the FR-021 test needs a conditional assert. N-3 the plan cites the untracked requirements file `.dev/issues/816/worker-spec/merged-requirements.md`. N-4 spec and Task 1 word the current-file `OSError` differently with the same result. N-5 the coverage matrix omits spans that held B-1 and B-3. N-6 Task 5 depends only on Task 1 although it edits `cycle.py` beside Tasks 2 and 3. N-7 the `status_report` docstring is already false about `launch-prompts.json` (`src/superclaude/cli/issue_watch/cycle.py:1578`). N-8 deleting only a clause at `docs/designs/issue-watcher-setup.md:558` could leave half a sentence.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: 0 / 30 = 0.00

## Evidence validation

`evidence-validator` re-read all 30 citations: 27 verified, 3 dropped (`plan:26` backed no claim; `plan:117` and `source:298` did not support the claim they were attached to). The report was edited to rest M-4 on `plan:112` and M-2 on `plan:124`. Details: `artifacts/evidence-validation.md`. Because citations were dropped, `status` is `partial`.

## Recommendations

### Recommendation R-001: Require the W6 snippet to derive and pass `complete`
- **File:** `.dev/tasks/to-do/TASK-WF-designReport-20261201-114648/TASK-WF-designReport-20261201-114648.md` (Task 7, line 124 and acceptance line 129)
- **Change:** require per-source `complete = not tail.exhausted and tail.read_error is None`, passed to `cycle.shadow_acceptance`, with a bullet that shows it.
- **Verifier:** Grep of the Task 7 text for `complete`; re-Read confirms the bullet.
- **Linked deviation(s):** B-1
- **Priority:** P0

### Recommendation R-002: Make plan line 58 allow `unknown_reason`
- **File:** same plan (Task 2, lines 51, 54, 58)
- **Change:** say `last_bad_reason` is a key of `audit.REASONS`, else the token `unknown_reason`, else null at count 0; add a bad-line unknown-reason case.
- **Verifier:** re-Read lines 51 to 58 shows no contradiction.
- **Linked deviation(s):** B-2
- **Priority:** P0

### Recommendation R-003: Add a combined-budget reader case
- **File:** same plan (Task 1, after line 38)
- **Change:** add the small-current-file plus large-`.1` case and assert the combined bytes read.
- **Verifier:** re-Read shows the bullet; spec line 349 requirement is met.
- **Linked deviation(s):** B-3
- **Priority:** P0

### Recommendation R-004: Fold in the Medium findings
- **File:** same plan (Tasks 1, 2, 6, 7)
- **Change:** a reader-level `exhausted` bullet and a rotation case or a corrected plan line 56; add runbook line 332 and the field table to Task 7's edit list; reword the 10.3 sentence to future tense.
- **Verifier:** re-Read of the listed plan lines.
- **Linked deviation(s):** M-1, M-2, M-3, M-4
- **Priority:** P1
