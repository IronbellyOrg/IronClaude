# Diff Analysis: reviewer card comparison (plan review of issue 1766, part 05)

## Metadata

- Generated: 2026-12-26T11:00Z
- Variants compared: 2 (variant 1 = reviewer-1-card, persona analyzer; variant 2 = reviewer-2-card, persona qa)
- Total differences found: 18
- Categories: structural (1), content (9), contradictions (1), unique (5), shared assumptions (2 promoted)
- The plan under review: `.dev/tasks/to-do/TASK-WF-part05Source-20261226-102847/TASK-WF-part05Source-20261226-102847.md` ("plan"). Its source: `source.md` in the same folder ("source").
- Points C-008 and C-009 come from the first-pass card (`../../reflection-card.yaml`) and its blind calibration (`../../artifacts/tier_decision.yaml`); neither reviewer card raises them as a finding, and the debate must settle them too.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|---|---|---|---|
| S-001 | Card layout | Status table, one short block per finding with a "Fix" line, a list of what was checked, findings block | Header lines, "In plain words", status table, one prose section per finding, limits, findings block | Low |

## Content Differences

| # | Topic | Variant 1 approach | Variant 2 approach | Severity |
|---|---|---|---|---|
| C-001 | The search check of Task 5 (plan line 166) against the test of plan line 137 | F1, blocking: the search over `src/` and `tests/` for `prompt_for_api_key` can never print nothing, because the new test names it. Fix: search only `src/` | F1, blocking: the same defect. Fix: narrow the search to definitions and calls in product code | Low (same defect, both blocking; the fix wording differs) |
| C-002 | The proof of Task 1 (plan lines 42-49) | F2, blocking: each stand-in writes a file named after itself and nothing clears the files between the two runs, so a leftover file can make `proof-b` look started and hide that `proof-a` was not started; the result decides whether Task 5 is built | Not raised | High |
| C-003 | The message "the stored key was replaced by a reference to `NAME`" (source line 68, plan line 152) | F3, blocking: no test and no criterion checks it, and the plan does not say to read the old entry before the removal; read after the add, the reference is always found and the message never printed | Not raised | High |
| C-004 | The same message for an old entry that never held a key | F4, Medium in the text and MINOR in the block: plan line 152 prints it for any replaced entry without the reference, also one registered without a key or one in project or local settings; the source limits it to an entry "with a typed key" | Not raised | Medium |
| C-005 | Scope of the proof | F5, Medium in the text and MINOR in the block: the proof registers in the user's settings only, but Task 5 sends the reference for every `--scope`, so a `local` or `project` registration is never shown to expand | Not raised | Medium |
| C-006 | The source's folder-wide acceptance run (source line 128) | Not raised (the first-pass card's F2 raises it) | F2, Medium: the command goes to the coordinator (plan line 28) and no task checks or records its result; the passing record of plan line 182 is six files | Medium |
| C-007 | The review's own coverage record | Not raised | F3, Medium: two obligations of the source have no row of their own (use `read_user_mcp_entry`, source line 38; all new tests in the new file, source line 137); the plan delivers both | Low (a defect of the review record, not of the plan) |
| C-008 | The dry-run test of plan line 140 and the count of plan line 164 | Says in its closing text: the first-pass finding holds only if the test is split into two cases; as one test it fails today on the older-entry case. Not reported as a finding | Not raised | Medium |
| C-009 | The stored shape of a gateway entry (plan lines 66, 72) | Not raised; says it did not check how Claude Code stores entries | Not raised | High (first-pass F3; the calibrator says it is probably graded too low) |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|---|---|---|---|
| X-001 | How many blocking findings, and how grades are labelled | "FAIL, with 3 blocking and 2 medium findings"; the two medium ones are `MINOR` in the findings block | "verdict: FAIL", 1 blocking and 2 medium; the two medium ones are `MAJOR`, `blocking: false` in the block | Medium: the verdict FAIL agrees; the count of blockers (3 against 1) and the labels do not |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | The proof can pass on leftover files (F2) | High |
| U-002 | 1 | The replaced-key message is unchecked and its lookup order is unstated (F3) | High |
| U-003 | 1 | The replaced-key message can be false (F4) | Medium |
| U-004 | 1 | The proof covers one settings location only (F5) | Medium |
| U-005 | 2 | Two source obligations have no coverage row (F3) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|---|---|---|---|
| A-001 | Both cards audit Task 5 as if it is built | Every finding on Task 5 (C-001, C-003, C-004, C-005) matters only when the proof of Task 1 ends `proof: succeeded`; with any other first line Task 5 changes no file. Neither card says whether its findings still block when the proof is not run | UNSTATED | Yes, [SHARED-ASSUMPTION] A-001 |
| A-002 | Neither card questions the gateway match rule | The state Claude Code stores for a gateway added with `--transport sse` has the keys `type` = `sse` and `url` = the endpoint, the guard that plan lines 66 and 72 compare against. Nothing in the repository shows this, and the tests write the same assumed state | UNSTATED | Yes, [SHARED-ASSUMPTION] A-002 (same subject as C-009) |
| A-003 | Both cards on C-001 | A test that checks the absence of an attribute must spell its name | STATED (variant 2: "without disguising the test's attribute name") | No |

## Extra points from the blind calibration of the first-pass card (for the advocates and the fault-finder)

- E-1: can a key value reach process arguments, a printed command, dry-run output, an error text or stored settings under the plan?
- E-2: can an unset variable, or a failed add after a removal, delete a user's working entry?
- E-3: with `proof: failed` or `proof: not run`, do the later criteria, tests and documents still make sense?
- E-4: running without a shell on Windows, where `npx` and `claude` are `.cmd` files (plan line 111 keeps `cmd /c` there).
- E-5: callers and tests of `_run_command` beyond those the plan names.

## Summary

- Total structural differences: 1
- Total content differences: 9
- Total contradictions: 1
- Total unique contributions: 5
- Total shared assumptions surfaced: 3 (UNSTATED: 2, STATED: 1, CONTRADICTED: 0)
- Diff points that count for convergence: S-001, C-001 to C-009, X-001, A-001, A-002 = 13
- Highest-severity items: C-002, C-003, C-009 (with A-002)
- Taxonomy: L1 (wording, labels): S-001, X-001, C-007. L2 (structure of the plan and its checks): C-001, C-006, C-008, A-001. L3 (state, guards, boundaries): C-002 (state left between two runs), C-003 (order of the read and the removal), C-004, C-005, C-009 and A-002 (the guard on the stored entry).
