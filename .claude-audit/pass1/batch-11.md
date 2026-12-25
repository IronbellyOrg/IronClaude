# Batch 11 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

Method note: I read the first lines of all 50 files (2 lines for `tests/observe/golden_release1_records.json`, which is too large to open further; 8 to 20 lines for the rest). Reference greps ran over `tests/`, `src/`, `scripts/` and `docs/` only. I did not grep the root files, `.github/` or `plugins/`, and I ran no tests.

## Safe to Delete
(none)

## Need Decision
(none)

## Keep (verified legitimate)
- `tests/issue_watch/fixtures/captured/orca_launch_success.json` — recorded Orca launch reply (referenced by: tests/issue_watch/conftest.py:489, tests/issue_watch/test_launch.py:816)
- `tests/issue_watch/fixtures/captured/orca_retry_conflict.json` — recorded Orca retry reply, conflict case (referenced by: tests/issue_watch/test_launch.py:1214)
- `tests/issue_watch/fixtures/captured/orca_retry_success.json` — recorded Orca retry reply, success case (referenced by: tests/issue_watch/test_launch.py:1191)
- `tests/merged_pr_log/fixtures/commits/IronbellyOrg-alpha-103.json` — hand-written commit authors for pull request 103 (referenced by: tests/merged_pr_log/test_merged_pr_log.py:74)
- `tests/merged_pr_log/fixtures/commits/IronbellyOrg-alpha-104.json` — hand-written commit authors for pull request 104 (referenced by: tests/merged_pr_log/test_merged_pr_log.py:77)
- `tests/merged_pr_log/fixtures/orgs/IronbellyGroup-repos-run1.json` — repo list for run 1 (referenced by: tests/merged_pr_log/test_merged_pr_log.py:65, f-string `IronbellyGroup-repos-run{run}.json`)
- `tests/merged_pr_log/fixtures/orgs/IronbellyGroup-repos-run2.json` — repo list for run 2, one more repo (referenced by: tests/merged_pr_log/test_merged_pr_log.py:65, f-string `IronbellyGroup-repos-run{run}.json`)
- `tests/merged_pr_log/fixtures/orgs/IronbellyOrg-repos-run1.json` — repo list for the second organisation (referenced by: tests/merged_pr_log/test_merged_pr_log.py:64)
- `tests/merged_pr_log/fixtures/pulls/IronbellyGroup-delta-new.json` — pull requests of the repo added in run 2 (referenced by: tests/merged_pr_log/test_merged_pr_log.py:83)
- `tests/merged_pr_log/fixtures/pulls/IronbellyGroup-gamma.json` — pull requests of repo gamma (referenced by: tests/merged_pr_log/test_merged_pr_log.py:71)
- `tests/merged_pr_log/fixtures/pulls/IronbellyOrg-alpha.json` — pull requests of repo alpha (referenced by: tests/merged_pr_log/test_merged_pr_log.py:66)
- `tests/merged_pr_log/fixtures/pulls/IronbellyOrg-beta-private.json` — pull requests of a private repo (referenced by: tests/merged_pr_log/test_merged_pr_log.py:68)
- `tests/merged_pr_log/fixtures/pulls/IronbellyOrg-quiet.json` — empty list for a repo with no pull requests, empty on purpose (referenced by: tests/merged_pr_log/test_merged_pr_log.py:70)
- `tests/merged_pr_log/fixtures/rate_limit.json` — GitHub rate-limit reply (referenced by: tests/merged_pr_log/test_merged_pr_log.py:79)
- `tests/observe/golden_progress/116x12-ascii.txt` — expected observer screen, 116 by 12, plain characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/116x12-unicode.txt` — expected observer screen, 116 by 12, box characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/116x24-ascii.txt` — expected observer screen, 116 by 24, plain characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/116x24-unicode.txt` — expected observer screen, 116 by 24, box characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/160x12-ascii.txt` — expected observer screen, 160 by 12, plain characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/160x12-unicode.txt` — expected observer screen, 160 by 12, box characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/160x40-ascii.txt` — expected observer screen, 160 by 40, plain characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/160x40-unicode.txt` — expected observer screen, 160 by 40, box characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/80x10-ascii.txt` — expected observer screen, 80 by 10, empty data set, plain characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/80x10-unicode.txt` — expected observer screen, 80 by 10, empty data set, box characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/80x14-ascii.txt` — expected observer screen, 80 by 14, plain characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/80x14-unicode.txt` — expected observer screen, 80 by 14, box characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/80x24-ascii.txt` — expected observer screen, 80 by 24, plain characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_progress/80x24-unicode.txt` — expected observer screen, 80 by 24, box characters (referenced by: tests/observe/test_progress_screen.py:152, path built from the sizes at :140-148)
- `tests/observe/golden_questions_linkoff.json` — expected question screens recorded before the link change (referenced by: tests/observe/test_linkoff_screen_reference.py:31)
- `tests/observe/golden_release1_records.json` — release 1 screen record, stated as never regenerated (referenced by: tests/observe/test_render.py:683)
- `tests/observe/golden_release1_surface.json` — release 1 observer output record (referenced by: tests/observe/test_render.py:662)
- `tests/pr_submit/fixtures/auggie-fallback-findings.json` — findings from the fallback review when Augment declines a large pull request (referenced by: tests/pr_submit/test_auggie_fallback.py:151)
- `tests/pr_submit/fixtures/behavioral-drift.json` — case of a fix that passed its checks but changed untested behaviour (referenced by: tests/pr_submit/test_validated_not_verified.py:24)
- `tests/pr_submit/fixtures/checks-fail.json` — CI checks reply with a failure (referenced by: tests/pr_submit/test_ci_classify.py:56)
- `tests/pr_submit/fixtures/checks-pass.json` — CI checks reply, all passing (referenced by: tests/pr_submit/test_ci_classify.py:36)
- `tests/pr_submit/fixtures/checks-pending.json` — CI checks reply, still running (referenced by: tests/pr_submit/test_ci_classify.py:24)
- `tests/pr_submit/fixtures/codex-clean-pr334.json` — slimmed live Codex review with no findings (referenced by: tests/pr_submit/test_codex_reviews.py:89)
- `tests/pr_submit/fixtures/codex-findings-pr336.json` — slimmed live Codex review with findings (referenced by: tests/pr_submit/test_codex_reviews.py:94)
- `tests/pr_submit/fixtures/cosmos-pr266.json` — Augment review snapshot of pull request 266 (referenced by: tests/pr_submit/test_cosmos_review.py:34)
- `tests/pr_submit/fixtures/cosmos-pr337.json` — Augment review snapshot of pull request 337, one-line JSON (referenced by: tests/pr_submit/test_cosmos_review.py:480)
- `tests/pr_submit/fixtures/cosmos-pr377-late-comment.json` — snapshot where a review comment arrives one second after the review (referenced by: tests/pr_submit/test_late_inline_comment.py:34)
- `tests/pr_submit/fixtures/cosmos-pr377-malformed-marker.json` — snapshot with a broken status marker, pull request 377 (referenced by: tests/pr_submit/test_marker_malformed.py:46)
- `tests/pr_submit/fixtures/cosmos-pr455-malformed-marker.json` — snapshot with a broken status marker, pull request 455 (referenced by: tests/pr_submit/test_marker_malformed.py:51)
- `tests/pr_submit/fixtures/cosmos-pr455-malformed-then-good.json` — snapshot with a broken marker followed by a good one (referenced by: tests/pr_submit/test_marker_malformed.py:56)
- `tests/pr_submit/fixtures/crash-after-push-before-completed.json` — run-log fragment for a crash between push start and push finish (referenced by: tests/pr_submit/test_crash_recovery.py:229)
- `tests/pr_submit/fixtures/decline-backtick.json` — Augment decline comment with a backtick-quoted phrase (referenced by: tests/pr_submit/test_detection_contract.py:379)
- `tests/pr_submit/fixtures/decline-comment.json` — Augment decline comment, standard wording (referenced by: tests/pr_submit/test_detection_contract.py:357)
- `tests/pr_submit/fixtures/decline-initial-poll.json` — Augment decline comment seen on the first poll (referenced by: tests/pr_submit/test_detection_contract.py:367)
- `tests/pr_submit/fixtures/decline-twice.json` — two declines in a row, fallback must run once (referenced by: tests/pr_submit/test_idempotency.py:107)
- `tests/pr_submit/fixtures/fail-soft-empty.json` — snapshot with no reviewer activity (referenced by: tests/pr_submit/test_silence.py:36)

## Add to .gitignore
(none)

## Remaining / Not Audited
(none)

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0

Not checked: whether the tests that open these files pass. Two findings for the later passes, neither a reason to delete:
- **Captured-fixture count:** `tests/issue_watch/test_github.py:721` globs the whole `fixtures/captured` folder, and line 713 asserts a count of 26 on a file list I did not trace. Removing any captured file may break that test.
- **Version pin:** `tests/observe/golden_release1_surface.json` is recorded against version 6.1.0 (`tests/observe/release1_surface.py:43`).
