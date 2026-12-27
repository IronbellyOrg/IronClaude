# Issue 1775, part 09: the tests catch scanner drift and cannot skip silently

## In plain words

Background: Two hook scripts, `block-bare-python.sh` and `require-orca-worktree-agent.sh`, each hold a copy of the same shell command scanner (an awk program between two `AWK` marker lines). No test notices when one copy is changed and the other is not. Separately, the test file of the push hook skips 33 tests without any failure when the hook lacks its `L2_GIT=` line, and one expected failure in it is not strict, so it would pass unnoticed if the behaviour changed. This part changes tests only. The coordinator ordered it on 2026-12-27 (message msg_4f8b8ee01060) on branch `ironbelly/issue-1775-p09`.

What each answer does: No answer needed. This is the source text of a plan.

Risks: No script changes, so no guard can refuse less. If the one expected failure passes once it is strict, the worker stops and reports it and does not loosen it.

## Facts read at commit 2e8e3d343e (2026-12-27)

1. Scanner copies, both under `src/superclaude/hooks/scripts/`:
   - `block-bare-python.sh`: the opening marker `read -r -d '' SCANNER <<'AWK'` is line 76 and the closing line `AWK` is line 329.
   - `require-orca-worktree-agent.sh`: the same opening marker is line 76 and the closing line `AWK` is line 342.
   - A plain `diff` of the two texts between the markers shows eight differing places today (the part text of 2026-12-25 says seven): one block of 13 lines that only the worktree hook has (the tail of the reset function with `isorca[d] = 0`, and the functions `track` and `fin`), and seven single lines that differ: the function `sep` (adds `fin(o)`), the line `if (!need[o]) ...` (adds `track`), the command-word line (python and pip names in one script, the `orca` and `orca-ide` test in the other), and four places that add `fin(...)` after `endword(...)`.
   - `block-detached-background.sh` holds a different, much shorter program between its own `AWK` markers (lines 60 to 113). It is not a copy and is not compared.
   - Part 01 changed the header comment and the refusal text of the worktree hook; both lie outside the markers.
2. `tests/hooks/test_shell_scanner_copies.py` does not exist.
3. `tests/hooks/test_launch_level_pre_push.py`:
   - lines 1361 to 1363 define `HOOK_HAS_SEAM` (true when the source hook has a line that starts with `L2_GIT=`); lines 1364 to 1367 define the skip marker `needs_seam` from it;
   - `@needs_seam` stands on 31 tests (first at line 1476, last at line 3798);
   - two hand-written copies of the same skip stand at lines 1530 to 1533 (`test_install_fake_git_replaces_only_the_seam_line`) and 1802 to 1805 (`test_allowed_ordinary_actor_no_git`);
   - `test_order_protected_beats_ignored` uses the condition at line 1975 (`marker = fake_git(repo) if HOOK_HAS_SEAM else None`) and at lines 1980 to 1981 (`if marker is not None:`);
   - `install_fake_git` (line 1456) already fails clearly at line 1463: `assert len(seam) == 1, f"expected one L2_GIT= line, found {len(seam)}"`;
   - the expected failure is at lines 3467 to 3472: `@needs_seam`, then `@pytest.mark.xfail(strict=False, reason="stated residual: ...")` on `test_shallow_file_toggled_inside_one_git_call_is_a_stated_residual`. Run on 2026-12-27 at this commit it reports XFAIL (1 xfailed), so strict mode keeps it green today.
   - The source hook `src/superclaude/hooks/scripts/launch-level-pre-push.sh` has the line `L2_GIT=/usr/bin/git` at line 29, so no test is skipped for this reason today. The module-level `pytestmark` skip (not Linux, or no uv) at lines 63 to 65 and the skip of `test_t16c_real_second_uid` (needs root and setpriv) at lines 752 to 756 are other skips and stay.

## What changes

