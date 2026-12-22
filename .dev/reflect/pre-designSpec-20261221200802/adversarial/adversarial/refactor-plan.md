# Refactoring Plan: merged reviewer verdict (base = variant-2-original, reviewer 2)

## Overview
- Base variant: variant-2-original (reviewer 2, qa lens, opus class), combined score 0.870417 against 0.763333.
- Incorporated from variant-1-original: A2 (paging conflict), A1's tie between Task 5 and Task 1's protected test.
- Added from the invariant probe (`invariant-probe.md`): INV-001 (HIGH, new blocking finding), INV-002, INV-003, INV-004, INV-006, INV-007, INV-008, INV-009, INV-014 (Medium) and INV-010..013 (Low).
- Changes planned: 22. Changes rejected: 6. Overall risk: Low (the output is a review verdict, not code).
- Output shape: `merged-output.md` (human-readable merged findings) in this folder; the caller derives `merged-verdict.yaml` from it.
- Review status: auto-approved (non-interactive).

## Planned Changes

Finding ids F1-F17 are the merged ids; the source ids in brackets are the card or probe ids.

| # | Merged finding | Final grade | Source and base text | Change to the base |
|---|----------------|-------------|----------------------|--------------------|
| 1 | F1 [A1 = Q1] Task 5 grace hold breaks existing single-wake tests | Blocking (Decision) | Base Q1 | Keep Q1. Drop the `tests/coord_watch/test_changes.py:650` constants-pin sentence (a fifth constant fails nothing). Add A1's tie to Task 1's protected test (`test_quiet_tick.py:342-348`). Add the exact class names from `CLASSES` (`models.py:117-126`): the fixtures use "working", "waiting", "idle", so move them to "waiting on a person", "finished" or "stalled (proved)". Keep the fix in Task 5 only, not Task 1 (INV-011) |
| 2 | F2 [A2 = C-002] gh paging contradiction between Tasks 10 and 11 | Blocking (Decision) | Variant 1 A2 (Medium), regraded by both advocates | Add as a new finding. Fix: Task 10 single template with a higher `--limit` (300), one call, no paging; Task 11 and its tests say an exact-limit result is "unscanned, unknown coverage", never `pr_gone`; edit plan:94, :181, :195, :198 and source.md:119-121, :183, :187; the original `design-spec.md` also holds "3 pages of 100" (INV-013). Behaviour above 100 rows is unverified: a recorded read-only check owned by Task 10 (INV-009). The 300 is one named constant used by the template and the rule (INV-010) |
| 3 | F3 [Q3 + INV-008] Task 11 origin read is not in the sweep allowlist | Blocking (Decision) | Base Q3 | Keep Q3. Add: name where the read runs (the module that already starts the sweep's git processes) and which path's config is read (`ctx.root`), and extend the static call-site check so a new gh or git call in `sweep/pr_source.py` is audited |
| 4 | F4 [Q4] Missing Start state bullets | Blocking (Missing) | Base Q4 | Keep for Tasks 2 and 8; Task 12 moves to F12 (Medium). Add INV-004: `source.md` has no Launch contexts block, so Task 2's bullet cannot copy a row; the fix must say which launch-context evidence the bullet cites |
| 5 | F5 [INV-001] Task 5 class rule would silence `pr:` and `inbox:` rows | Blocking (Decision) | Invariant probe, verified by the orchestrator against plan:109, :195, :210 and `changes.py:286-295`, `observation.py:154-170` (not debated) | Add as a new finding: Task 5 words the class rule for any row with no baseline record, Tasks 11 and 12 add `pr:` and `inbox:` rows through the same branch, so `pr_new` and `inbox_new` would never fire unless those rows carry a wake-now class or are exempted. Fix: exempt `pr:` and `inbox:` prefixes from the class rule and add a `pr_new` test with the default fixture class |
| 6 | F6 [Q2 + INV-002] Held record placement | Medium | Base Q2 (Blocking) regraded | Replace the mechanism with the narrowed one (loss only when the hold is first written in the same tick as an accepted wake, or while a send slot retries; delay one hold period per hit, not forever). Replace the acceptance test with those two cases. Extend to rows that join silently when a late source first reads complete (INV-002) |
| 7 | F7 [Q5 + INV-012] Red and green runs not recorded | Medium | Base Q5 | Drop the Task 10 "passes before" sub-point; list Tasks 2-12 and 15, and add 13 and 14 |
| 8 | F8 [Q6] No named check for the gh call | Medium | Base Q6 | Keep |
| 9 | F9 [Q7 + INV-006] Task 9 unisolated Orca runner | Medium | Base Q7 | Keep; label "read, not run"; add that Task 9's `none` Start state opt-out must be re-checked once it starts a process |
| 10 | F10 [Q9] Undelivered spec items | Medium | Base Q9 | Keep the Q-D1 runbook row and I5 second half; fix evidence cites (Q-D1 default at `source.md:239`, start-up rule at :134) |
| 11 | F11 [Q10] Tasks 13 and 15 not tied to one pull request | Medium | Base Q10 | Keep |
| 12 | F12 [Q4 part + INV-007] Task 12 Start state and status collisions | Medium | Base Q4 and probe | Add: Task 12's blocked branch edits `engine status`; `test_cli.py:471` pins three module rows; Task 9 "byte-identical" has no defined "before"; Task 12 does not depend on Tasks 8 and 9 |
| 13 | F13 [INV-003] `sources` default and first-tick join | Medium | Probe | Add: `_from_json` requires every key, so `sources` needs a default; with an empty mapping the first tick after the upgrade would silence a genuinely new row |
| 14 | F14 [INV-014] Gate clause (a) is a reviewer judgment | Medium | Probe | Add: Tasks 5-7 change what the wake and fault notice say, and Task 13 adds a session-start read yet keeps a `none` opt-out; state the reading of clause (a) once in the plan |
| 15 | Note N1 [Q9 part] | Note | Base Q9 | Start-up sentence naming `asks`; read-only D-1 run: two Notes |
| 16 | Note N2 [Q11] | Note | Base Q11 | Keep |
| 17 | Note N3 [Q12] | Note | Base Q12 | Keep; mark the `events/` point speculative |
| 18 | Note N4 [INV-010, INV-011, INV-012, INV-013] | Note | Probe | Add as four Notes |
| 19 | Report note R1 [Q8] | (report coverage note) | Base Q8 | Move out of the plan findings into the report's coverage notes (Medium there) |
| 20 | Header | | | State FAIL, merge_method adversarial, convergence, calibrated confidences (0.74 and 0.89) |
| 21 | Evidence | | | Correct the Q9 cites; label Q2/Q7 as read, not run (A-004) |
| 22 | Counts | | | finding_counts: blocking 5, medium 9, note 8 (F1-F5; F6-F14; N1 counts two, N2 one, N3 one, N4 four) |

## Changes NOT Being Made

| Diff point | Non-base approach | Why rejected |
|------------|-------------------|--------------|
| S-001 | Reviewer 1's table-converted card form | Forced round: the native YAML form removes a conversion step (96%) |
| S-002 | Two-grade vocabulary | Forced round: the four labels are needed (95%) |
| C-012 | Count breadth as a finding | Not a finding; it explains the calibrator gap |
| A2 as Medium | Reviewer 1's grade | Both advocates moved to Blocking (Decision) in Round 2 |
| Q2 as Blocking | Reviewer 2's grade | Calibrator and both advocates showed the mechanism overstated |
| Reviewer 1 `adherence_summary` "12 of 15 fully adherent" | Carry into the verdict | Contradicted by the debate (CORR-1 NOT MET) |

## Risk Summary
All changes are textual. The one risk is that F5 was not debated: it was found by the fault-finder and verified by the orchestrator reading plan:109, :195, :210 and the two code ranges; a later review may regrade it.

## Review Status
Auto-approved, 2026-12-21.
