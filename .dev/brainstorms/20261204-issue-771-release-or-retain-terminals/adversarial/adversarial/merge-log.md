# Merge Execution Log

## Metadata

- Base: Variant A (opus:architect), `variant-1-opus-architect.md`
- Executor: merge-executor agent
- Changes applied: 14 of 14
- Status: success
- Timestamp: 2026-12-04
- Output: `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/.dev/brainstorms/20261204-issue-771-release-or-retain-terminals/adversarial/merged-output.md`
- Length: 2865 words without provenance comments (2571 without the test-name list); target 2000 to 2800, so the full count is 65 words over, all of it test identifiers in section 4.

Requirements were renumbered. Map from base to merged: A FR-1 to FR-1; A FR-2 to FR-2; A FR-3 to FR-5; A FR-4 to FR-7; A FR-5 and FR-9 to FR-8; A FR-6 to FR-9; A FR-7 to FR-10; A FR-8 to FR-11; A FR-10 to FR-14; A FR-11 to FR-15; A FR-12 to FR-16; A FR-13 to FR-17. New: FR-3, FR-4, FR-6, FR-12, FR-13.

## Changes Applied

### Change 1: Zero-or-several matching rows release nothing
- Status: Applied
- Source: Variant B FR-4 and Q4; Variant C FR-2
- Target: base FR-3 (now FR-5)
- Before: the releasable-row definition had no rule for zero or several matches.
- After: "Zero matching rows, or more than one row for one Dispatch: release nothing for that Dispatch and tell the person once." Also stated in Q4 by reference.
- Provenance tag: `<!-- Source: Base (original, modified) - zero-or-several rule merged per Change #1 from Variant B (sonnet:refactorer) -->`
- Validation: pass; covered by `test_pm_settlement_releasable_row_definition`.

### Change 2: Freshness reread, readback and recovery after interruption
- Status: Applied
- Source: Variant C FR-3, FR-5, FR-7; invariant probe INV-002
- Target: base FR-6 (now FR-9)
- Before: one release, then one readback setting `terminal-released`.
- After: reread just before release; recovery first (a row already `released` gets `terminal-released` with "observed released" and clears the pending mark); any other changed row or a new hand-back releases nothing; `terminal-released` only after a `released` readback. Recovery sentence tagged as probe-sourced.
- Provenance tag: `<!-- Source: Variant C (haiku:qa) - merged per Change #2 ... recovery from Invariant probe INV-002, Change #2 -->`
- Validation: pass. Ordering fixed during the merge so the "no longer releasable" sentence does not swallow the recovery case.

### Change 3: Exact-target consent; an asked question stays waiting
- Status: Applied
- Source: Variant C FR-4; debate Round 2
- Target: base Q1, FR-5 and FR-9 (now Q1 and FR-8)
- Before: one question naming Dispatch and handle; a `terminal-asked` mark set when asked.
- After: the question names the Run id and each Dispatch with its handle; a cleanup yes, closeout yes, old answer or answer for another Dispatch does not count; silence writes no final mark and a later exact yes still releases. Q1 stays the owner's open decision, with the two other answers kept.
- Provenance tag: `<!-- Source: Variant C (haiku:qa) - merged per Change #3, replacing base FR-5 and FR-9 -->`
- Validation: pass; the asked state now lives on the pending mark, so no separate asked mark exists.

### Change 4: `terminal-pending` mark, one intent per Dispatch
- Status: Applied
- Source: debate Round 2; invariant probe INV-003, INV-010
- Target: new FR-3 after the trigger
- Before: no pending mark; base FR-9 used an asked mark.
- After: pending mark set when closeout reports done, keyed by Dispatch id, recording the pull request number, the Run id and a state (`waiting`, `asked`, `waiting-on-person`); cleared only by `terminal-released` or `terminal-retained`; a later closeout for the same Dispatch adds none.
- Provenance tag: `<!-- Source: Debate Round 2 (all three advocates) - merged per Change #4; one intent per Dispatch from Invariant probe INV-010, Change #4 -->`
- Validation: pass. Note: line 446 keys every Post-merge mark by pull request number; FR-3 keys by Dispatch id and records the number, and says so.

### Change 5: Where the Dispatch id comes from; every recorded Dispatch
- Status: Applied
- Source: debate A-001 to A-003; invariant probe INV-004, INV-009
- Target: base Q4 and FR-3 (now Q4 and new FR-4)
- Before: "the Dispatch id recorded for the issue's handoff", singular.
- After: id from the adoption row and the `by-dispatch` pointer (line 434), never from the wake loop (line 425); all recorded Dispatches in one question; rows with no recorded Dispatch found by Task title (closeout skill line 66), never released, marked `identity-uncertain`. UNVERIFIED flag on the Task title carried to section 5.
- Provenance tag: `<!-- Source: Invariant probe INV-004, INV-009, Change #5 -->`
- Validation: pass; lines 328, 422, 425, 434, 438, 441 and SKILL.md line 66 read and confirmed.

