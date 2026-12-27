# Task 2 note: the removed names, the counts and the one-time proof

Written 2026-12-27 after the edits to `tests/hooks/test_launch_level_pre_push.py`.

## Search for the removed names

Command, run from the checkout root: `grep -rn -E 'needs_seam|HOOK_HAS_SEAM' tests/ --include='*.py'`
Result: no line (grep exit status 1, which means no match).
The same search without the file filter finds only two stale compiled files that git ignores, under `tests/hooks/__pycache__/`, left by runs before this task; no source file holds either name.

## Counts

- Before (`./artifacts/t1-baseline.md`, line 11): 409 passed, 1 skipped, 1 xfailed.
- After (`./artifacts/t2-green.md`, line 11): 410 passed, 1 skipped, 1 xfailed. 410 is 409 plus the one new test `test_install_fake_git_fails_loudly_without_the_seam_line`.
- The one skip is the test at line 752 (it needs root to push as a second user); its reason does not name `L2_GIT`.
- The expected failure `test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual` is now strict and is still reported as xfailed; no test is reported as xpassed.
- `tests/hooks/test_launch_level_guard_l2_tokens.py`, run as its own command (`./artifacts/t2-l2-tokens.md`, line 8): 191 passed.

## The one-time proof (the fallback was not needed)

A copy of the test tree and of `src/superclaude` was made in a folder from `mktemp -d` under `/tmp`, and the line that starts with `L2_GIT=` was removed from the copied `launch-level-pre-push.sh` only. The tests were selected with `-k` and the 33 test function names that carried the skip (31 with the shared mark, 2 with a hand-written copy); with their variants they are 38 test cases.

- Before the change (`./artifacts/t2-seam-before.md`, line 41): 38 skipped, each with the reason that names the `L2_GIT=` line, and the run ended with exit status 0. The summary header says `result: error` because the capture tool has no "all skipped" result; the pytest line is the outcome.
- After the change (`./artifacts/t2-seam-after.md`, line 452): 37 failed, 1 xfailed, no skip. The failures stop at `expected one L2_GIT= line, found 0` or at the hook's refusal.
- The copied folder was removed after the second run; the script printed `removed:` and no `/tmp/p09-seam.*` folder exists.
- The real `src/superclaude/hooks/scripts/launch-level-pre-push.sh` was never changed (`./artifacts/t2-status.md`).

In the copied file the lines that start with `@needs_seam` or hold `HOOK_HAS_SEAM` numbered 36 before and 0 after.

## The diff

`./artifacts/t2-diff.md` is the diff of the test file against commit 2e8e3d343e. It holds the removed definitions and marks, the two changed places of `test_order_protected_beats_ignored`, `strict=True`, and the added test. The added test rewrites the hook copy inside the temporary home by rename, as `install_fake_git` does.
