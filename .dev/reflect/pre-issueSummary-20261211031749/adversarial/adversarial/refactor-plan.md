# Refactoring Plan

## Overview

- Base variant: Variant 1 (variant-1-original.md; reviewer 1 card, analyzer, requested class opus)
- Incorporated variants: Variant 2 (variant-2-original.md): changes 3, 4, 5; plus the Round 2.5 probe findings (invariant-probe.md): changes 6 to 9 (verified by the orchestrator)
- Change count: 12 planned, 4 rejected
- Overall risk: Low (additive, one correction of a citation)
- Output files: `.dev/reflect/pre-issueSummary-20261211031749/adversarial/merged-verdict.yaml` (the merged verdict, YAML) and `.dev/reflect/pre-issueSummary-20261211031749/adversarial/adversarial/merge-log.md`

## Planned Changes

All changes target the merged verdict YAML (top-level keys: merge_method, verdict, convergence_score, base_variant, source_cards, calibration, finding_counts, findings, coverage, notes, unaddressed_invariants). Findings use ids M-1 to M-12 in the order below. Every `citation` is a path:line the orchestrator or an advocate re-Read.

1. Keep from base: findings R1-F1, R1-F2 as M-1 (Task 4) and M-2 (Task 6), grade `Blocking (Decision: acceptance check)`.
2. Keep from base with a correction: R1-F3 as M-3 (Task 15), Blocking; unrelated hits are tests/skills/test_closeout_protocol.py lines 293-308, 2223 and 4096-4102; line 1611 is NOT a hit (name holds `issue_open` with an underscore and no `entry`). Debate point X-001 decided for Variant 1.
3. From Variant 2 (C-002): add to M-2 that the plugin twin plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md:84 holds the same phrase "never-as-worker entry".
4. From Variant 2 (C-009): add a `coverage` block: all five requirement ids (REQ-1088001 to REQ-1088005) appear on Covers lines of the plan; no omitted requirement; coverage_pct 1.00 (parsed), coverage_pct_union 1.00.
5. From Variant 2 (S-002): add a `reviewer_identity_notes` entry: reviewer 2 (requested class haiku) reported itself as "OpenAI API assistant"; reviewer 1 reported claude-gw-tier1a; panel resolution was refused (ExclusionExhausted tier5a) so the legacy rotation ran; identity_mismatch_suspected: true.
6. From the probe (INV-002, verified): new finding M-4, task 14, `Blocking (Decision: acceptance check)`. Claim: Task 14's acceptance run `-k "check or result_template or entry or why_token"` also selects the seven parametrized not-merged cases whose id contains `entry` (tests/skills/test_closeout_protocol.py:4547-4576, 4604-4617, 4630-4659, 4662-4695), which only Task 15 removes; after Task 1 `settle.sh entry` prints SETTLE_FAIL usage with exit 2, so they fail at Task 14 time. Consequence: the check fails on a correct edit. Recommendation: move removal of those cases into Task 14, or narrow the expression to the new test names and drop the bare `entry` term.
7. From the probe (INV-001 and INV-004, verified): new finding M-5, tasks 1, 14 and 16, `Blocking (Missing: a required step is absent)`. Claim: Task 1 deletes the line settle.sh:1161 `epj=$(gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null) || epj=""`, which is a key of WRITE_VERB_CLASSIFICATION at tests/skills/test_worker_contract.py:4308-4312; test_classification_table_has_no_stale_entries (tests/skills/test_worker_contract.py:4320-4325) fails on any key with no live line. No task edits that file and the Task 16 gate does not run it. Consequence: every gate of the plan passes while the full suite fails. Recommendation: delete that key (and check the other closeout keys at :4239-4307 still match), and add tests/skills/test_worker_contract.py to the Task 16 gate.
8. Keep from base: R1-F4 as M-6 (task 5, also 11 and 12), Medium: item-count leftovers SKILL.md:72 "three item fields", SKILL.md:91 "the other two items still run", docs/designs/sc-closeout.md lines 182, 237-238, 500, which no planned search finds; Task 12's closing pattern misses them. Also task 11 quotes "reads the three item lines" (line 219 wording) and so leaves line 182 stale.
9. Keep from base, grade fixed: R1-F5 as M-7 (task 14), Medium (the reviewer wrote Note; the instruction names a wrong place and leaves a failing assertion until the run catches it): the second `== 18` pin is at tests/skills/test_closeout_protocol.py:3835 (test_every_stop_code_and_why_token_is_in_the_error_table_and_the_reverse), `_settle_why_tokens` (:3740-3744) has no count. Drop the orchestrator provenance text from the grade.
10. From the probe (INV-003 plus shared assumption A-002): new finding M-8, task 16, Medium: all hit sets and line numbers hold at HEAD 8ba750f63, which is behind origin/integration; the plan names files that exist only on the base (docs/user-guide/flags.md near line 257, the architecture reference near line 216, the E10 testing doc). Recommendation: re-run every leftover search and the full test run after the rebase that /sc:pr-submit requires, not only once at Task 16 on this checkout.
11. From the probe (INV-007, verified): new finding M-9, task 5, Medium: step (d) of SKILL.md (line 67) names "the entry"; the tests pin the phrase "never changes the `ISSUE` line" in SKILL.md and refs/result.md (tests/skills/test_closeout_protocol.py:4490-4491), so the rewording must keep that phrase and drop only "the entry". Plan prescribes no wording. Merge base finding R1-F7 (Note) into this one.
12. Notes: M-10 (task 2 and 3, from R1-F6): between Task 2 and Task 3 the `known` pattern reads `both` while refs/settle.md:61 still says `all three`; harmless between tasks. M-11 (task 16, from INV-005): the REQ grep over plugins/superclaude is clean only because that tree holds no sc-coordinator-protocol copy today; if the base adds one, its `report-entry` text (a different verb) trips the grep. M-12 (task 16, from INV-006): say that `./artifacts/t16-leftovers.md` is relative to the plan package. Also record the rejected candidate: T1 candidate F5 (make sync-dev needs a pre-existing mirror) is rejected (Makefile:109-121 creates the mirror).