### Change 6: Rows in another Run wait for the person
- Status: Applied
- Source: invariant probe INV-001; line 440
- Target: base FR-4 (now FR-7)
- Before: a row in another Run is marked `other-run`.
- After: the pending mark records the Run id; when the bound Run differs, report once, set the pending mark to `waiting-on-person` with reason `other-run`, never bind or release.
- Provenance tag: `<!-- Source: Invariant probe INV-001, Change #6, replacing base FR-4 -->`
- Validation: pass; lines 435 and 440 confirmed.

### Change 7: Shared terminal handle guard
- Status: Applied
- Source: invariant probe INV-005; README line 26; Variant C round 2
- Target: base FR-3 and Q4 (now FR-6, referenced from FR-5 and Q4)
- Before: only a risk bullet saying to match on `dispatchId`.
- After: no other row on the same handle may be active or newer; otherwise release nothing and mark `shared-handle`. The base risk bullet was folded into FR-6.
- Provenance tag: `<!-- Source: Invariant probe INV-005, Change #7; wording from Variant C (haiku:qa) round 2 -->`
- Validation: pass.

### Change 8: Hand-back stops, `left_open` and partial closeouts record a reason at once
- Status: Applied
- Source: invariant probe INV-014; line 449
- Target: base FR-2
- Before: "such a Dispatch gets `terminal-retained` with `handback-open`".
- After: `handback-open` at a hand-back instruction, a `HANDBACK STOPPED` line or a `left_open` report; `not-releasable` at a `partial` or `stopped` report; a later eligible closeout replaces such a mark with `terminal-pending`, and no other final mark is ever replaced.
- Provenance tag: `<!-- Source: Base (original, modified) - not-done marks per Change #8 (Invariant probe INV-014, Change #8) -->`
- Validation: pass; this is the single statement of the hand-back rule.

### Change 9: Accounting scope, report-only check, honest scope
- Status: Applied
- Source: debate X-006; invariant probe INV-016
- Target: base FR-10 (now FR-14) and section 3
- Before: every unmarked releasable row got a `no-closeout` mark; unaccounted had to reach zero.
- After: `no-closeout` dropped; "zero unexplained" measured on the in-scope set only; every other reclaimable row (level-`none` workers, line 116; open work; `unsupervised`) is reported read-only in one count line per wake, naming its Dispatch ids. New non-goal bullet in section 3.
- Provenance tag: `<!-- Source: Base (original, modified) - accounting scope per Change #9 (debate X-006; Invariant probe INV-016, Change #9) ... -->`
- Validation: pass; line 116 confirmed.

### Change 10: Closed reason set of eight; "locally retained"
- Status: Applied
- Source: Variant C round 2; Variant A Q3
- Target: base Q3; new FR-12
- Before: six codes including `no-closeout`.
- After: the eight codes, listed once in Q3; FR-12 refers to them; "locally retained" versus "Orca-confirmed retained"; `retainedReason` read only.
- Provenance tag: `<!-- Source: Variant C (haiku:qa) - merged per Change #10 ... -->`
- Validation: pass.

### Change 11: What "complete" means; what the fixture test proves
- Status: Applied
- Source: invariant probe INV-011, INV-007; `tests/observe/golden_release1_surface.json`
- Target: FR-14, section 4, section 5
- Before: no definition of complete; the fixture test claimed proof.
- After: complete means rows collected equal the page total and nothing changed during the read (observer `collection` block, confirmed to hold `collected`, `changedDuringRead` and `state`); a failed or incomplete read is "not complete". The fixture test is declared wording-only until a real row shape is captured (README lines 7 and 9).
- Provenance tag: within the FR-14 and section 5 comments
- Validation: pass.

### Change 12: Widened seam; late yes after the worktree is gone
- Status: Applied
- Source: invariant probe INV-008, INV-013
- Target: base FR-13 (now FR-17) and Q2; new FR-13
- Before: the exemption changed two sentences; Q2 relied on matching by `resource.worktreeId`.
- After: the exemption changes three places, including the line 446 clause, which the order must name; release keyed by Dispatch id, never by worktree; a late yes releases only when the row is still found and releasable, otherwise `not-releasable`.
- Provenance tag: `<!-- Source: Invariant probe INV-013, Change #12 -->` and the FR-17 and Q2 comments
- Validation: pass. The base Q2 claim about matching by `resource.worktreeId` was removed because it contradicts Dispatch-id keying.

