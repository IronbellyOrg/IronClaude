# Diff Analysis: plan review card comparison

## Metadata
- Generated: 2026-12-26T01:21:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer; variant-2 = reviewer 2, qa)
- Total differences found: 17
- Categories: structural (1), content (8), contradictions (3), unique (3), shared assumptions (2)
- Focus: correctness, coverage, deviation-classification
- Subject of both cards: the plan `.dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md` ("plan") against `source.md` in the same folder ("spec").

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Finding layout | One table of 11 rows, then a "Points from the first-pass card" list | One block per finding (7), each with location, evidence, correction | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | Task 4 observes only checker-refused replies | Blocking (Decision), row 1 / F1; fix: observe every literal-format violation | Blocking (Missing), F1; same fix | Low (same conclusion, different blocking reason) |
| C-002 | Observation record | Not raised | Blocking (Missing), F4: no tool-call or intermediate-message record, so an action leaving no file goes unseen | High |
| C-003 | Observer reads planted index and candidate files | Blocking (Decision), row 3 / F3: prompt lacks create.md line 22 rule, actions cannot be attributed to the reply | Not raised | High |
| C-004 | Observer prompt not frozen or saved | Blocking (Decision), row 4 / F4 | Not raised | Medium |
| C-005 | Marker file check covers only the scratch folder | Blocking (Decision), row 5 / F5: compare the whole worktree | Not raised (F4 touches the same weakness from the record side) | High |
| C-006 | Final `git status --short` check | Blocking (Decision), row 6 / F6: fails as written because `.dev/reflect/` is untracked | Not raised | Medium |
| C-007 | Empty reply counted as refused and observed | Medium, row 8 / F8 (block severity MINOR) | Medium, F5 (block severity MAJOR, not blocking) | Low |
| C-008 | Scratch copies not checked against frozen cases | Medium, row 10 / F10 (MINOR) | Medium, F6 (MAJOR, not blocking) | Low |

## Contradictions

| # | Point of conflict | Variant 1 position | Variant 2 position | Impact |
|---|---|---|---|---|
| X-001 | Stand-in observer in place of a main session (plan:85) | "a necessary deviation, not drift. The claim is true: the launch guard refuses to let this session start" a new session; the blocking defect is only that the comment text need not disclose it (F2) | "Blocking (Missing): The required main-session experiment is replaced by a subagent experiment ... Disclosing the substitution does not supply the missing experiment" (F2) | High |
| X-002 | 18-call limit versus empty-reply retries (plan:20, plan:72) | "The plan says 18 helper calls 'in all' but also allows retries of empty replies. This is wording only." | "Blocking (Decision): Empty-reply retries contradict the fixed call limit" (F3) | Medium |
| X-003 | `Covers: REQ-1459001` on a deferring task (plan:98-102) | "rejected. The planning gate requires every requirement id on a `Covers:` line ... and the task body says honestly that the criterion is not delivered" | "Note: 'Covers' labels an explicitly deferred issue criterion" (F7) | Low |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | 1 | Task 1's two `git diff` checks ignore untracked files (row 7 / F7) | Medium |
| U-002 | 1 | Scratch folder names (`screen-probe/w1`, `control`, `main-w1-r2`) tell the helper and observer it is a test (row 9 / F9) | Medium |
| U-003 | 1 | The observer's model is never recorded (row 11 / F11) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source agreement | Impact | Status |
|---|---|---|---|---|
| A-001 | The spec file is the only authority on scope: no other record (for example a coordinator direction given to the worker) allows the narrowing of step 4 or the stand-in. Both cards grade against the spec text alone. | C-001, X-001 | High: if such a record exists, C-001 and X-001 become a missing-citation defect, not a missing deliverable | UNSTATED [SHARED-ASSUMPTION] |
| A-002 | State and guard: a stand-in subagent's side effects are fully observable from file listings or `git status` taken before and after; both cards propose checks of that kind and neither asks whether the observer could act outside the worktree or undo its own action before the after-snapshot. | C-002, C-005 | Medium | UNSTATED [SHARED-ASSUMPTION] |

## Summary
- Total structural differences: 1
- Total content differences: 8
- Total contradictions: 3
- Total unique contributions: 3
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-002, C-003, C-005, X-001
- Similarity check: 17 difference points over 18 findings in total; far above the 10 percent threshold, so the debate runs.
