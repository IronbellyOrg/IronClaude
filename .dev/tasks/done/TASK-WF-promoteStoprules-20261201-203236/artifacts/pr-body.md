# Pull request body draft: promote the Stoprule spec-panel variant (issue 877, change set 1 of 2)

Append-only: every task adds its own lines; nothing is overwritten.

## Test results
- Task 2: uv run pytest tests/skills/test_stoprule_script.py -q: 68 passed in 16.45s (copied test, unedited, run before the command test; log ./artifacts/t2-script-test.log:12)
- Task 4: uv run pytest tests/skills/test_spec_panel_stoprule.py -q: 24 passed in 1.03s after the expectation edits (log ./artifacts/t4-edited-test.log:11). Before editing, the copied test passed 24 of 24 against the archived command (./artifacts/t4-unedited-vs-archive.log:11), so no failure comes from today's repository; against the edited command only the drift test failed until its expectations were edited (./artifacts/t4-unedited-vs-edited.log). Each of the adopted edits, reverted one at a time, fails the drift test (./artifacts/t4-revert-check.log:1-8).
- Task 6: sync-dev, verify-sync and lint all exit 0; touched areas 3333 passed; full suite 29685 passed, 3 failed that also fail on the base commit (details in the evidence file, which is not part of the commit).

## Owner decisions recorded for this change set (issue 877, findings.md "Approval record")
- The #520 conflict is accepted: stoprule's sealed ledger and report do not map to the shared finding model. Owner: the #549 plan owner (the plan owner for the shared review stack). End condition: "stoprule's report maps to `review-ledger/1`".
- Keep-and-commit: stoprule.py (2,050 lines) is kept whole and byte-identical to the archive.
- OQ-11, OQ-12, the nine hunk answers and the examples-path answer are taken from the owner brief of 1 Dec 2026, not from the findings approval message of 29 Nov 2026 (which left them open).
- Not in this change: the unattended section (issue 734), today's hard-gate section in the stoprule command, the Diffgate fold, and the 14-case proposed test matrix (listed in findings.md; deferred, no tests written for it).

## Known failing tests, all failing on the base commit as well (not caused by this change)
- Touched areas: 3333 passed, 5 skipped, 2 failed. Full suite: 29685 passed, 85 skipped, 2 xfailed, 3 failed.
- tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module: "No module named ruff" when the test runs `python -m ruff` from the project venv.
- tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified: `git add .claude/settings.local.json` is refused inside the test's scratch repository.
- Compared on a clean extract of the branch base commit (not the current integration tip, which is 6 commits ahead); the stoprule tests are re-run after the rebase.
