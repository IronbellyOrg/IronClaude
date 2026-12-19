# Refactoring Plan

## Overview

- Base variant: variant-2-original (reviewer 2, qa lens, opus class), selected in `base-selection.md` (score 0.8750 against 0.7333).
- Incorporated: variant-1-original (reviewer 1, analyzer lens, haiku class) and the Round 2.5 invariant probe (`invariant-probe.md`).
- Planned changes: 14 integrate or regrade changes, 3 base-weakness fixes. Rejected: 3.
- Overall risk: Low (the merge edits review text only; no repository file other than the merged output is touched).
- Output: `merged-reviewer-card.md` in `<reflect-pre>/adversarial/` (YAML card, same fields as the base, findings renumbered M1 to M24) and `merge-log.md` in this folder.

Grading rule used for every merged finding: Blocking only when correcting the text would change a named decision, outcome or acceptance check the plan rests on, or a required step is absent in substance, or following the plan would lose data or act outside scope (name which). A real defect in substance that nothing named rests on is Medium. Wording, form, a wrong label or line number on a true statement is a Note.

## Planned Changes

### Change #1: Add variant 1's F1 as the first Blocking finding
- Source: variant-1-original, F1 (Blocking, Decision).
- Target: new finding M1, before every base finding.
- Integration approach: insert.
- Content: Task 1's test and acceptance "a person's reply between two equal marker copies gives two asks" (plan lines 31 and 35) cannot pass through the sweep helpers. `_marker_asks` drops a marker that has a later person's reply (src/superclaude/cli/sweep/asks.py:108), and the test helper `_all_asks` returns open asks only (tests/sweep/test_asks.py:1397-1398). Two asks exist only in the decision-ledger reader, which cuts the transcript at each reply (src/superclaude/cli/asks/decision_ingest.py:749-766). Consequence: Task 1's acceptance check must assert one open ask (the later copy's id) at sweep level and two asks at decision-ledger level (in tests that call that reader). Label: "inherited specification contradiction" (spec source.md lines 11 and 35 carry the same statement), not "Drift", per both advocates. Cite also tests/sweep/test_asks.py:612-627 as the existing test that shows the one-ask behavior.
- Rationale: debate C-002 and X-001, both advocates 90 to 99 percent; the orchestrator re-read asks.py:108 and tests/sweep/test_asks.py:1397.
- Risk: Low.

### Change #2: Merge variant 1's F2 and variant 2's F3 (proposal part) as the second Blocking finding
- Source: variant-1-original F2; variant-2-original F3.
- Target: new finding M2.
- Integration approach: restructure (one finding, the broader evidence of variant 2 and the corrected label "Missing").
- Content: the spec requires the pull request description to propose a rule for questions settled elsewhere (source.md:7; owner ruling .dev/issues/1452/worker-debug/rulings.md:12 "propose a rule in the PR description"); no plan task or constraint carries it (plan lines 19 to 23 repeat the ban and the seven outside files only). Consequence: the plan gains a constraint or final step that lists the pull request description duties.
- Rationale: C-001; both advocates graded the proposal Blocking.
- Risk: Low.

### Change #3: Split variant 2's F3 (split-notice part) into a Medium finding
- Source: variant-2-original F3 (second half) and probe INV-008.
- Target: M3.
- Integration approach: replace.
- Content: the spec says to say in the pull request description when phase 3 is split off (source.md:41); the plan's Constraints state the split without that duty (plan line 22); the spec's "phase 3" is the plan's Phase 4 (source.md:13, :41; plan lines 22, 65, 80), so the description must use one numbering. Withdraw the claim that the seven outside files are missing (plan line 21 already covers it).
- Risk: Low.

### Change #4: Regrade variant 2's F1 from Blocking to Medium and absorb probe INV-007
- Source: variant-2-original F1; probe INV-007.
- Target: M4.
- Content: no step measures the diff against the 400 line cap or decides the split. The executor reads the Constraints before each task (~/.claude/skills/sc-implement-protocol/SKILL.md:111, :135) but the per-task review checks one task's diff (refs/qa.md:52) and the final review checks every task's acceptance (refs/managed-workspace.md:55); nothing adds up a total. Add: spec says "under 400", plan says "if it passes 400"; define what counts (staged `.dev/tasks` files).
- Rationale: C-003; both advocates settled on Medium after round 2.
- Risk: Low.

### Change #5: Regrade variant 2's F2 to Medium and absorb probe INV-015
- Source: variant-2-original F2; probe INV-015.
- Target: M5.
- Content: make test, make lint, make verify-sync and the file-list check sit only in Task 5's acceptance (plan line 93), the task the plan expects to split off; Task 1 runs three test files only although `detect_asks` feeds `_all_asks` (decision_ingest.py:766), so tests/asks/test_decision_matching.py, test_decision_rollup.py and test_decision_view.py can break in Phase 1. The dispatch's regression gate (.dev/issues/1452/launch-prompt.md:24) does run make test and make lint before commit, and make verify-sync compares skills, agents and commands only (Makefile:180-238); the claim that nothing runs the full suite is withdrawn.
- Risk: Low.

### Change #6: Keep variant 2's F4 (relay test payload) as Medium
- Source: variant-2-original F4. Target: M6. Integration: copy with provenance.

### Change #7: Keep variant 2's F5 (Task 5 later-reply test missing) as Medium
- Source: variant-2-original F5. Target: M7.

