# Notes for the pull request of issue 1775, part 09

Refs IronbellyOrg/IronClaude#1775 (part 09)

No closing word is used with the issue number: the issue stays open for its other parts.

## In plain words

Two hook scripts each carry their own copy of the same shell command scanner (the awk program that reads a command word by word). Until now no test noticed when one copy changed and the other did not. And 33 tests of the push hook would have been skipped, without any failure, if that hook ever lost the line that names the git program it calls. This part changes tests only: a new test fails when the two scanner copies drift apart, and the 33 tests now always run.

## What changed in each file

`tests/hooks/test_shell_scanner_copies.py` (new, 5 tests, starts no hook):

- It reads the scanner text of `src/superclaude/hooks/scripts/block-bare-python.sh` and `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` (the lines between the opening line `read -r -d '' SCANNER <<'AWK'` and the next `AWK` line) and compares them with `difflib` from the standard library.
- A written list `ALLOWED` holds the seven places where the two copies may differ, each with the exact lines of both scripts and one comment line that says why.
- Test 1 passes only when the differing places equal that list. Test 2 changes one shared line in a temporary copy and expects it to be reported. Three more cases check that a text without exactly one marked scanner is refused with a clear message.

`tests/hooks/test_launch_level_pre_push.py` (17 lines added, 50 removed):

- The condition `HOOK_HAS_SEAM`, the skip mark `needs_seam` built from it, its 31 uses and its two hand-written copies are removed. The test bodies are unchanged.
- `test_order_protected_beats_ignored` now always installs the stand-in git and always asserts that it was not called.
- The one expected failure (`test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual`) is now strict, with the same reason text.
- One new test, `test_install_fake_git_fails_loudly_without_the_seam_line`, shows that the helper fails with `expected one L2_GIT= line, found 0` when the hook copy in the temporary home has lost that line.

## One outcome per finding

- C-1402 (the scanner in `require-orca-worktree-agent.sh` is a copy of the one in `block-bare-python.sh`): the copy stays; a test now fails when the two drift apart outside the seven listed places.
- C-0868 (about 230 lines of shell tokenizer are copied between two hooks): the same test covers it; no script was changed.
- C-1053 (a skip condition could silently skip 31 push-hook tests): the condition and its mark are removed; 33 test functions (31 with the mark, 2 with a hand-written copy) always run and fail loudly if the line is missing.
- C-1054 (the expected-failure test was not strict): it is strict now, and it still fails as expected today.
- C-1096 (skip conditions and fallbacks written for work that is finished): the two hand-written skip copies and the fallback condition in `test_order_protected_beats_ignored` are removed.

## Tests, before and after

| What | Before | After |
|---|---|---|
| Push-hook test file, whole file | 409 passed, 1 skipped, 1 xfailed (`./artifacts/t1-baseline.md`) | 410 passed, 1 skipped, 1 xfailed, none xpassed (`./artifacts/t2-green.md`) |
| New scanner test, list one place short (failing first) | 1 failed, 4 passed; the failure names the `sep` line (`./artifacts/t1-red.md`) | 5 passed (`./artifacts/t1-green.md`) |
| The 33 formerly skippable test functions (38 cases), run in a temporary copy of the tree whose hook has no `L2_GIT=` line | 38 skipped, each with the reason that names the `L2_GIT=` line (`./artifacts/t2-seam-before.md`) | 37 failed, 1 xfailed, no skip (`./artifacts/t2-seam-after.md`) |
| `tests/hooks/test_launch_level_guard_l2_tokens.py` (imports the changed file) | not run before | 191 passed (`./artifacts/t2-l2-tokens.md`) |

The one skip that remains in the whole-file run is the test that needs root to act as a second user; it has nothing to do with the removed condition. The temporary copy was removed after the proof. `make sync-dev`, `make verify-sync`, `make lint` and `uv run ruff format --check src/ tests/` all end with exit status 0 (`./artifacts/t3-checks.md`). The full test suite was not run.

## The count of differing places

The part text of 2026-12-25 says seven places differ. That still holds on today's code (commit 2e8e3d343e): one block of 13 lines that only the worktree hook has, the `sep` line, the `if (!need[o])` line, the command-word line, and three other lines where the worktree hook adds `fin(...)`. Part 01 changed the header comment and the refusal text of the worktree hook, which lie outside the scanner text.

## What did not change

No script changed: nothing under `src/`, `plugins/` or `docs/` is touched (`./artifacts/t3-status.md` lists the two test files only). No refusal verdict of any guard changed. No test was deleted or loosened and no skip was added.

## Open point from the plan review (recorded as it is)

- F1 (Medium) of the final plan review: the plan's source text still names pytest's collection listing as the backup proof, while the plan counts the skip-mark lines. The backup was not needed: the copied tree ran, so the main proof stands.

## Follow-up list (no issue created)

From the source section "Not changed, listed as follow-up":

- The scanner program of `block-detached-background.sh` is a different program and has no comparison test.
- The plugin copies of the two scripts are pinned as byte copies by other tests and are not compared here.

From handoff 38:

- The scanner of `block-detached-background.sh` has no comparison test (the same point as above).
- The plugin copies of the two scanner scripts are not compared by the new test (the same point as above).
- The plan revision tool rewrites only the `slug:` line, so an owner name inside a plan keeps naming the replaced package.

Found while building:

- The evidence capture tool marks a harmless result as failed or as an error: a search with no match, and a pytest run in which every selected test is skipped (`./artifacts/t2-seam-before.md` says `result: error` with exit status 0).
