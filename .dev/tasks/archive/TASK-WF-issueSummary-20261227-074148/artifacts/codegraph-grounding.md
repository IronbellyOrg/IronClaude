# Codegraph grounding

## Run state

- index_state: error (status reported "Changes since index: unknown")
- checked_at: 2026-12-27T07:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1790
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1790
- access: none
- token: graph:parse_failed

## Resolved symbols

Resolved with Grep and Read: `.gitignore`, `docs/testing/release/G03-review-reflect.md`, `docs/testing/release/G06-pr-git-closeout.md`, `docs/testing/release/README.md`, `docs/testing/v5.0.0/user/D07-pr-submit.md`, `docs/testing/v5.0.0/user/D12-reflect.md`, `tests/skills/test_model_alias_policy.py::test_d12_manual_test_does_not_pin_the_old_reflect_model`, `tests/skills/test_release_testing_step_files.py`, `read_blocks` in `src/superclaude/skills/sc-release-testing-protocol/scripts/run-test.sh`.

## Dependents

- The runner `read_blocks` only tests that a line starts `reuse:`; the path is read by the session, so no code changes.
- `tests/docs/test_post_release_docs.py` and `tests/skills/test_release_prep_runs_post_release.py` read the G06 file.
- `tests/skills/test_model_alias_policy.py` reads the D12 guide by path.
- No relative links found in D07 or D12.

## Pre-check

Named files exist; the two new paths and `docs/testing/README.md` do not exist yet. Dependents not named by a task: none found (Grep).