### Change #8: Add probe INV-001 as Medium
- Source: invariant-probe.md INV-001. Target: M8.
- Content: the earliest copy's id changes when that copy leaves the transcript tail window (read from the end, 4 MiB cap, probes.py:121-124), giving a new row and a new relay message; no test and no documented shortcut. Mark "unverified lead: the orchestrator did not re-trace it".

### Change #9: Add probe INV-002 as Medium
- Source: INV-002. Target: M9.
- Content: two writers (`record_scan` from the sweep tail; `ForwardReader` from byte 0 on a fresh cursor) use different earliest copies, so the plan Goal "one decision-ledger row" (plan line 15) is wider than the spec acceptance (source.md:38) and can still fail. Unverified lead.

### Change #10: Add probe INV-003 as Medium
- Source: INV-003. Target: M10.
- Content: `_norm_block` collapses indentation (asks.py:270-273) while `_KEY_LINE` is column-0 anchored (ask_format.py:47); a failing copy and an indentation-only repaired copy have the same key, the earliest (failing) copy survives and the repair link is lost; the planned "whitespace-only copies merge" test would lock that in. Partly confirmed by the orchestrator (both lines re-read), the parser path not read through.

### Change #11: Add probe INV-004 as Medium
- Source: INV-004. Target: M11.
- Content: the plan defines a strict parse for `expired_rows` but only "is true" for `own_project_asks` (plan line 71); with truthiness or a missing `row_id` the ask is dropped but its row closes `reply_observed`, which the spec forbids; `_excluded` may miss a row stored as `transcript:S` when the sweep now reports `orca:D`. Remedy: one shared strict `is True` check and `expired_rows` also adding `transcript:<sid>` from each expired ask id.

### Change #12: Add probe INV-005 as Medium
- Source: INV-005, confirmed by the orchestrator. Target: M12.
- Content: `uv run pytest tests/asks -q -k stale` matches three existing tests (tests/asks/test_decision_matching.py:296, :1191, tests/asks/test_decision_rollup.py:902), so it passes with no new test; name the new tests by id.

### Change #13: Add probe INV-006 as Medium
- Source: INV-006. Target: M13. Content: no test that an empty block never merges and none that equal selection, dispatch or file asks stay separate (plan Constraints line 20, source.md:11).

### Change #14: Add probe INV-014 as Medium
- Source: INV-014. Target: M14. Content: nothing feeds a real sweep over a transcript older than 72 hours into `relay.send`; the contract fixture (tests/sweep/test_relay_contract.py:46-97) is 10 minutes old.

### Change #15: Notes carried over from variant 2 and the probe
- Target: M15 to M24 (all Notes): variant 2 F6 (no direct `record_scan` test; M15), F8 ("38 callers" listed names three; M16), F7 qualified (matrix gaps; the plan does not carry spec line 11 in a passable form; M17), F9 (owner wording "repeated until answered" against exactly one message; plan follows the spec; M18); probe INV-010 (`last_activity` counts machine records; a daily-woken session never expires; state in the pull request description; M19), INV-011 (persisted duplicate rows close `reply_observed` after deploy; M20), INV-012 (guard and `_settle` differ on a "?" reply; M21), INV-013 (question key in Task 5 should be the Task 1 helper; the `payload_hash` fallback is dead code; M22); the Tier 1 card's F3 (Constraints bullet 5 repeats bullets 1 and 3, plan lines 19, 21, 23; M23) and F4 (the optional `check` skip changes no exit code, relay.py lines 437 to 442; M24).

### Change #16 (base weakness): base F7's claim "the plan already carries everything except line 7" is replaced
- Source: variant-2-original F7; better variant: variant-1-original F1. Fix: state that spec line 11 is carried by plan line 29 in a form that cannot pass (M1).

### Change #17 (base weakness): base grade labels
- Fix: apply the grading rule above to every finding; drop the label "Drift" from M1 and M2 (it appeared in variant 1's text); keep "(Decision)" and "(Missing)" as the named basis for Blocking.

### Change #18 (base weakness): add the limitations statement
- Source: variant-1-original `limitations`. Fix: one `limitations` field stating that no command or test was run by any reviewer, probe or evaluator and that INV-001 to INV-004, INV-007, INV-010 to INV-015 are unverified leads read from code.

## Changes NOT Being Made

| Diff point | Non-base approach | Rationale |
|---|---|---|
| S-003 | Absolute paths in evidence | The base's repo-relative paths are shorter and the evidence validator resolves both; the advocates rated this point 55 to 70 percent for variant 1 and it changes no finding. |
| C-004 | Variant 1's claim that regression checks "never run" is false | Not a variant 1 claim; recorded to show the consensus: neither "never runs" nor "always runs" holds. |
| INV-009, INV-016, INV-017 | Probe items marked ADDRESSED | Nothing to fix; kept in `invariant-probe.md` only. |

## Risk Summary

| Change | Risk | Impact | Rollback |
|---|---|---|---|
| #1 to #3 | Low | Blocking and Medium findings change what Wave 4R repairs in the plan | Original cards stay in `reviewer-cards/` |
| #4, #5 | Low | Two Medium findings regraded from Blocking | Original grades stay in the variant files |
| #8 to #14 | Low | Medium findings from an unverified read-only trace | Marked as leads in the merged text |
| #15 to #18 | Low | Notes and labels | None needed |

## Review Status

Auto-approved (non-interactive run).
