# Task 25 final gate (both parts on the tree)

Date: 2026-12-09 (UTC). Result: NO REGRESSION.

## How it was run

The first two attempts were lost (a host /proc fault, then the host out-of-memory killer and a workspace restart that wiped /tmp). This run kept everything under .dev/test-runs/ (not part of the pull request, never staged): 41 per-folder chunks (at most 40 test files each), one chunk at a time, no xdist, with `nice`, a 3 GB free-memory check before each chunk, and one retry on a kill signal. Runner: .dev/test-runs/run-chunks.sh. No chunk needed a retry; the baseline runner paused once for low memory and resumed.

- Baseline: commit 8ba750f63 as a clean `git archive` copy at .dev/test-runs/baseline-copy with its own venv (`uv pip install -e ".[dev]"`, ruff 0.15.20). No .claude/ copies (only .claude/settings.json is tracked).
- Branch: this worktree, with the .claude/ copies made by `make sync-dev` in Task 13.
- Collection list: ./collect-after-final.txt (34830 tests collected), compared with ./collect-before.txt.
- Comparison: ./final-compare.txt (compare_junit.py of Task 13, run on the merged chunk results).

## Counts (junit testcases)

| Run | Passed | Failed | Errors | Skipped | Total |
|---|---|---|---|---|---|
| Baseline 8ba750f63 | 34684 | 21 | 15 | 101 | 34821 |
| Branch (both parts) | 34732 | 2 | 0 | 97 | 34831 |

## Regressions

None (0). The first pass listed 2: tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module. Cause: the branch .venv had no ruff module ("No module named ruff"), the baseline venv had it. I installed ruff==0.15.20 into the untracked branch .venv and reran the chunk; both passed (see the RERUN lines in ./final-compare.txt). First-pass output is kept in .dev/test-runs/final-compare-first-pass.txt.

## Allowed renames (2)

tests/skills/test_model_alias_policy.py::test_agent_may_name_a_gateway_model_in_no_tier[-claude-gw-muse-ember-1.0] and the [[1m]-...] twin (the same ids as in Task 13).

## New ids

6 new tests, all in tests/unit/test_ccsession_tiers.py (Ember window, no smaller backup window, picker lists Muse Ember, Tier 4 fall back from Luna to Ember, Tier 4 order, missing T4Model04 slot). 6 new or renamed parametrizations in tests/skills/test_model_alias_policy.py. Full lists in ./final-compare.txt.

## Failed before, pass now (34, reported only)

23 tests/audit mirror tests, 5 in tests/cli/test_install_retired_files.py, 2 in tests/cli/test_verify_sync_hooks.py and 4 in tests/skills/test_review_severity_rule.py. Causes seen in the baseline logs: the audit and verify-sync tests read the gitignored .claude/ copies ("No such file .claude/agents/rf-qa-qualitative.md", "MISSING in .claude/skills/"), and the install-retired-files and severity-rule tests need a git repository (`git archive ... v5.0.0` exits 128; "no plugin sc-implement-protocol files tracked"). See the next section.

## The environment difference

The baseline copy (a `git archive` extract) has no .claude/ mirror folders and no git repository; the branch run has both. Tests that compare src/ with .claude/ or call git therefore fail on the baseline and pass on the branch. That is an environment difference, not a code change.

## Pre-existing failures

Failures present on the baseline (so not regressions): 36 ids (21 FAILED, 15 ERROR), listed in ./final-compare.txt under "pre-existing baseline failures". Two of them still fail on the branch: tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero and tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified. The earlier full-suite baseline run (before the restart, results wiped) listed 30 (19 FAILED, 11 ERROR), copied in ./baseline-summary.txt; I did not find out why the chunked baseline has 6 more. The pull request body uses the 36 of the run that was compared.

## Other gate steps (./final-gate-steps.txt)

- make lint: exit 0 (architecture check 0 errors, 5 warnings; ruff all checks passed).
- make sync-dev: exit 0. make verify-sync: exit 0 ("All components in sync").
- Frozen check (git diff --exit-code origin/integration -- the three frozen fixtures and docs/testing/v5.0.0/): exit 0, no output.
- git status before and after make sync-dev: the tracked paths are identical, and no .claude/ path is staged (0).
