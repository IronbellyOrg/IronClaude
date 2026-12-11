# Diff Analysis: reviewer-card Comparison

<!-- Step 1 output of sc:adversarial Mode A; produced by an analytical agent (general-purpose, read-only), persisted unchanged by the orchestrator 2026-12-10T22:05Z -->

## Metadata

| Field | Value |
|---|---|
| Timestamp | 2026-12-10, run `pre-TASK-WF-remediationSourc-20261210-214456-20261210214654` |
| Variant count | 2 |
| Variant 1 | `variant-1-original.md`: analyzer persona, Sonnet (self-reported), FAIL, 8 findings (F1 CRITICAL and blocking, F2 MAJOR, F3 to F8 MINOR), plus a list of things it checked and found correct, and a list of risks the plan does not fix |
| Variant 2 | `variant-2-original.md`: qa persona, Haiku (not verified), FAIL, 2 findings (F1 MAJOR/HIGH and blocking, F2 MINOR/LOW), plus an adherence summary (66 units, 63 adherent) |
| Counts | Structural 7, Content 13, Contradictions 3, Unique 13, Shared-assumption rows 7 (3 promoted to UNSTATED A-NNN rows) |
| Verification method | Read-only checks against the plan, its `source.md`, the design `.dev/troubleshoot/bug-the-ironclaude-ask-net-orca-automations-20261210193921/adversarial/merged-output.md`, `artifacts/coverage.yaml`, the code under `/tmp/integ-src/src` (classify.py, probes.py, report.py, relay.py, WORKER-CONTRACT.md), and `tests/skills/` plus `tests/issue_pipeline/`. No tests were run. |

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Tag |
|---|---|---|---|---|---|
| S-001 | Body form | Prose sections: verdict, things checked, findings, risks, findings block (V1:10-58) | A deviation table, then an F1 rationale, an adherence summary, notes and the findings block (V2:16-45) | Low | L1 |
| S-002 | Positive verification record | Has a "What I checked and found correct" section listing line numbers, test targets, callers and task order (V1:12-21) | Has none; gives aggregate counts instead: "Spec units audited: 66 ... fully adherent at plan level: 63" (V2:31) | Medium | L2 |
| S-003 | Residual-risk section | Separate "Risks the plan does not fix" section with 3 items (V1:41-45) | Only a Notes paragraph about the limits of the review (V2:36-38) | Medium | L2 |
| S-004 | Severity scale | CRITICAL/MAJOR/MINOR, same in body and block (V1:25-39, V1:50-57) | Table says HIGH/LOW (V2:18-19), block says MAJOR/MINOR (V2:43-44); card disagrees with itself | Low | L1 |
| S-005 | Category scheme | findings-v2 categories only (V1:50-57) | Deviation-taxonomy "Drift" in the table (V2:18-19) plus findings-v2 categories in the block (V2:43-44) | Low | L1 |
| S-006 | Model self-report | "claude-sonnet-5-5 (harness reports claude-gw-tier1b)" (V1:60) | "not independently verified" (V2:47) | Low | L1 |
| S-007 | Citation targets | Cites the code as role `spec` with repo-relative paths, e.g. classify.py:758-777 (V1:50) | Cites source.md:3 and :28 as spec and puts the code only in the table (V2:18, V2:43) | Low | L1 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Tag |
|---|---|---|---|---|---|
| C-001 | Why production never joins Orca-worker cut tails | Rests on `JOIN_PATH = "B"` (classify.py:42) and `_join_path_b` :758-777 (V1:25). **Partly held.** `JOIN_PATH` only feeds `_origin_unknown` (classify.py:894); the path-A branch in `_join_transcripts` runs whatever its value (:816-825), so the constant alone does not prove the point. | Rests on `session_join` being Orca's `assigneeHandle`, a terminal handle, not a Claude session id (probes.py:575-581, V2:24), and on :768-777 and :826-831 (V2:25). **Held.** probes.py:581 reads `assigneeHandle`; an incomplete tail goes to `j.left` and returns (:768-777). | High | L3 |
| C-002 | Fix for the blocking finding | Two options: keep Orca workers strict with `stale and idx not in joins.left` and a path-B test, or accept the reach, drop the claim and widen the Task 1 sentence; check the live ids first (V1:25). **Held as feasible.** The unjoined loop skips only `joins.taken` (:1069); `j.left` holds exactly the Orca-matched transcripts that were not joined (:776, :798, :801, :824). | Asks for "an explicit scope decision before execution" and names no option (V2:27) | High | L3 |
| C-003 | Task 1 acceptance test | F2: `tests/sweep/test_asks.py` and `test_report.py` name the contract only in comments; the real pins are in `tests/skills/test_worker_contract.py` and others (V1:27). **Held.** Only test_asks.py:1 and test_report.py:562, both comments; test_worker_contract.py, test_coordinator_startup_contract.py, test_confirmation_channels.py and tests/issue_pipeline/test_brief.py reference WORKER-CONTRACT. | Treats Task 1 as covering its acceptance items (V2:33) | Medium | L3 |
| C-004 | "Stays word for word" vs appending to the :157 bullet | F3: narrow the constraint to the exit-rule sentence (V1:29). **Held as ambiguity only.** Plan:21 says the "exit rule" stays, plan:33 pins that sentence. | Silent | Low | L1 |
| C-005 | Grep for "no assistant record" | F4: phrase wraps across report.py:24-25 (V1:31). **Held.** | Silent | Medium | L3 |
| C-006 | Non-dict `ask_coverage` test | F5: `coverage_unknown` already returns True, so `check()==0`; assert `excluded_rows(payload)==frozenset()` (V1:33). **Held** (relay.py:77-80). | Silent | Low | L3 |
| C-007 | Unused `TranscriptTail.ask_coverage_excluded` | F6: no task sets it; say it is reserved (V1:35). **Held** (Task 3 sets only SessionRow fields, plan:54). | Silent | Low | L2 |
| C-008 | Grep for resolution consumers | F7: `"resolution"` also hits pr_submit/conflicts.py and review/merge_cmd.py (V1:37). **Held.** | Silent | Low | L2 |
| C-009 | Contract sentence and the accepted risk | F8: the Task 1 sentence does not name the A-001 risk the Amendment says it names, and conflicts with S14 "every open worker terminal" (V1:39). **Held.** merged-output.md:63 "the contract sentence names it"; plan:29 omits it (risk only in a code comment, plan:54); WORKER-CONTRACT.md:145. | Counts the contract wording as adherent; drift only for INF-001, INF-039 and the rollout boundary (V2:32) | Medium | L3 |
| C-010 | Rollout boundary | Silent | F2: matrix and plan Goal omit "reaches the automation only after a release and a Coder template update" (V2:19). **Held.** source.md:13 has it, plan:15 lacks it, coverage.yaml has no match. | Low | L2 |
| C-011 | Residual risks | path.stem vs sessionId; excluded row never relayed again; shorter `--window` widens the exclusion (V1:43-45) | Silent | Medium | L3 |
| C-012 | Live transcript ids | Check whether `13857fc3` and `300123bf` are in `joins.left` before choosing (V1:25) | Says they were not checked; F1 shows reachability, not that those two are Orca workers (V2:38) | Medium | L2 |
| C-013 | Where the conflict comes from | Calls the plan's claim false (V1:25) | The formula comes from the source itself; conflict is between the source's formula and its own stated outcome (V2:27). **Held.** source.md:19 and merged-output.md:63 both say "Orca-joined rows ... stay strict" in the join-code sense. | Medium | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact | Tag |
|---|---|---|---|---|---|
| X-001 | Severity of the shared blocking finding | `"severity":"CRITICAL","blocking":true` (V1:50) | `"severity":"MAJOR","blocking":true` (V2:43), "HIGH" in the table (V2:18) | Medium. Both block; the merged card needs one grade. Evidence (an unseen ask from a tracked Orca worker can close silently) supports the higher grade. | L2 |
| X-002 | Whether Task 1's acceptance check tests the contract edit | "only name `WORKER-CONTRACT.md` in comments" (V1:27); "the contract edit is unchecked" (V1:51) | "Tasks 1-6 each cover their acceptance items" (V2:33); "fully adherent at plan level: 63" (V2:31) | Medium. **V1 held.** V2's adherence count is too high. | L3 |
| X-003 | Whether the Task 1 :157 sentence meets the design | "does not name the accepted A-001 risk ... which the Amendment says the contract sentence names" (V1:57) | Drift only for "INF-001, INF-039, rollout boundary" (V2:32) | Medium. **V1 held** (merged-output.md:63 vs plan:29). | L3 |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | F2: the real contract pins replace a check that cannot catch the contract edit; pins are substrings, appending after :157 leaves the exit sentence whole | High |
| U-002 | V1 | Concrete guard for F1 (`stale and idx not in joins.left` plus a path-B test) and the alternative of widening the wording | High |
| U-003 | V1 | F8: Amendment vs contract sentence mismatch, and the S14 conflict | Medium |
| U-004 | V1 | F4: multiline Grep for the wrapped phrase | Medium |
| U-005 | V1 | List of things checked and found correct (spot-checked, held) | Medium |
| U-006 | V1 | The three residual risks (V1:43-45) | Medium |
| U-007 | V1 | F5: exact assertions for the malformed-payload test | Low |
| U-008 | V1 | F6: the unused TranscriptTail field | Low |
| U-009 | V1 | F7: record the unrelated Grep hits | Low |
| U-010 | V1 | F3: narrow the constraint wording | Low |
| U-011 | V2 | The `assigneeHandle` evidence (probes.py:575-581): the actual reason path A never fires in production; stronger than V1's appeal to `JOIN_PATH` | High |
| U-012 | V2 | Traces the conflict to the source and design themselves (V2:27) | Medium |
| U-013 | V2 | F2: rollout boundary missing from the Goal and the matrix | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|---|---|---|---|---|
| A-001 [SHARED-ASSUMPTION] | In production, Orca's `assigneeHandle` never equals a Claude session id, so the path-A join (:816-825, no tail-complete check) never joins a cut tail. | V1:25; V2:24-25 | High. If path A can fire, the Orca-joined branch sees coverage-unknown cut tails and V1's "complete tail only" claim fails. Neither card proves the handle and session id never coincide. | UNSTATED |
| A-002 [SHARED-ASSUMPTION] | "Orca-joined rows stay strict" means sessions that have a Dispatch, not rows the join code joined. | V1:25; V2:18, V2:27 | High. merged-output.md:63 uses the join-code sense ("Orca-joined rows (:1057) stay strict"); under that reading the plan's claim is literally true and the issue is a design gap for the owner, not a false statement. | UNSTATED |
| A-003 [SHARED-ASSUMPTION] | Leaving out a stale, cut-tail Orca worker carries more risk than leaving out an untracked session. | V1:25; V2:18 | Medium. The Amendment accepts A-001 because "an S14 ask ends the last turn, so it is normally inside the tail" (merged-output.md:63); that argument applies to Orca workers too, and neither card says why not. | UNSTATED |
| — | `ask_coverage_unknown` is true only for a readable, incomplete tail with no human reply. | V1:25; V2:23 | Basis of F1 | STATED (held: probes.py:949) |
| — | The plan's Orca-joined test only exercises path A, or a complete tail with the flag forced on. | V1:25; V2:27 | Planned test proves nothing about production | STATED (held: plan:57 gives no path-B construction) |
| — | Once an excluded ask is closed it is lost for good. | V1:25, V1:44; V2:18 | Medium | CONTRADICTED in part: plan:81 reopens a `coverage_excluded` row seen again, so the ask is lost only while it stays outside the tail |
| — | /tmp/integ-src is f4aa02101 and the plan's other line numbers hold. | V1:8, V1:14; V2:11 | Low | STATED (spot-checks held) |

## Summary

- Counts: Structural 7, Content 13, Contradictions 3, Unique 13 (V1 10, V2 3), Shared-assumption rows 7 (3 UNSTATED A-001..A-003, 3 STATED, 1 CONTRADICTED).
- Highest-severity IDs: C-001, C-002, X-001, A-001, A-002, U-001, U-002, U-011.
- Factual checks: every checked claim held except V1's attribution of the path-B behaviour to `JOIN_PATH` (C-001, partly held).
- Core agreement: both cards raise the same blocking issue (F1).
- Similarity verdict: no (1 shared finding of 9 distinct, plus 3 contradictions).
- Not done: no tests; the live ids were not checked by this agent. (Orchestrator note: t1-card.md records that sweep-stdout.json gives neither live row a j.left note.)
