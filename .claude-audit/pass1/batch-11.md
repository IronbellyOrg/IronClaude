# Batch 11 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- [ ] `tests/pr_submit/fixtures/rereview-then-decline.json` — never loaded; scenario tested inline at test_auggie_fallback.py:73; dynamic loads checked (grep outside .dev: 0 references, pattern: "rereview-then-decline\.json")

## Need Decision
- none

## Keep (verified legitimate)
- `tests/observe/golden_progress/116x12-ascii.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/116x12-unicode.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/116x24-ascii.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/116x24-unicode.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/160x12-ascii.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/160x12-unicode.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/160x40-ascii.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/160x40-unicode.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/80x10-ascii.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/80x10-unicode.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/80x14-ascii.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/80x14-unicode.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/80x24-ascii.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_progress/80x24-unicode.txt` — tests/observe/test_progress_screen.py:152
- `tests/observe/golden_questions_linkoff.json` — tests/observe/test_linkoff_screen_reference.py:31
- `tests/observe/golden_release1_records.json` — tests/observe/test_render.py:683
- `tests/observe/golden_release1_surface.json` — tests/observe/test_render.py:662
- `tests/pr_submit/fixtures/auggie-fallback-findings.json` — tests/pr_submit/test_auggie_fallback.py:151
- `tests/pr_submit/fixtures/behavioral-drift.json` — tests/pr_submit/test_validated_not_verified.py:24
- `tests/pr_submit/fixtures/checks-fail.json` — tests/pr_submit/test_ci_classify.py:56
- `tests/pr_submit/fixtures/checks-pass.json` — tests/pr_submit/test_ci_classify.py:36
- `tests/pr_submit/fixtures/checks-pending.json` — tests/pr_submit/test_ci_classify.py:24
- `tests/pr_submit/fixtures/codex-clean-pr334.json` — tests/pr_submit/test_codex_reviews.py:89
- `tests/pr_submit/fixtures/codex-findings-pr336.json` — tests/pr_submit/test_codex_reviews.py:94
- `tests/pr_submit/fixtures/cosmos-pr266.json` — tests/pr_submit/test_codex_reviews.py:544
- `tests/pr_submit/fixtures/cosmos-pr337.json` — tests/pr_submit/test_cosmos_review.py:480
- `tests/pr_submit/fixtures/cosmos-pr377-late-comment.json` — tests/pr_submit/test_late_inline_comment.py:34
- `tests/pr_submit/fixtures/cosmos-pr377-malformed-marker.json` — tests/pr_submit/test_marker_malformed.py:46
- `tests/pr_submit/fixtures/cosmos-pr455-malformed-marker.json` — tests/pr_submit/test_marker_malformed.py:51
- `tests/pr_submit/fixtures/cosmos-pr455-malformed-then-good.json` — tests/pr_submit/test_marker_malformed.py:56
- `tests/pr_submit/fixtures/crash-after-push-before-completed.json` — tests/pr_submit/test_crash_recovery.py:229
- `tests/pr_submit/fixtures/decline-backtick.json` — tests/pr_submit/test_detection_contract.py:379
- `tests/pr_submit/fixtures/decline-comment.json` — tests/pr_submit/test_detection_contract.py:357
- `tests/pr_submit/fixtures/decline-initial-poll.json` — tests/pr_submit/test_detection_contract.py:367
- `tests/pr_submit/fixtures/decline-twice.json` — tests/pr_submit/test_idempotency.py:107
- `tests/pr_submit/fixtures/fail-soft-empty.json` — tests/pr_submit/test_silence.py:36
- `tests/pr_submit/fixtures/finding-duplicate.json` — tests/pr_submit/test_reply_resolve.py:151
- `tests/pr_submit/fixtures/finding-empty.json` — tests/pr_submit/test_edge_cases.py:61
- `tests/pr_submit/fixtures/finding-fresh-comment-id.json` — tests/pr_submit/test_reply_resolve.py:150
- `tests/pr_submit/fixtures/finding-high.json` — tests/pr_submit/test_severity_router.py:74
- `tests/pr_submit/fixtures/finding-malformed.json` — tests/pr_submit/test_edge_cases.py:170
- `tests/pr_submit/fixtures/finding-max.json` — tests/pr_submit/test_edge_cases.py:77
- `tests/pr_submit/fixtures/finding-medium-high.json` — tests/pr_submit/test_autonomy_gates.py:118
- `tests/pr_submit/fixtures/finding-medium.json` — tests/pr_submit/test_severity_router.py:73
- `tests/pr_submit/fixtures/finding-needs-human.json` — tests/pr_submit/test_edge_cases.py:124
- `tests/pr_submit/fixtures/finding-ungroundable.json` — tests/pr_submit/test_autonomy_gates.py:154
- `tests/pr_submit/fixtures/merge_tree_conflict.z` — tests/pr_submit/test_conflicts_core.py:67 (binary, not read)
- `tests/pr_submit/fixtures/opt-in-241.json` — tests/pr_submit/test_detection_contract.py:427
- `tests/pr_submit/fixtures/rereview-attributed.json` — tests/pr_submit/test_review_retrigger.py:60

## Add to .gitignore
- none

## Remaining / Not Audited
- none

## Summary
- DELETE: 1 | REVIEW: 0 | KEEP: 49 | .gitignore: 0
