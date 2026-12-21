# Evidence validation (Wave 5 gate), saved from the evidence-validator reply

Draft validated: .dev/reflect/pre-remediationSourc-20261220234450/REPORT.md.draft
Validator: evidence-validator agent (sonnet), full re-read of every citation (no sampling).

## Result

All 90 citations hold up; none dropped. Four keep-with-note items. The two citations flagged by the pre-check both hold: `tests/pr_submit/test_set_draft_state.py` lines 41-46 show the fake `gh pr view` printing the whole `view.json`, and `.dev/reflect/pre-remediationSourc-20261220234450/artifacts/coverage-matrix.yaml` lines 13-35 carry spec_line values 26-33, 11-22 and 54-56, so no row covers source lines 48-50 or 57.

## Section tallies

- Review summary: checked 3, verified 3, dropped 0
- Coverage: checked 4, verified 4, dropped 0
- Inferred requirements (Pass 2): checked 21, verified 21, dropped 0
- M1: 14/14, M2: 4/4, M3: 2/2, M4: 7/7, M5: 4/4, M6: 4/4, M7: 4/4, M8: 5/5, M9: 3/3, M10: 1/1 (checked/verified; dropped 0 in each)
- Recommendations: checked 10, verified 10, dropped 0 (bare file paths, no line ranges; all exist)
- Not adopted: 1/1; Reviewer identity: 3/3

## Inferred-requirement rows

All 21 verbatim quotes equal the text of their cited source.md line, apart from the leading "- ". Cited lines: 11-22, 28-33 and 54-56. The match-result column matches the coverage-matrix rows for all 21 ids.

## Numeric claims

coverage-matrix.yaml lines 4-11 match the draft (parsed 2, inferred 21, coverage 0.0, union 0.6522, S_dev_density 0.3478, coverage_degraded parsed-sparse; the unmapped union list has the same 8 ids; 15 of 23 gives 0.6522). base-selection.md lines 126-127 show 0.7917 and 0.6125, 22 of 30 criteria. Uncited numbers confirmed from other run files: convergence 12 of 15 (debate-transcript.md), calibrations 0.75 and 0.71 (panel/calib-1.json, panel/calib-2.json), 0.62 (tier1-calibration.yaml:10), adversarial return-contract status partial with INV-001 and INV-007 HIGH.

## Keep-with-note entries

1. M4, tests/pr_submit/test_conflict_sync_protocol.py:724-746. The test scans only the fenced lines of NEW_REFS (conflict-mechanical.md and conflict-intent.md, defined at line 35). The Task 3 bullet in SKILL.md is inline prose, not a fence, so this test cannot fail on it. The failure is real for Task 4 only; the recommendation for Task 3 is harmless but not test-driven.
2. M4, "placed after line 176 and before line 185". Line 176 is the --is-ancestor command and line 185 is Step 11 "The deterministic core DECIDES"; both match the order pinned at test_conflict_sync_protocol.py:158-170. The source and plan put step 10(d) before the "Every step 10 failure" paragraph at line 179, which is tighter than "before 185".
3. M5, tests/skills/test_worker_contract.py:5229 is test_classification_table_has_no_stale_entries (the stale-key side); the missing-key requirement comes from 3299-3306, which is also cited.
4. M9, tests/pr_submit/test_merge_guard_scenarios.py:127-130 is the existing read() taking j["state"] from JSON printed by set-draft-state.sh --read; it is a precedent for JSON parsing in the driver, not a read of the fake gh output. The fake gh behaviour itself is proven by test_set_draft_state.py:41-46.

## Totals

citations_total: 90; citations_verified: 90 (4 with notes); citations_dropped: 0; dropped INF row ids: none. Suggested status: success. Not checked by the validator: prose paraphrases of plan tasks beyond the cited lines, and the coverage matcher itself. No commands re-executed.

Orchestrator note: a zero-drop pass on a non-trivial report is an audit flag, not a clean signal (SKILL.md 11.2); `zero-drop-flag: true` is written to audit.log.
