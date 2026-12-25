review: 2 of 4

# Re-review of the repaired write-guard plan

## In plain words

Background: this is the second review of the work plan for sub-issue 1829 (repair the checks on where the evaluation harness, the tool that runs the project's evaluations, may write). It checks only what changed since the first review and the two problems that failed it.
What each answer does: No answer needed. The plan passes this review.
Risks: nothing blocking is open. No command or test was run, so the plan's commands were checked by reading only.

## Step 1: evidence

These lines are copied from the `diff -w BASELINE CANDIDATE` output the coordinator supplied.

BEFORE (baseline):

```
< slug: TASK-WF-plan02WriteGuard-20261225-062736
< - No real evaluation run and no model call. No test may read or write the real `~/.claude`.
< First add the test `test_stand_in_claude_dir_is_temporary(real_claude_dir, tmp_path)`: it asserts that `real_claude_dir` is inside `tmp_path` and holds at least one entry. Run the file and save the failing output. Then change the file:
< - `./artifacts/t1-red.log` holds the output of `uv run pytest tests/cli/eval/test_hard_guard_real_home.py -q` taken after adding the new test and before changing the fixture, and it shows `test_stand_in_claude_dir_is_temporary` failing.
< - `./artifacts/t1-green.log` holds the output of the same command after the change, with every test in the file passing and none skipped.
```

AFTER (candidate):

```
> slug: TASK-WF-plan02WriteGuard-20261225-070429
> - No real evaluation run and no model call. No test in `tests/cli/eval/test_hard_guard_real_home.py` may read or write the real `~/.claude` (F2).
> First add the test `test_stand_in_claude_dir_is_temporary(real_claude_dir, tmp_path)`: it asserts that `real_claude_dir` is inside `tmp_path`, then that it holds at least one entry. Before the first run (F1), make a folder with `mktemp -d` (outside the repository and pytest's temporary tree) that holds `.claude` with one file, and type the literal path it prints (no shell variable) as `<stand-in>` in the commands below. Run only the new test with `HOME` set to that folder and save the failing output. Then change the file, and run the whole file with the same `env HOME=<stand-in>` form until the new test passes; only then run it with the plain command, and delete the folder. The changes:
> - `./artifacts/t1-red.log` holds the output of `uv run env HOME=<stand-in> pytest tests/cli/eval/test_hard_guard_real_home.py -q -k test_stand_in_claude_dir_is_temporary` (F1) taken after adding the new test and before changing the fixture, and it shows `test_stand_in_claude_dir_is_temporary` failing.
> - `./artifacts/t1-green.log` holds the output of `uv run pytest tests/cli/eval/test_hard_guard_real_home.py -q` (F1) after the change, with every test in the file passing and none skipped.
> - (F2) Before the commit, `uv run pytest tests/cli/eval -q` and `make lint` pass, and `git status --porcelain --untracked-files=all` lists, outside `.dev/` and `./artifacts/`, only the seven files under Constraints. If the full run or `make lint` fails only in files outside those seven, edit nothing, record the failure in `./artifacts/pr-notes.md` and stop for the coordinator.
```

## Prior blocking findings

### F1: the first test run of Task 1 read the real `~/.claude`. Resolved.

- **The first run is now isolated.** Candidate lines 33 and 41 run only the new test, with `HOME` (the home folder setting) pointed at a throwaway folder.
  - The old fixture (the test's setup function) builds its path from `Path.home()` (`tests/cli/eval/test_hard_guard_real_home.py:122`), so it follows that setting.
  - The new test asks only for that fixture and pytest's temporary folder, so it touches nothing in the real home.
- **It still fails for the intended reason.** The throwaway folder lies outside pytest's temporary folder, so "inside `tmp_path`" fails first.
- **Later runs are safe too.** Every run keeps the throwaway `HOME` until the new test passes, which means the fixture now uses its own stand-in.
  - Every test in the file that touches `.claude` gets its path from that one fixture (lines 193, 206, 257-258, 315-316, 355-356, 424-425 and 488-489).
  - The remaining test, at line 584, touches no home folder.
- **Shared test setup reads no home folder.** I found no home-folder read in `tests/cli/eval/conftest.py` or `src/superclaude/pytest_plugin.py`. The automatic fixtures in `tests/conftest.py` that I saw work on repository and temporary paths.

### F2: no task required the full test run, the lint run or the changed-files check. Resolved.

- **All three checks are now acceptance criteria.** Candidate line 101 puts them in Task 4 and says what to do when a failure lies outside the allowed files. This meets `source.md` line 26.
- **The file count is right.** "Seven files" matches the seven paths on candidate line 19.
- **The contradiction is gone.** Candidate line 22 now matches `source.md` line 25. The wider wording could not hold for the full run, because `tests/cli/eval/test_hook_adapter.py:64-67` reads the real `~/.claude`.
- **The lint command exists.** `make lint` and `scripts/ruff.sh` are both present.

## New findings

None. The changed lines agree with each other, with candidate line 23 (the full run and lint happen once, before the commit) and with the requirements in `source.md`. The new folder name on line 6 matches the package folder.

## Follow-up candidates

None new from this review. The earlier report's lower-grade items were outside this re-review and were not graded again.

## What I covered

- **Read in full:** the candidate, the baseline, the earlier report, `source.md` and `tests/cli/eval/test_hard_guard_real_home.py`.
- **Read or searched in part:** `tests/cli/eval/test_hook_adapter.py`, the Makefile, the shared test setup files, the test plugin and `.gitignore`.
- **Self-check:** the quoted BEFORE lines are in the baseline and the quoted AFTER lines are in the candidate. I confirmed this by reading both files and searching for fragments of the changed lines, not by running `grep -nF` on whole lines.
- **Not checked:** no command or test was run. I did not verify the supplied sha256 values, whether `make lint` passes today, or whether `uv.lock` is tracked (it is listed in `.gitignore`).
- **Delivery:** a short notice I tried to send to the main session was blocked by the launch-level guard hook. I did not retry it, and this reply is the only copy of the report.

verdict: PASS

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

## Findings block

```findings-v1
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
```