A. New file `tests/hooks/test_shell_scanner_copies.py`:
   - A helper reads the text between the opening marker line and the closing `AWK` line of a script and fails clearly when a script does not have exactly one such pair.
   - A helper lists the differing places between two scanner texts, in order, each as the lines of the first script and the lines of the second (standard library `difflib`).
   - A written list `ALLOWED` holds exactly the eight places of fact 1, each with its lines from both scripts.
   - Test 1: the differing places of the two real scripts equal `ALLOWED`. Any change to one copy only, to shared lines or to an allowed place, fails it.
   - Test 2 (the standing proof that the check can fail): a temporary copy of one script under the pytest temporary folder gets one shared line changed; the helper then reports a place that is not in `ALLOWED`, and the changed line is in it. The real scripts are never written.
   - Test 3: the helper fails clearly on a text without the markers.
   - The scripts are only read as text; no hook is started.

B. `tests/hooks/test_launch_level_pre_push.py`:
   - `HOOK_HAS_SEAM` and `needs_seam` are removed, and so are the 31 `@needs_seam` lines and the two hand-written skip copies. The tests themselves stay, unchanged, and always run.
   - `test_order_protected_beats_ignored` always installs the fake git and always asserts `not marker.exists()`.
   - The expected failure becomes `strict=True`, with the same reason text.
   - One new test shows the clear failure: on a prepared repository whose installed hook copy (in the temporary home) has its `L2_GIT=` line removed, `install_fake_git` raises `AssertionError` with the text `expected one L2_GIT= line, found 0`.
   - No other test is changed, deleted or loosened.

C. One-time proof in the build record that the skips are gone (not a test in the repository): in a temporary folder outside the checkout, a copy of the needed tree (the test file with its helpers and fixtures, and the source files it reads) is made whose copy of `launch-level-pre-push.sh` has no `L2_GIT=` line. The seam tests are run there before the change (they are reported as skipped with the `needs_seam` reason) and after the change (no skip with that reason; they fail). The temporary folder is removed afterwards. If the copied tree cannot run the file at all, the worker records what happened and shows the same thing with pytest's collection of the copied file (skip marks before, none after); it does not change a script or weaken a test to make the proof work.

## Files that may change (and no others)

- `tests/hooks/test_launch_level_pre_push.py`
- `tests/hooks/test_shell_scanner_copies.py` (new)

## Checks

- Before any edit: the full file `tests/hooks/test_launch_level_pre_push.py` is run once and its counts are saved (passed, skipped with reasons, xfailed).
- Tests first for A: the new file is written with tests 1 to 3 while `ALLOWED` still lacks one of the eight places, and is seen to fail on test 1; then the list is completed and the file passes. Test 2 is the standing proof named in the part text.
- After B: the full file is run again. Expected: the passed count grows by one (the new test), the skips are only those of the other two reasons of fact 3, and 1 xfailed. No skip names the missing line.
- `make lint` and `uv run ruff format --check src/ tests/`. `make sync-dev` and `make verify-sync` are run as the part rules ask, although no file under `src/superclaude/` changes.
- A search that `needs_seam` and `HOOK_HAS_SEAM` no longer stand in `tests/`.

## Not changed, listed as follow-up

- The scanner program of `block-detached-background.sh` is a different program and has no comparison test.
- The plugin copies of the two scripts are pinned as byte copies by other tests and are not compared here.

## Rules that apply

- No change may make a guard refuse less; no script changes at all.
- No test is deleted, loosened or skipped. If the strict expected failure passes, stop and report it instead of loosening it.
- Tests start hook scripts only with a temporary home folder and made-up input.
- Only the two files named above change.
- No installed hook and no real settings file is touched, and nothing under `.claude/` is staged.
- While building only the named test files run. No full test run, no commit, no push and no pull request is part of the plan; each needs the coordinator's word.
- The pull request notes list one outcome per finding number (C-1402, C-0868, C-1053, C-1054, C-1096), the tests with before and after results, that no verdict changed, and the follow-up list. The body carries the line `Refs IronbellyOrg/IronClaude#1775 (part 09)` and no closing word with the issue number. No issue is created.
- If a retry ladder is needed, its adviser calls use the sonnet alias (owner, relayed by the coordinator: "A6 -recomment sonnet").

## Revision 1

- Replaces package: TASK-WF-part09Source-20261227-003246 (archived under .dev/tasks/archive/TASK-WF-part09Source-20261227-003246/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/reflect/pre-part09Source-20261227003800/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part09Source-20261227-004707 (archived under .dev/tasks/archive/TASK-WF-part09Source-20261227-004707/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1775/.dev/reflect/rereview-part09Source-20261227-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
