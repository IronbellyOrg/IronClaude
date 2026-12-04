# Refactoring Plan: Merge into Base (Variant A)

## Overview

- Base: Variant A (opus:architect), selected in `base-selection.md` (combined score 0.954; tiebreaker level 1)
- Incorporating strengths from: Variant B (sonnet:refactorer), Variant C (haiku:qa), the debate rounds, and the invariant probe
- Planned changes: 14 (8 from the debate and the non-base variants, 6 resolving invariant-probe findings that were not debated)
- Risk level: Medium overall. Every change edits wording of requirements, not code; the largest risk is that the merged spec grows long and its pieces interact (the pending mark, the Run scope and the accounting scope depend on one another)

Plan notation: "A FR-n" means functional requirement n of Variant A; "A Qn" its decision for question n; "A section 3, 4, 5" its boundaries, tests and risks sections.

## Planned Changes

### Change 1: Zero-or-several matching rows release nothing (from Variant B)
- **Source**: Variant B, FR-4 and Q4; Variant C FR-2 (missing or conflicting identity blocks)
- **Target**: Base, FR-3 and FR-4 (append)
- **Rationale**: U-004, C-004; unanimous in Round 2 (A and C adopted it); confidence 85%
- **Integration point**: after the definition of a "releasable row", add: zero matching rows or more than one: release nothing and tell the person once
- **Risk**: Low, additive

### Change 2: Freshness reread, readback and recovery after interruption (from Variant C)
- **Source**: Variant C, FR-3, FR-5, FR-7
- **Target**: Base, FR-6 and FR-7 (insert and restate)
- **Rationale**: U-006; A conceded it had no reread; INV-002 (a crash between the release and its mark). Rule: read the worker list again just before each release; release nothing if the row changed or a new hand-back exists; write `terminal-released` only after a readback shows `released`; after any interruption read current state first, and when the row already shows `released` write `terminal-released` with the note "observed released" and clear the pending mark
- **Integration point**: replaces A's one-line FR-6 readback
- **Risk**: Medium, modifies existing text

### Change 3: Exact-target consent, and an asked question stays waiting (from Variant C, repairing A FR-9)
- **Source**: Variant C, FR-4; debate Round 2 (A conceded FR-9)
- **Target**: Base, FR-5 and FR-9 (replace)
- **Rationale**: C-001, X-001 (92%). The yes names the Run id, Dispatch id and handle; a cleanup yes, a closeout yes, an old answer or an answer for another Dispatch does not count. Silence releases nothing and never writes a final mark; a later exact yes still releases. The consent choice itself stays the owner's: this is the recommended default, with the same-yes and exemption answers kept as alternatives
- **Integration point**: Q1 text and the question sentence of FR-5
- **Risk**: Medium

### Change 4: `terminal-pending` mark and one settlement intent per Dispatch (debate A-004, INV-010)
- **Source**: Round 2 (A, B and C adopted it); invariant probe INV-003, INV-010
- **Target**: Base, FR-2 (insert) and FR-9 (replace)
- **Rationale**: the cleanup-pending mark is cleared when the question is asked and when the worktree is gone (line 451), so it cannot carry the trigger. The new mark is set at the moment closeout reports done, keyed by Dispatch id (the pull request number is only recorded in it), and cleared only by `terminal-released` or `terminal-retained`; a second closeout of another pull request for the same Dispatch finds the existing mark and adds none
- **Integration point**: new FR placed right after the trigger requirement
- **Risk**: Medium; this mark is new state

### Change 5: Where the Dispatch id comes from, and every recorded Dispatch (A-001, A-003, INV-004, INV-009; from the debate and Variant C)
- **Source**: Round 1 and 2 (A-001 to A-003); invariant probe INV-004, INV-009
- **Target**: Base, Q4 and FR-3 (replace)
- **Rationale**: the wake loop skips `settled` handoffs (line 425), so the Dispatch id is read from the adoption row and the `by-dispatch` pointer (line 434), the same record closeout uses (line 441). Settlement covers every Dispatch recorded for the issue (every retry is a new Task, line 328), in one question that lists them. A row of a closed-out issue that has no recorded Dispatch (an `uncertain` start, H9 line 434 and line 438) is not outside scope: it is found by the Task title the closeout skill itself uses (`<owner>/<repo>#<N>`, closeout skill line 66), reported once, never released automatically, and marked `identity-uncertain`
- **Integration point**: A's Q4 paragraph and the "releasable row" definition
- **Risk**: Medium. UNVERIFIED: that the Task title always matches (closeout relies on it only when `--dispatch` is absent)