## Changes NOT Being Made

- Variant 2's citation of test line 1611 as an unrelated hit: wrong (debate point X-001, both advocates agree).
- Variant 2's Blocking-only grading: the three-grade ladder of the base is kept because real Medium and Note defects exist.
- Variant 2's confidence 0.97: overstated for a card with a wrong citation and two missed Medium defects; the merged confidence is set from the calibration (see below).
- The orchestrator annotation inside the base's R1-F5 grade: removed, the grade is stated once.

## Risk Summary

Low. Changes 6 and 7 add two Blocking findings that neither card made; both were verified against the files by the orchestrator and by the probe agent, so the risk is a wrong finding, not a lost one. Rollback: drop the two findings.

## Review Status

Auto-approved (non-interactive).

## Merged-verdict header values

- merge_method: adversarial
- verdict: FAIL (the plan must be repaired before /sc:implement)
- convergence_score: 1.0 (15 of 15 points, unanimous; taxonomy levels L1, L2, L3 covered; Round 2.5 gate: three HIGH items blocked convergence and were resolved by incorporation, changes 6 and 7)
- base_variant: "reviewer-1-card (opus:analyzer)"
- source_cards: reviewer-cards/reviewer-1-card.yaml, reviewer-cards/reviewer-2-card.yaml
- calibration: reviewer 1 card C 0.73, reviewer 2 card C 0.64 (blind calibrator class sonnet, disjoint from reviewer classes opus and haiku; executor class sonnet equals the calibrator class, so executor-calibrator partition is degraded)
- finding_counts: blocking 5 (M-1 to M-5), label_high 0, medium 4 (M-6 to M-9), note 3 (M-10 to M-12)
- merged confidence: 0.80
- unaddressed_invariants: [] (INV-001, INV-002, INV-004 incorporated as M-5, M-4, M-5; INV-003, INV-005, INV-006, INV-007 incorporated as M-8, M-11, M-12, M-9)
