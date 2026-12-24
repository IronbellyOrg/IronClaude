# Refactor Plan

## Overview
Base: variant 1 (variant-1-original.md). Incorporated: variant 2, the debate, the invariant probe. Risk: low (additive). Output: ../merged-verdict.yaml.

## Planned Changes
Write ../merged-verdict.yaml with these top-level keys, then `findings`, one entry per row with keys id, source, grade, decision_kind (Blocking only), claim, plan_lines, fix:
merge_method: adversarial; mode: pre; verdict: FAIL; base_variant: "variant-1-original.md (reviewer-1, analyzer)"; convergence_score: 1.0; convergence_status: BLOCKED_BY_INVARIANTS; source_cards: the two paths under ../../reviewer-cards/; finding_counts: {blocking: 2, medium: 6, note: 4}; deviation_classes: "not applicable before execution"; limits_of_this_review (list, below).

| id | source | grade | claim | plan lines | fix |
|---|---|---|---|---|---|
| M1 | reviewer-1 F1, reviewer-2 F1 | Blocking (Decision) | The "no flag" and removal checks for the empty words and reference forms after a plain name cannot be met: the unchanged pattern already flags them. | 22-23, 41, 43, 53 | Cut "the five empty literals; each reference form, also inside a code span" from 53 and test those in Task 2 with quoted or underscore-joined names (78, all five words), with removal tests for both rules (80). Task 1 keeps the list, grouped-number and "is" tests. |
| M2 | invariant probe INV-001 | Blocking (Decision) | A quote or backtick that closes a span opened before the name (`token=` in backticks, then prose) is read as opening a value, so ordinary prose is newly refused. | 35-36, 53, 110 | When the same mark is already open before the name on that line and the mark is followed by a space or punctuation, read no quoted value; add quiet tests for that shape. |
| M3 | reviewer-1 F2 | Medium | Task 4's miss list is inaccurate: it omits semicolons, "and"/"or", trailing marks and spaced phrases, and the `$(` / `${` line is false for plain names. | 39, 45, 108, 115 | Say "missed by the added check", add those cases, correct the `$(` line. |
| M4 | reviewer-1 F3 | Medium | Nothing says how an opening quote or backtick with no closing mark is read. | 35-37 | Say it is read as an unquoted run; add a catching test. |
| M5 | reviewer-1 F4 | Medium | `max_new_token: 4096` becomes newly refused, with no limit or quiet test. | 42, 63, 110 | State it as a limit in Task 4, or exempt it and add a quiet test. |
| M6 | reviewer-2 advocate, round 1 (source.md:68) | Medium | No plan line asks the coordinator to confirm the accepted miss at plan approval. | 19-25, 110 | Add one line under Constraints asking for that confirmation. |
| M7 | both advocates (A-003) | Medium | "No false alarm remains" clashes with the accepted limits of Task 4; no saved issue is known to trigger it. | 91, 96, 97, 110 | A false alarm outside Task 4's "Refused although harmless" list is a fault; count those inside it as accepted limits and report a non-zero total to the coordinator. |
| M8 | invariant probe INV-002 | Medium | A bold list with a short first name (`password: **a,bc**`) is newly refused. | 39, 45, 53 | Strip leading emphasis marks in the list test. |
| N1 | reviewer-2 F2 | Note | The reviewer brief's matrix omits obligations; the plan itself carries tests-first and caller tests. | 31, 52, 55 | No plan change. |
| N2 | invariant probe INV-003 | Note | "Closing brackets" could be read to include `>`, breaking the placeholder exemption. | 39, 43 | Say `>` is not removed. |
| N3 | invariant probe INV-004 | Note | The asterisk catching case works only if the value holds a digit or symbol. | 45, 51 | Say so at 51. |
| N4 | reviewer-2 advocate, round 2 | Note | A trailing comma after `"token": null` hides its removal test; list quiet tests need a short first name. | 53, 69, 80 | Word the test texts that way. |

limits_of_this_review:
- Cards and advocates did not run the finished check (none exists); the probe used a throwaway prototype of its own reading of the plan.
- The line-by-line and index_line views of the saved issues and the trial script of issue 1728 were not checked.
- M2's repair has not been tested.
- Both qualitative scoring passes were done by the orchestrator, so the position-bias check is weak.

## Changes NOT Being Made
- Card 1's narrow fix (move only empty words and bare `$NAME`): replaced by M1's wider one.
- Card 2's "full coverage unsupported" as a plan fault: it is about the brief's matrix (N1).

## Review Status
Auto-approved, 2026-12-24.
