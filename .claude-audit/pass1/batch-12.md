# Batch 12 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `tests/run_ledger/fixtures/run_create_stdout.json`: payload duplicated inside posttooluse_run_create.json; grep "run_create_stdout": 0 matches outside .dev; five dynamic patterns: none.

## Need Decision
- [ ] `tests/pr_submit/fixtures/review-clean.json`: never loaded; only comments (test_detection_contract.py:51) plan a later swap from inline data.
- [ ] `tests/pr_submit/fixtures/review-interleaved.json`: never loaded; only a planned-swap comment (test_detection_contract.py:321).
- [ ] `tests/pr_submit/fixtures/review-non-augment.json`: never loaded; only a planned-swap comment (test_detection_contract.py:292).
- [ ] `tests/pr_submit/fixtures/review-with-findings.json`: never loaded; only a planned-swap comment (test_detection_contract.py:71).

## Keep (verified legitimate)
- `tests/pr_submit/fixtures/round-sequence-2.json`: tests/pr_submit/test_edge_cases.py:142
- `tests/pr_submit/fixtures/round-sequence-residual-x3.json`: tests/pr_submit/test_loop_guard.py:63
- `tests/pr_submit/fixtures/silence-empty.json`: tests/pr_submit/test_silence.py:29
- `tests/pr_submit/fixtures/stale-decline-pre-watermark.json`: tests/pr_submit/test_detection_contract.py:539
- `tests/pr_submit/fixtures/summary-only.json`: tests/pr_submit/test_silence.py:67
- `tests/recommend/fixtures/routing_refresh_cases.json`: tests/recommend/test_routing_refresh.py:26
- `tests/review/decide/eval/fixtures/transcript.jsonl`: tests/review/decide/eval/test_cases.py:70
- `tests/review/decide/eval/fixtures/v0-prompt-synthetic.md`: tests/review/decide/eval/test_freeze.py:36
- `tests/review/fixtures/clean.md`: tests/review/test_review_cli.py:439
- `tests/review/fixtures/panel-golden-default-live7.json`: tests/review/test_review_panel_exclusion.py:54
- `tests/review/fixtures/panel-golden-packaged-tiers.json`: tests/review/test_review_panel_reflect_profile.py:76
- `tests/review/fixtures/reflect_cards/markdown-lines.md`: tests/review/test_review_card_convert.py:187
- `tests/review/fixtures/reflect_cards/markdown-table.md`: tests/review/test_review_card_convert.py:164
- `tests/review/fixtures/review-panel.default.frozen.json`: tests/review/review_panel_golden.py:16
- `tests/review/fixtures/review-tiers.frozen-1.0.0.json`: tests/review/test_review_panel_exclusion.py:24
- `tests/review/fixtures/seeded.md`: tests/review/test_review_cli.py:13
- `tests/review/fixtures/stoprule_roundtrip/scaffold-prior-review2-finals.json`: tests/review/test_review_stoprule_roundtrip.py:51
- `tests/run_ledger/fixtures/posttooluse_run_create.json`: tests/run_ledger/test_hook.py:75
- `tests/skills/fixtures/api_error_halt/PROVENANCE.md`: records capture origin; folder cited at tests/skills/test_api_error_detection_run.py:5
- `tests/skills/fixtures/api_error_halt/failover-5cd44e74-cbae-4b2b-8eec-6f45ab1c640c.jsonl`: tests/skills/test_api_error_detection_run.py:26
- `tests/skills/fixtures/api_error_halt/failover-inflight.pty`: tests/skills/test_api_error_detection_run.py:29
- `tests/skills/fixtures/api_error_halt/halt-after.pty`: tests/skills/test_api_error_detection_run.py:28
- `tests/skills/fixtures/api_error_halt/halt-before.pty`: tests/skills/test_api_error_detection_run.py:27
- `tests/skills/fixtures/api_error_halt/halt-fd66f37f-c51e-42e8-8da7-2fbadd59f7d8.jsonl`: tests/skills/test_api_error_detection_run.py:25
- `tests/skills/fixtures/coordinator_return/early_stop.md`: tests/skills/test_coordinator_return_contract.py:77
- `tests/skills/fixtures/coordinator_return/normal.md`: tests/skills/test_coordinator_return_contract.py:69
- `tests/skills/fixtures/issue_create/issue-438.json`: tests/skills/test_issue_create_kinds.py:55 (number listed at :44)
- `tests/skills/fixtures/issue_create/issue-702.json`: tests/skills/test_issue_create_kinds.py:719
- `tests/skills/fixtures/issue_create/issue-721.json`: tests/skills/test_issue_create_kinds.py:55 (number listed at :44)
- `tests/skills/fixtures/issue_create/issue-722.json`: tests/skills/test_issue_create_kinds.py:55 (number listed at :44)
- `tests/skills/fixtures/issue_create/issue-723.json`: tests/skills/test_issue_create_kinds.py:784
- `tests/skills/fixtures/issue_create/issue-771.json`: tests/skills/test_issue_create_kinds.py:55 (number listed at :44)
- `tests/skills/fixtures/issue_create/issue-834.json`: tests/skills/test_issue_create_kinds.py:55 (number listed at :44)
- `tests/skills/fixtures/issue_create/issue-848.json`: tests/skills/test_issue_create_kinds.py:55 (number listed at :44)
- `tests/skills/fixtures/issue_create/issue-881.json`: tests/skills/test_issue_create_kinds.py:55 (number listed at :44)
- `tests/skills/fixtures/issue_create/issue-899.json`: tests/skills/test_issue_create_kinds.py:55 (number listed at :44)
- `tests/skills/fixtures/issue_create/new-from-723.md`: tests/skills/test_issue_create_kinds.py:59
- `tests/skills/fixtures/iteration_plan_return/early_stop.md`: tests/skills/test_iteration_plan_return_contract.py:83
- `tests/skills/fixtures/iteration_plan_return/normal.md`: tests/skills/test_iteration_plan_return_contract.py:83
- `tests/skills/fixtures/iteration_plan_return/partial.md`: tests/skills/test_iteration_plan_return_contract.py:83
- `tests/skills/fixtures/precedent/session_cut.jsonl`: tests/skills/test_issue_precedent.py:2320
- `tests/skills/fixtures/review_brief_t07_original.txt`: tests/skills/test_review_prompt_overrides.py:78
- `tests/skills/fixtures/review_brief_t09_original.txt`: tests/skills/test_review_prompt_overrides.py:78
- `tests/skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl`: tests/skills/test_stoprule_script.py:2129
- `tests/skills/fixtures/stoprule/ctl-r1/review3-expected.json`: tests/skills/test_stoprule_script.py:2148

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 1 | REVIEW: 4 | KEEP: 45 | .gitignore: 0
