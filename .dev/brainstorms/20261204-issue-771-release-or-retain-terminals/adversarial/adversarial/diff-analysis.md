# Diff Analysis: Requirements Spec Comparison

Blind labels: Variant A, Variant B, Variant C (anonymized copies under `blind/`).

## Metadata
- Generated: 2026-12-04T06:05:00+00:00
- Variants compared: 3
- Total differences found: 31 (plus 4 promoted shared assumptions, 35 diff points in all)
- Categories: structural (4), content (12), contradictions (7), unique (8), shared assumptions (6, of which 4 promoted)

## Structural Differences

| # | Area | Variant A | Variant B | Variant C | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Requirement granularity | 13 short FRs (FR-1 to FR-13) | 12 short FRs | 9 longer multi-sentence FRs | Low |
| S-002 | Shape of the tests section | 11 named test functions, tied to existing helpers `_post_merge_block`, `_PM_PHRASES`, `_PM_ORDER`, each with a mutation | 12 named test functions, each with a mutation | 9 idea-level checks with the mutation shape described, no function names | Medium |
| S-003 | Where the new contract text goes | One new sub-bullet "Terminal settlement" between "Other closeout results" and "Cleanup" | One new sub-bullet after "Cleanup", plus an edit to the Cleanup question text | Two new sub-bullets (Terminal settlement, Run terminal accounting) plus a sentence in the Closure clause; order not stated | Medium |
| S-004 | Source discipline | Lists the files and line ranges it read | Marks the closeout command file and the test file as not read (UNVERIFIED) | Cites lines; flags Orca behaviour as UNVERIFIED | Low |

## Content Differences

| # | Topic | Variant A Approach | Variant B Approach | Variant C Approach | Severity |
|---|-------|-------------------|-------------------|-------------------|----------|
| C-001 | Q1: does release need the person's yes, and which yes | Separate yes, asked once per pull request, naming the Dispatch ids | Same yes as cleanup: one widened question | Separate yes bound to the exact run id, Dispatch id and terminal | High |
| C-002 | Q2: order against cleanup | Release question at the same wake, before the cleanup question; the two answers are independent | One question; after the yes run release, then archive, then retire; no yes means none of the three | Settle after closeout and before the cleanup question; cleanup waits while settlement is unresolved or retention needs the worktree | High |
| C-003 | Q3: what retention is and where it lives | Run-note mark `terminal-retained` per pull request and Dispatch, closed set of 6 reasons; Orca's `retainedReason` is read, never relied on | Run-note record per pull request, closed list of 6 different reasons; coordinator never writes Orca | Run-note record with a free-text reason and a reconsideration condition; verified retention needs Orca readback of `retained` plus a reason | High |
| C-004 | Q4: finding the row | One read of the bound Run: reclaimable plus nextAction release plus runId plus recorded Dispatch id | Same, and zero or several matches mean release nothing and tell the person; rows with no recorded Dispatch are `unowned` | Those signals are only candidates; also needs closeout evidence, a reread just before release, and a read of every page | Medium |
| C-005 | Q5: Closure clause | No overlap; Orca's reclaimable state replaces the two idle reads | None by construction; idle conditions do not carry over | Keep all four safeguards for any release (recorded handle, not the coordinator's own, handoff `handed-off`, two idle reads 5 minutes apart) | High |
| C-006 | Failed release | Report once with `releaseError`, mark `release-failed`, no retry loop, new yes needed | Mark `release-failed`, tell once, run no archive and no retire, no retry on later wakes | Unresolved; report; reread before any retry after an interruption | Medium |
| C-007 | Run accounting check | Each wake, from the same list read; rows with no mark are reported once and marked `no-closeout`; counts released, retained, unaccounted; zero after a settled fixture Run | One line per retained row with reason; an unexplained reclaimable row reported once | Read every page of the project's own Run; incomplete paging or a failed read cannot give "all accounted" | Medium |
| C-008 | Never list (line 457) | Add "release a worker terminal without the person's yes" | Add "release a terminal" | No change to the Never list | Low |
| C-009 | Closeout boundary | Keeps `closeout.md` line 76 unchanged and tests it | No edit to closeout (text not read) | States the boundary; mutation test on wording that gives closeout any terminal control | Low |
| C-010 | Pending hand-back guard | `handback-open` retention when a remaining-sent mark has no result read yet | Reason `not-done` when the issue item is `remaining` | Eligibility excludes any pending hand-back or contradictory evidence, rechecked at the freshness reread | Medium |
| C-011 | Shared terminal handle | Notes 9 handles own several rows; match on Dispatch id | Not mentioned | Notes the same; ambiguity blocks release | Low |
| C-012 | Backlog and counts | 73 succeeded plus 3 failed reclaimable rows (README lines 18 and 20) | 76 reclaimable, "149 retained (131 plus 18)", cites README lines 17 and 19 to 20; says the rule will not clear the old backlog | Cites failed workers with reclaimable terminals, no totals | Medium |

## Contradictions

