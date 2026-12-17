# Refactoring Plan

## Overview
- Base variant: variant-1 (reviewer 1, analyzer persona, sonnet class), `variant-1-original.md`
- Incorporated variants: variant-2 (reviewer 2, qa persona), `variant-2-original.md`
- Debate evidence: `debate-transcript.md` (96% convergence, 25 of 26 points), `invariant-probe.md` (3 HIGH items folded in below), `base-selection.md`
- Planned changes: 9; changes not made: 6
- Overall risk: Medium (the merged card changes finding grades and drops three claims that the repository code contradicts)
- Output of the merge: one unified reviewer card in the same layout as the variants (header, what was checked, findings in prose with a grade each, a `## Findings block` with a fenced `findings-v2` block, then the `reviewer_model_self_report` line), written to `adversarial/merged-output.md`

## Planned Changes

### Change 1: Keep the base disclosure and structure
- Source: base (variant-1), sections "What the reviewer checked" and the findings prose
- Target: merged card header
- Rationale: S-002, C-014 won by variant-1 in both advocates' statements
- Approach: keep, with the scope-of-evidence lines rewritten to say the merged card is a merge of two reviewers and that variant-2's unverified items stay [UNVERIFIED]
- Risk: Low

### Change 2: Re-grade the two Task 12 findings as the only blocking findings
- Source: variant-1 F1 and F2, variant-2 F1 and F2 (C-001, C-002, both advocates' proposed blocking set)
- Target: findings B1 and B2 of the merged card, both `severity MAJOR`, `blocking true`
- Rationale: both change a named decision and an acceptance check (plan lines 194 to 203 against source.md:347 and :349); the label CRITICAL of variant-2 is above the spec's own Medium, so MAJOR
- Approach: B1 is the remove-then-create finding (plan lines 196 and 203, spec source.md:349); B2 is the missing-`reuseSession` finding (plan lines 194 and 201, spec source.md:347)
- Risk: Low

### Change 3: Add the recovery-path harm and the old-job-id condition to B1
- Source: variant-2 F1 failure details (U-007), invariant probe INV-003, INV-009
- Target: B1 body and failure scenario
- Rationale: a failed migration leaves no job and the next `install-net` run recreates it through `create_args(workspace)` with the default `--enabled` (net.py:87-89, :52), against source.md:183 ("never switches a job on"); create-first needs the old job's id captured before the create because `find_net` returns the first row of that name (net.py:73-74), and the repair is not idempotent otherwise; the viable option among source.md:349's three (create or verify first, stop with the old job intact) depends on facts the plan marks unread (name uniqueness, remove argv), so the repair must name the choice or gate it
- Approach: add as "repair conditions" under B1; do not decide the option
- Risk: Medium (adds scope to a blocking finding; mitigated because it constrains the repair and decides nothing)

### Change 4: Add the test and guard conditions to B2
- Source: invariant probe INV-001, INV-002, INV-007
- Target: B2 body and failure scenario
- Rationale: the existing `test_a_disabled_job_is_reported_not_switched_on` (tests/asks/test_asks.py:594-597) builds a row with no `reuseSession` key and expects `exists`, and plan line 204 requires it to still pass, so B2's repair forces a rewrite of that line and test; plan line 194 also has a whole-reply guard ("if the real reply carries no `reuseSession` field at all ... keeps returning `exists`") that the repaired rule must reconcile (field absent from every row versus from one row); non-boolean values (`null`, a string) must be named
- Approach: add as "repair conditions" under B2
- Risk: Medium

### Change 5: Fold the invariant probe's HIGH items into the verdict
- Source: invariant probe INV-001, INV-002, INV-003
- Target: the merged card's verdict section and the return contract
- Rationale: they refine B1 and B2 and decide no new question, so the HIGH-UNADDRESSED block on convergence is cleared by the merge, not by a further round
- Approach: record each as folded into B1 or B2; `unaddressed_invariants` is empty after the merge
- Risk: Low

### Change 6: Medium findings (labelled MAJOR, not blocking)
- Source: variant-1 F4, F5, F6, F7 and variant-2 F3 (C-004 to C-007, C-012), round 2 new evidence
- Target: findings M1 to M7 in the merged card
- Approach: M1 Task 11 gives no outcome without a create-disabled option (plan lines 180, 186; sibling stop clause at line 194); M2 Task 10's "its own policy" claim contradicts `bind_run` (probes.py:482) and `discover_project_run` (relay.py:244) running under other policies (plan lines 165, 173; policy.py:21-24), which also covers variant-1's F11; M3 the alert step's failure behaviour on a corrupt or unwritable state file, the first-seen record written before the state file is read, and the exit-3 versus `unknown` seam (plan lines 32, 73, 106, 115, 123, 128; source.md:85, :350), merging variant-1 F6 and variant-2 F3; M4 Task 9 and Task 10 omit the Task 8 dependency their `--help` checks need (plan lines 150, 155, 163, 174; the executor ignores the field, SKILL.md:100); M5 a handle-less terminal list: Task 4 does not consume the flag or test `unknown` (plan lines 66, 77, 84; source.md:72); M6 the `CALLS` table keys rows by (file, function, callee) so a second runner call inside `install_net` edits the existing row's count (tests/engine/test_callsite_inventory.py:62-73, :115-118; INV-004); M7 `--migrate --dry-run` is unspecified (net.py:87-91; INV-006)
- Risk: Low

### Change 7: Notes (form or process only)
- Source: variant-1 F3 (reduced), F8, F9 dropped, F10; variant-2 F4; invariant probe INV-005, INV-008, INV-011
- Target: notes N1 to N6 in the merged card
- Approach: N1 the removal template's id pattern must reject the literal `<arg>` of the harness helper without refusing real ids, and the refused entry at tests/engine/test_allowlist_asks.py:123 is the flag form (INV-005); N2 scope Task 5's no-write assertion to the no-terminal branch (plan lines 73, 92, 100); N3 Task 14 gives no baseline method (plan line 229); N4 the coverage matrix has no rows for the migration repairs, catalogue or routing-list updates (artifact note); N5 `net-status` reports a job that still starts fresh sessions as healthy, and Task 15's wording follows the repaired migration (INV-008, INV-011; plan line 238); N6 provenance: reviewer 2 reported itself as GPT-5.5 against the claude-haiku-5-5 pin
- Risk: Low

### Change 8: Drop three claims the repository contradicts
- Source: variant-1 F3 mechanism (X-002), F5's Task 16 claim (X-003), F9 (C-009)
- Target: removed from the merged card
- Rationale: `tests/engine/callsites.py:190-197` lets only an unknown word match any placeholder; plan line 250 lists Task 8 as a dependency of Task 16; `${HOME}` and `~` are not absolute paths
- Risk: Low

### Change 9: One severity scheme and counts
- Source: S-003, X-004
- Target: the merged findings block
- Approach: use `MAJOR` with `blocking true` for B1 and B2, `MAJOR` with `blocking false` for M1 to M7, `MINOR` for notes; finding counts: blocking 2, label_high 0, medium 7, note 6
- Risk: Low

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|---|---|---|
| S-001 | Table form of variant-2 | A presentation choice, the one unresolved point; the base prose form is kept |
| C-003 | Variant-2's silence on the removal-template conflict | Kept as a Note (N1) because the loose id pattern `[^-].*` is a real trap, even though variant-1's mechanism was wrong |
| C-012 as blocking | Variant-2's blocking grade for the first-seen write before a corrupt state file | Both advocates agreed it is Medium: the plan follows source.md:350 and the answer fails closed |
| C-013 | Variant-2's matrix-completeness finding as a finding | Kept as a Note: it is about the review artifact, not the plan |
| C-014 | Variant-2's "44 of 48 adherent" count | Not verifiable; dropped by its own advocate |
| X-005 | Variant-2's identity mismatch as a plan finding | Kept as a provenance note only |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| 3 | Medium | Adds repair conditions to a blocking finding | Remove the "repair conditions" lines |
| 4 | Medium | Adds repair conditions to a blocking finding | Remove the "repair conditions" lines |
| others | Low | Wording and grading | Revert to the base text |

## Review Status
Auto-approved (non-interactive run).