### Change 13: Tests from Variants B and C
- Status: Applied
- Source: Variant B section 4; Variant C section 4; round 2 C test names
- Target: section 4
- Before: 11 tests, two depending on the asked mark and `no-closeout`.
- After: 20 tests. Added: Dispatch id source, shared handle, pending mark, restart after question, restart with worktree gone, exact-target yes, readback, local retention, Closure clause unchanged, incomplete pages; the negative scan merged into the stop and abandon test; the repeat-wake mutation now removes the `asked` state; the accounting test now covers the in-scope set.
- Provenance tag: `<!-- Source: Base (original, modified) - tests added per Change #13 from Variant B (sonnet:refactorer) and Variant C (haiku:qa) ... -->`
- Validation: pass. Base cited `_PM_PHRASES` and `_PM_ORDER` as lines 5239-5259; the file shows `_PM_ORDER` at line 5239 and `_PM_PHRASES` from line 5248, now cited that way.

### Change 14: Honest statement of the backlog
- Status: Applied
- Source: Variant B section 5; README lines 15-22
- Target: section 5
- After: 769 rows: 76 reclaimable (73 plus 3, README lines 18 and 20), 175 retained, 517 released, 1 active; the rule does not clear the 76 or touch the 175.
- Provenance tag: section 5 comment, "backlog per Change #14 from Variant B (sonnet:refactorer)"
- Validation: pass; totals recomputed from README lines 17-22 (retained 131+4+18+16+6 = 175; released 451+62+3+1 = 517; sum 769).

### Additional merge edits (not plan changes)
- Q5: removed "each rule names the other as off limits", which would have edited the Closure clause; it now says the clause stays unchanged and never applies to a work agent's terminal.
- Section 6 added as instructed: consent choice and two other answers, the two open sub-points, and the five HIGH probe items with their FR numbers.
- The plan's "Changes NOT Being Made" table says disclosure stays in the cleanup question; no requirement for it existed in the base, so none was added. Section 6 records the workspace-loss sub-point as open.

## Post-Merge Validation

### Structural Integrity
- Headings: one H1, H2 sections 1 to 6 in order, Q1 to Q5 as H3 under section 1. No skipped level.
- Provenance header: three comments (Provenance, Base, Merge date) at the top.
- Every section and requirement block carries a Source comment (28 in total).
- Eleven "[from the invariant probe, not debated]" tags on ten blocks: Q2, FR-2, FR-3, FR-4, FR-6, FR-7, FR-9, FR-13, FR-14 (twice) and FR-17.
- No em dashes. "Installed Orca release and retain syntax is NOT verified" appears in FR-9 and section 5; four UNVERIFIED flags kept in section 5.

### Internal References
- Total: 62 FR mentions (17 requirement labels plus 45 cross-references), 10 Q references, 2 section references.
- Resolved: all. FR-1 to FR-17 each exist once as a requirement heading; Q1 to Q5 exist; "section 5" exists.
- Broken: 0.
- Line citations checked by Read against the sources: contract lines 116, 312, 328, 422, 425, 430, 432-435, 434, 435, 438, 439, 440, 441, 442, 446, 449, 450, 451, 457; `classify.py` 580, 584, 585-586; README 7, 9, 17-22, 18, 19, 20, 26; `closeout.md` 76; closeout skill 66; test file 5225, 5239, 5248.

### Contradiction Re-Scan
- New contradictions introduced: none found. Two were found and fixed during the merge: FR-9 recovery versus "no longer releasable" (reordered), and Q2 worktree matching versus Dispatch-id keying (removed).
- Trap 1, no `no-closeout` or `terminal-asked` mark: pass (0 occurrences; three marks only).
- Trap 2, closed reason set of eight: pass. The set is listed in full once (Q3); FR-12 and the test refer to "the eight codes".
- Trap 3, Closure clause never applied to a work agent's terminal: pass. Mentioned in Q5, section 3 and `test_closure_clause_unchanged`, each saying it is unchanged.
- Trap 4, every line number checked: pass (list above; README reclaimable on lines 18 and 20, retained total 175, reclaimable total 76).
- Trap 5, hand-back rule and the no stop, abandon or terminal close rule each stated once: pass. Hand-back rule only in FR-2 (test lists its words); the stop and abandon rule only in FR-11, referenced from section 3 and the test.
- Trap 6, heading hierarchy and references: pass.
- Trap 7, no owner approval stated and no model or vendor outside provenance comments: pass (0 matches for "approv"; model names only in comments).

## Summary

- Planned: 14
- Applied: 14
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS (length is 65 words over the 2800 target when the test-name list is counted)