| # | Point of Conflict | Variant A Position | Variant B Position | Variant C Position | Impact |
|---|-------------------|-------------------|-------------------|-------------------|--------|
| X-001 | Does the cleanup yes also cover release? | No: separate yes per pull request | Yes: one widened question | No: a cleanup yes is insufficient | High |
| X-002 | Does the Closure clause (line 439) govern releasing a work agent's terminal? | No: Orca state replaces the idle reads | No: not by construction | Yes: all four safeguards apply. Source check: line 439 needs the handoff to be `handed-off`; lines 425-435 show the handoff leaves `handed-off` when the coordinator starts the work agent (`coordinator-agent-started`, `cleaned-up`, `settled`) | High |
| X-003 | Must retention be confirmed on the Orca side? | No: `retainedReason` is read and reported, never relied on | No: coordinator does not write it; the run note is the record | Yes: verified retention needs Orca readback of `retained` and a reason; otherwise accounting stays unresolved | High |
| X-004 | Does a failed or declined release block worktree cleanup? | No: independent | Yes: a failed release runs no archive and no retire; no yes means none of the three | Partly: cleanup waits while settlement is unresolved | Medium |
| X-005 | Variant B against itself: it recommends the same yes, yet its Risks section says that choice can strand a terminal and that the owner should pick separate yes or exemption | n/a | Recommendation and risk conclusion point opposite ways | n/a | Medium |
| X-006 | Variant A against itself: FR-10 says unaccounted must be zero, yet FR-3 leaves rows with no recorded Dispatch "reported, not settled" and FR-4 and FR-10 mark rows `other-run` or `no-closeout` at every wake, including a worker whose pull request is still open | Zero-unaccounted target conflicts with its own exclusions | n/a | n/a | Medium |
| X-007 | Retained-row total | Not stated | "149 retained (131 plus 18)"; README lines 18 to 22 give 131 plus 4 plus 18 plus 16 plus 6 = 175 | Not stated | Low |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | A | Closed mark vocabulary (`terminal-asked`, `terminal-released`, `terminal-retained`) and an extension seam: a later owner exemption changes only the question sentence and the Never entry (FR-13) | High |
| U-002 | A | Release before retire so the row can still be matched by `resource.worktreeId`; flags as UNVERIFIED whether release works after the worktree is retired | Medium |
| U-003 | A | Fixture test: a finished worker-list fixture with marks yields zero unaccounted rows; test that `closeout.md` line 76 is unchanged. Both map to the issue's acceptance wording | High |
| U-004 | B | Archive only when release reported success or the row already shows `released`; zero or several matching rows release nothing; states plainly the rule stops new strays and does not clear the existing backlog | High |
| U-005 | B | Test that the Closure clause is unchanged, and a negative scan that the new text has no stop, abandon or terminal close as an action | Medium |
| U-006 | C | Freshness reread right before release; consent bound to the exact target (cleanup yes, closeout yes or an answer for another Dispatch is not enough); fail closed on incomplete paging; read before retry after an interruption | High |
| U-007 | C | Evidence that a completed Task is no proof of done: closeout completes the Dispatch's Task whatever the verdict (closeout skill line 66), and the sweep classifier returns "could not determine" for the reclaimable-plus-release pair (classify.py lines 584 to 586) | High |
| U-008 | C | Mutation ideas for blank reasons, local-note-only success and success on command return alone | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source agreement | Classification | Promoted |
|-------|------------|------------------|----------------|----------|
| A-001 | The Dispatch id recorded for the issue is still readable when settlement runs, although the wake loop skips handoffs that are `settled` (line 425) and H10 settles a handoff once `complete` ran or the worktree is gone | All three key the target on the recorded Dispatch id (line 441) | UNSTATED | Yes |
| A-002 | Orca marks exactly the right row `reclaimable` with nextAction `release` after the Task completes, and a release then closes only that agent's terminal; live behaviour was never observed | All three use that pair as the signal | UNSTATED (only the syntax is flagged unverified) | Yes |
| A-003 | One Dispatch and one terminal per issue's worker; earlier attempts need no settlement, although every retry is a new Task (line 328) and hand-back reuses the same agent | A and B read one recorded Dispatch; C matches by identity | UNSTATED | Yes |
| A-004 | A trigger after closeout survives a coordinator restart. Cleanup sets a cleanup-pending mark; no variant writes a settlement-pending mark at the moment closeout reports done (A writes `terminal-asked` only when it asks) | All three start settlement from the closeout result | UNSTATED | Yes |
| A-005 | Contract wording plus phrase tests are enough evidence for this change | Only C says tests prove wording, not live behaviour | STATED | No |
| A-006 | A release operation exists in the installed Orca with usable syntax | All three flag it UNVERIFIED | STATED | No |

## Summary

- Total structural differences: 4
- Total content differences: 12
- Total contradictions: 7
- Total unique contributions: 8
- Total shared assumptions surfaced: 6 (UNSTATED: 4, STATED: 2, CONTRADICTED: 0); promoted to diff points: 4
- Highest-severity items: C-001, C-002, C-003, C-005, X-001, X-002, X-003
- Debate denominator (S + C + X + A): 4 + 12 + 7 + 4 = 27 diff points

### Taxonomy levels (auto-tagged)

- L1 surface: S-001, S-002, S-004, C-008, C-009, C-012, X-007
- L2 structural: S-003, C-001, C-002, C-003, C-004, C-007, X-001, X-004
- L3 state mechanics (state, guard, boundary, transition): C-005, C-006, C-010, C-011, X-002, X-003, X-005, X-006, A-001, A-002, A-003, A-004

### Reviewer notes from the source check

- X-002: the Closure clause text is at WORKER-CONTRACT.md line 439; the handoff states are at lines 425-435. If the evidence holds, applying all four safeguards makes release of a work agent's terminal unreachable.
- X-007 and C-012: the counts come from `tests/hooks/fixtures/worker_stop/README.md` lines 15-22. The orchestrator's own seed brief carries the same "149 retained" figure and is corrected separately.
