# Fixes made between tasks (executor, 2026-12-23)

Three tests in `tests/skills/` failed because of earlier completed tasks. They were fixed after Task 11 completed and before Task 12 started, so they sit in no task window.

- Task 10: the plan template named an example output file `summary.md`, a name Claude Code refuses to write (`test_instruction_text_has_no_refused_write_name`). Changed to `<name>.md` in the three template copies and the pinned wording test.
- Task 6: the new `superclaude evidence` command was not in the release-testing catalogue (two tests in `test_release_testing_coverage.py`). Added `cli:evidence` to group G06 in `templates/catalogue.md` and an entry in `docs/testing/release/G06-pr-git-closeout.md`, whose commands were run once.

Result after the fixes: the six related test files pass (683 passed, 1 xfailed).

After Task 17 completed, one more gap was closed in the secret remover: a token right after an escaped line break or a terminal colour code was not removed. Changed `src/superclaude/cli/evidence/secrets.py`, the same patterns in `scripts/worktree_cleanup.py`, and tests at the end of `tests/evidence/test_redaction.py`. Fresh reviewers checked it in three rounds; the problems of the first two rounds were fixed, and the third found only that a signed login token over 64 KiB on a very long line can be missed, which the code comment now states. The final review's state covers these files.
