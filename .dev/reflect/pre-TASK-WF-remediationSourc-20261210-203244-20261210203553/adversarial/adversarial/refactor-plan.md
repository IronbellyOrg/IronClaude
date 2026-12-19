# Refactoring Plan

<!-- Step 4 output of sc:adversarial Mode A. Written by the debate-orchestrator agent (read-only), persisted by the parent 2026-12-10T21:18Z. Executed in Step 5 by merge-executor. -->

## Overview

- **Base:** Variant 1 (variant-1-original.md, analyzer card)
- **Incorporated:** Variant 2 (variant-2-original.md, qa card), only content the diff analysis or debate confirmed against code
- **Planned changes:** 17
- **Blocking findings in the merged card:** exactly 2: F1 (Task 3 layout) and F2 (Task 5's three exact-dict tests)
- **Overall risk:** Low
- **Schema rules every change must respect** (reviewer-spec.md:39): severity CRITICAL/MAJOR/MINOR, a MINOR finding is never blocking; category one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check; citation role plan or spec; 1 to 8 citations per finding; claim at most 300 characters.

## Planned Changes

1. **Narrow the opening adherence claim.** Source V2:26, V2:30 with V1 F8. Target V1:9 first sentence. Replace: the plan follows the merged design except for the design-required review of code that reads resolution values (see change 9). Rationale X-002 to V2 at 95%; V1 conceded (Round 2 point 1). Risk Low.
2. **Disclose anchoring on the T1 card.** Source S-006. Target V1:20. Append: F3 to F7 restate T1 findings, each re-checked against code in the diff analysis. Rationale S-006 to V2 at 95%; conceded and widened (Round 2 point 4). Risk Low.
3. **Mark two clean checks as not re-checked.** Target V1:12 (REPORT.md:62 measurement) and V1:13 (no import cycle). Append "(not re-checked in the debate)". Rationale: no advocate or the analyst checked them (U-008 partial). Risk Low.
4. **F1: add the layout fix, no guard assertion.** Source V2 F1 (V2:19, V2:42), padding-before half only. Target V1 item 1 (V1:22) and block F1 (V1:28). Append: build the cut-tail cases with the padding before the records (test_asks.py:436-455, or a pad-before option on `_tail`) so the relay Bash tool_use stays inside the last 256 KiB; claim within 300 characters; add test_asks.py:436-455 citation if room. Do not add "assert the tail still contains the command". Rationale C-001 split at 85%; guard cures nothing (models.py:228-244; `ask_coverage_excluded is True` already proves survival; worker case has no relay command); A-001 QUALIFY 90%. Risk Low; stays blocking, unpassable-check.
5. **F2: add the exact fix and V2's line ranges.** Source V2 F2 (V2:20, V2:43). Target V1 item 2 (V1:23) and block F2 (V1:29). Append: add `"excluded_rows": []` to the three expected dicts at tests/sweep/test_report.py:770-774, :783-787, :797-801; add refs INF-028, INF-015, keep INF-040. Rationale C-002 tie 95%; A-002 QUALIFY 85%. Risk Low; stays blocking.
6. **F3: correct the Task 4 helper overstatement.** Source Round 2 V1 point 5; U-004. Target block F3 (V1:30). Replace "forces a tab-map entry and an Orca join" with: `_tail_result` always adds `tab_map=(entry("S"),)` (test_classify.py:1677), so a row without a tab-map entry (plan:68) cannot be built through it; `tail()` (:176-197) takes no coverage arguments; :141 is make_ctx window_start. Risk Low; MAJOR non-blocking.
7. **F4: note frequency unmeasured.** Target block F4 (V1:31). Append "(how often this happens is not measured)". Risk Low.
8. **F5: add the fix and design evidence.** Source Round 2 (V1 point 3, V2 point 5). Target block F5 (V1:32). Append the fix (ask for the owner's go before Task 3, or Task 8 states a refused go means Tasks 3-7 are not merged) and the note that the plan meets the letter of source.md:23 (sequencing risk); add spec citations merged-output.md:63 and :82. Rationale C-005, X-003 to V1 at 85%, non-blocking. Risk Low.
9. **Split the consumer review into new non-blocking F10.** Source V2 F3 regraded; V1:16; V1 F8. Insert F10: MINOR, blocking false, missing-requirement, refs INF-002; claim: the design requires a review of code that enumerates resolution values (merged-output.md:26, :41) and no task records it (plan:85-103); Grep finds reply_observed and resolution reads only in store.py:13-143; fix: add one plan step recording "none found". Remove that item from F8; add to V1:16 "the plan has no step recording this (F10)". Rationale X-001 to V1 95%; C-004 split 90%; A-003 90%; V2 conceded the grade. Risk Low.
10. **F8 keeps only the file-limit and type-check gap.** Source V2 F4 (V2:22). Target block F8 (V1:35). Restructure: covers only INF-043, INF-044 (no file-limit check; no type check; Task 7 runs only pytest and ruff); append "not evidence the proposed code violates either requirement". Rationale C-003 85%, X-004 90%. Risk Low.
11. **F9: precise run_id/scope condition.** Source Round 2 V2 new evidence; INV-012. Target block F9 (V1:36). Replace "may not happen" with: relay.py:128-132 returns None unless scope.runs holds exactly one id; store.py:137 closes only rows whose run_id is None or equal; so the plan:101 fixture with no scope needs S9 stored with run_id None, while payload_of (tests/asks/test_asks.py:51-56) works either way; the plan must say which it uses. Risk Low.
12. **New F11: file constraint contradicts the test tasks.** Source diff-analysis Summary; Round 2 new evidence (both). Insert F11: MINOR, blocking false, contradiction, refs INF-043, INF-028; claim: plan constraint "Edit `src/superclaude/` only" (plan:26) conflicts with Tasks 2-7 adding tests under tests/sweep/ and tests/asks/, in scope per source.md:24; fix: reword the constraint to name those test folders; citations plan:26 (plan), source.md:24 and :37 (spec). Risk Low.
13. **New F12: the Goal overclaims exit 1 (INV-001..003).** Insert F12: MAJOR (probe grade MEDIUM stated in the claim), blocking false, other, refs INF-005, INF-036; claim: the Goal (plan:15) says the eight tasks make the precheck exit 1, but no-Run asks stored run_id None (store.py:121, relay.py:213-214; Run discovery deferred to issue 1263), live reply-less sessions (probes.py:947) and stale Orca-joined rows never excluded (classify.py:1057-1059) can keep exit 0; fix: reword the Goal to name these preconditions or add a final real-data check recording which branch held the gate. Risk Medium (300-character limit: shorten, keep detail in citations).
14. **New F13: malformed excluded_rows falls back to reply_observed (INV-007).** Insert F13: MINOR, blocking false, other, refs INF-024, INF-020; claim: when the scan is complete and excluded_rows is malformed, the defensive read gives an empty set (plan:98), so excluded sessions' asks close as reply_observed (store.py:143), the fake reply merged-output.md:17 forbids; treating malformed as unknown coverage would be safer, but INF-024 asks for an empty set, so the source owner decides. Risk Medium (conflicts with source wording; graded MINOR).
15. **Add a verdict line.** Source V2:13 corrected. Target after the V1:9 paragraph. Insert "Verdict: FAIL — two blocking findings (F1, F2); eleven non-blocking." Rationale S-009 to V2 70%; corrected in Round 2. Risk Low.
16. **Add a scope note.** Source V2:35, V2:29. Target before "## Findings block". Insert: "Pre-execution review: nothing was run or changed; INF-045 (no re-greening of a blocked closure downstream) cannot be checked before execution." Risk Low.
17. **Record provenance and V2's identity caveat.** Source S-002. Target after the V1 header lines (V1:1-5). Append "merged_from: t5a-1 (base), t5b-1 (code-confirmed content only; t5b-1 identity_mismatch_suspected)". Rationale S-002 to V1 95%. Risk Low.

## Changes NOT Being Made

| Item | Reason |
|---|---|
| V2's "three blocking findings" and blocking F3 | X-001 to V1 95%; V2 conceded; exactly two blocking findings |
| V2's deviation table and "Drift" labels | S-005 95%, S-004 95%; table not imported |
| V2's guard assertion "tail still contains the matching command" | C-001: cannot be built (models.py:228-244), redundant for the positive case, inapplicable to the worker case; withdrawn/rejected by both advocates |
| V2's MAJOR grade for the file-limit and type-check gap | X-004 to V1 90% |
| V2's coverage counts (46/39/6) | C-006 unresolved 50%; only the INF-045 note kept (change 16) |
| V2's statement that all Amendment points and the owner stop are covered | C-005 to V1 85%; contradicts F5 |
| Re-tagging V1's code citations away from role "plan" | S-007 overturned: schema allows only plan or spec (reviewer-spec.md:39) |
| LOW probe items INV-004, -005, -006, -008, -010, -011, -013 | out of the requested scope; all LOW; INV-009, -012, -014 already addressed (INV-012 used in change 11) |
| Any third blocking finding | debate fixes the blocking set at F1 and F2 (A-001, A-002) |

## Risk Summary

| Risk | Level | Mitigation |
|---|---|---|
| F12's evidence may exceed the 300-character claim limit | Medium | shorten the claim; detail in citations (up to 8) |
| F13 conflicts with INF-024 wording | Medium | graded MINOR; phrased as a source-owner decision |
| Content imported from a card whose model identity is unverified | Low | only code-confirmed content imported; provenance recorded (change 17) |
| Renumbering when F8 is split | Low | F1-F9 keep IDs; new F10-F13 appended |
| New-finding line refs come from debate artifacts, not re-read in this step | Low | Wave 5 evidence-validator re-reads every citation |

## Review Status: auto-approved

Approved automatically on 2026-12-10 (standard depth, non-interactive). Convergence 95%, C-006 unresolved; invariant gate passed with 3 MEDIUM warnings, handled in change 13.