### Change 6: Rows in another Run wait for the person (INV-001)
- **Source**: invariant probe INV-001; Run rule line 440
- **Target**: Base, FR-4 (replace)
- **Rationale**: after a restart the coordinator rebinds to the Run of the last open handoff, and a `settled` handoff is not open. The pending mark therefore records the Run id read from Orca when it is set. If the bound Run differs, the coordinator reports once with the Dispatch id and handle, keeps the mark in state waiting-on-person, marks reason `other-run`, and never binds to that Run or releases; this agrees with the read-only rule for other Runs
- **Integration point**: replaces A's "marked other-run" sentence
- **Risk**: Medium

### Change 7: Shared terminal handle guard (INV-005)
- **Source**: invariant probe INV-005; README line 26; Variant C's round 2 sentence "shared-handle ambiguity blocks release"
- **Target**: Base, FR-3 (append) and Q4
- **Rationale**: nine handles own several rows. Before any release, no other row on the same terminal handle may be active or newer than the target row; otherwise release nothing and mark `shared-handle`
- **Integration point**: after the candidate-row conditions
- **Risk**: Low, additive; the check only ever withholds a release

### Change 8: Hand-back stops, `left_open` and partial closeouts record a reason at once (INV-014)
- **Source**: invariant probe INV-014; contract line 449
- **Target**: Base, FR-2 (replace)
- **Rationale**: no `HANDBACK STOPPED` line, `left_open` or `partial` closeout ever reaches the eligible trigger, so their finished terminal would stay unexplained. When the coordinator writes a hand-back instruction or a stop line, or reports `left_open` or `partial`, it records `terminal-retained` with `handback-open` (or `not-releasable` for `partial` and `stopped`) at that moment; a later eligible closeout replaces the mark with `terminal-pending`. The release question is never asked in these states
- **Integration point**: replaces A's "gets handback-open" sentence
- **Risk**: Medium

### Change 9: Accounting scope, report-only Run check and honest scope (X-006, INV-016; from the debate)
- **Source**: Round 2 (A fixed X-006, C adopted it); invariant probe INV-016
- **Target**: Base, FR-10 (replace) and section 3 (append)
- **Rationale**: the `no-closeout` mark is dropped. "Zero unexplained" applies only to the in-scope count: rows of issues whose closeout reached `closed_now` or `already_closed` or that carry a recorded reason. Other rows are not hidden: each wake the coordinator reports once, read-only, a count of reclaimable rows it does not own (finished level-`none` workers, which already end with "releases or reuses the worker", line 116, no procedure; open work; unsupervised rows) and names the Dispatch ids; it changes none of them. The acceptance statement says so plainly instead of reaching zero by narrowing the scope
- **Integration point**: FR-10 and a new non-goal bullet
- **Risk**: Medium; this is the main sufficiency gap the probe found

### Change 10: Closed reason set of eight, and "locally retained" wording (from Variant C and the debate)
- **Source**: Variant C round 2 reasons; Variant A Q3; round 2 B and C
- **Target**: Base, Q3 (replace)
- **Rationale**: C-003, X-003 (88%). The set is `person-declined`, `person-kept`, `handback-open`, `release-failed`, `not-releasable`, `identity-uncertain`, `shared-handle`, `other-run`. Optional reconsideration text may follow a code, never replace it. A row with a code is "locally retained"; "Orca-confirmed retained" is reserved for an observed `retained` state. Orca's `retainedReason` is read and reported, never required or written, and no retain operation is assumed
- **Integration point**: A's Q3 paragraph
- **Risk**: Low

### Change 11: What "complete paging" means, and what the fixture test proves (INV-011, INV-007)
- **Source**: invariant probe INV-011, INV-007; the observer's snapshot `collection` block (collected, reported, `changedDuringRead`, state `COMPLETE`) in `tests/observe/golden_release1_surface.json`
- **Target**: Base, FR-10 (append), section 4 (insert) and section 5 (append)
- **Rationale**: complete means the number of rows collected equals the page total and nothing changed during the read; otherwise accounting is "not complete". The fixture test uses a row shape captured from a real read (the worker_stop fixture holds no `runId`, `projection` or `resource`, README line 7); until one is captured, the test is declared to prove wording only
- **Integration point**: FR-10 and the fixture test description
- **Risk**: Low

### Change 12: Seam widened, and a late yes after the worktree is gone (INV-008, INV-013)
- **Source**: invariant probe INV-008, INV-013
- **Target**: Base, FR-13 (replace) and Q2 (append)
- **Rationale**: an owner exemption changes three places, not two: the question sentence, the Never entry and the "removes anything" clause of line 446, so the exemption order must name that clause. Release is keyed by Dispatch id, never by worktree; after a retire, a late yes releases only when the row is still found and `reclaimable`, otherwise the pending mark becomes `not-releasable` and the person is told once
- **Integration point**: FR-13 and the end of the Q2 paragraph
- **Risk**: Low

### Change 13: Tests added from Variants B and C
- **Source**: Variant B section 4 (negative scan, Closure clause unchanged); Variant C section 4 (mutations; restart case); round 2 C test names
- **Target**: Base, section 4 (insert)
- **Rationale**: U-005, U-008. Add: no stop, abandon or terminal close as an action in the new text; the Closure clause unchanged; closed reason codes (blank and unknown rejected); local retention accepted without Orca mutation; release success rejected without readback; restart after the question accepts a later exact yes and asks once; restart with the worktree gone and the Dispatch still present; incomplete pages forbid "all accounted"; shared-handle, other-Run and `identity-uncertain` cases; remove tests that depended on `no-closeout`
- **Integration point**: section 4 list
- **Risk**: Low

### Change 14: Honest statement of the backlog (from Variant B)
- **Source**: Variant B section 5; README lines 15-22
- **Target**: Base, section 5 (insert)
- **Rationale**: U-004. On 2026-12-03 the Run held 769 rows: 76 reclaimable (73 succeeded, 3 failed), 175 retained, 517 released, 1 active. The new rule stops new strays and does not clear the 76; clearing the backlog needs its own decision, as does any change to the 175
- **Integration point**: section 5 bullet
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001, X-001 | Variant B: the cleanup yes also covers release (one widened question) | B's own Risks section and its advocate (Round 2) moved away from it: line 451 clears the cleanup-pending mark when the question is asked, so a "no" strands the terminal. Kept as an alternative owner answer, not the recommendation |
| X-004, C-002 | Variant B: a failed release stops archive and retire; Variant C: cleanup waits while settlement is unresolved | Both conceded in Round 2; copying the archive stop rule couples two independent targets |
| C-005, X-002 | Variant C: apply all four Closure safeguards to a work agent's terminal | Unreachable: line 439 needs a `handed-off` handoff, which a started work agent's handoff has left (lines 425-435); C conceded |
| C-003, X-003 | Variant C: verified retention needs Orca readback of `retained` and a reason | Needs an operation no source verifies, so accounting could never pass; C adopted A's run-note baseline |
| S-003 | Variant B: place the new sub-bullet after Cleanup | B's placement depended on the widened question that B dropped; C adopted "before Cleanup" |
| C-007 (A's `no-closeout` mark) | Variant A's own FR-10 mark | A conceded it records a false reason for an in-flight worker (X-006); dropped |
| A-003 (granularity) | Variant C: one question per Dispatch | Left open for the design step; the plan keeps A's single question that lists every Dispatch with one outcome mark each |
| Workspace-loss | Variant C: an explicit acknowledgement before cleanup when a terminal is kept | Left open for the design step; the plan keeps disclosure in the cleanup question only |
| Owner exemption | Variant A/B/C: an exemption answer to Q1 | Not implemented; only the seam is kept, because only the owner can grant it |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A wrong match could release the wrong row, but the rule only withholds | Remove the appended sentence |
| 2 | Medium | Ambiguous recovery wording could leave a pending mark open | Restore A's one-line readback in FR-6 |
| 3 | Medium | Consent wording mistaken for the owner's answer | Keep Q1 text marked "recommended, owner decides" |
| 4 | Medium | New mark adds state and can drift from the cleanup-pending mark | Drop the mark and key on the answer only (loses restart safety) |
| 5 | Medium | Task-title lookup can miss or double-match | Fall back to `identity-uncertain` for every row without a recorded Dispatch |
| 6 | Medium | Run id recorded wrongly leaves a mark waiting forever | Report at every wake until the person decides |
| 7 | Low | Over-blocking: a release withheld that was safe | Remove the check |
| 8 | Medium | Marks written for stopped hand-backs inflate the retained count | Restrict to the stop line only |
| 9 | Medium | The report-only Run check grows into a second watcher | Keep it to one count line per wake |
| 10 | Low | Reason set too small or too large | Extend the closed set in one place |
| 11 | Low | Definition of "complete" differs from the observer's | Cite the observer's definition and change both together |
| 12 | Low | Widened seam still misses a sentence | List the three places in the exemption order |
| 13 | Low | Tests prove wording only | State this in section 4 and add a live fixture later |
| 14 | Low | Counts change by the time of use | Quote the date and the source table |

## Review Status

- [x] Auto-approved (default; `--interactive` was not set)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-04T06:20:00+00:00
- Note: changes 5 to 12 include requirements that came from the invariant probe and were not debated; they are marked as such in the merged output.
