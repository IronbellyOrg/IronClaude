FINAL: pass

All 24 acceptance criteria are met at the end state, no constraint is broken, and the five saved reviewer prompts match the template. I ran no test and changed no file; pass and fail results come from the saved logs.

Paths below are relative to the checkout `/home/coder/workspaces/worktrees/IronClaude/issue-1765`. "PKG" is `.dev/tasks/to-do/TASK-WF-subIssue1811OfIs-20261225-101352`, and `commands.py` is `src/superclaude/cli/swarm/commands.py`.

## Acceptance criteria

- T1.AC1 met `PKG/artifacts/t1-fail.log:15`: the four-option test fails with 3 workers staged instead of 4. Line 21 shows the `--reviewers 9` test fails because the parent exits 0 and launches. Line 34 says the no-option test already passes.
- T1.AC2 met `PKG/artifacts/t1-move-swarm.log:164`: one full swarm run, 3370 passed, 23 skipped, no failure.
- T1.AC3 met `PKG/artifacts/t1-pass.log:22`: the five named files, 113 passed, 2 skipped, exit code 0.
- T1.AC4 met `PKG/artifacts/t1-pass.log:12`: the normal-run test files pass. `tests/swarm/test_commands_run.py` is unchanged, and `tests/swarm/test_swarm_run_inputs.py` has additions only.
- T1.AC5 met `tests/swarm/test_tmux_detached.py:453`: that test has no changed line, and the tmux-missing test (`tests/swarm/test_tmux_fallback.py:166`) and the `--tui` refusal test (`tests/swarm/test_run_tui_integration.py:88`) are unchanged since Task 1 started. They pass in `PKG/artifacts/t4-pass.log:22`.
- T1.AC6 met `commands.py:1800`: the target, output and transport overrides exist once (lines 1800, 1802, 1804). The old copies in the background branch are gone.
- T1.AC7 met `commands.py:1644`: `run_cmd` reads no runtime id at start. The plan's line 1616 has moved, which is a pointer only.
- T2.AC1 met `PKG/artifacts/t2-fail.log:15`: the recorded argument list had no `--auto-inject-guard` (0 instead of 1).
- T2.AC2 met `PKG/artifacts/t2-pass.log:18`: 49 passed, 2 skipped, exit code 0.
- T2.AC3 met `commands.py:1898`: this is the only call of `_launch_detached_run` in `src` and `tests`, and line 1901 passes the option's value.
- T2.AC4 met `commands.py:1275`: the function reads no runtime id at start.
- T3.AC1 met `PKG/artifacts/t3-fail.log:16`: the relative target was staged as given, and line 23 shows the same for the prompt folder. Lines 58 and 67 show the replayed child could not find either path. Line 39 says the absolute-path test already passes.
- T3.AC2 met `PKG/artifacts/t3-pass.log:19`: 68 passed, 2 skipped, exit code 0.
- T3.AC3 met `commands.py:1882`: paths are made absolute only inside the background branch (lines 1890 to 1897). The normal-run tests pass at `PKG/artifacts/t3-pass.log:11`.
- T3.AC4 met `commands.py:1644`: no runtime id is read at start.
- T4.AC1 met `PKG/artifacts/t4-fail.log:20`: the too-small-target case exits 0 instead of 1. Lines 29 and 39 show the same for the schema and empty-model-list cases. Line 53 says the two passing-job cases already pass.
- T4.AC2 met `PKG/artifacts/t4-pass.log:22`: 82 passed, 2 skipped, exit code 0.
- T4.AC3 met `commands.py:1289`: the tmux refusal is still first and exits 2 (line 1296). Both dependent tests are unchanged and pass in `PKG/artifacts/t4-pass.log:9-11`.
- T4.AC4 met `commands.py:1341`: the parent's check runs before the output folder is created at line 1351. `tests/swarm/test_tmux_detached.py:684` asserts the file and folder list is unchanged for all three refused cases.
- T4.AC5 met `commands.py:1275`: no runtime id is read at start.
- T5.AC1 met `PKG/artifacts/t5-pass.log:17`: 18 passed, exit code 0.
- T5.AC2 met `tests/swarm/test_swarm_run_inputs.py:529`: the three written sets (lines 529 to 542) name exactly the 15 parameters of `run_cmd` (`commands.py:1645-1659`). The test at line 556 checks both directions, and line 570 proves an unclassified option is named.
- T5.AC3 met `PKG/artifacts/pr-notes.md:5`: the three sentences are on lines 5 to 7, and the log list is on line 9.
- T5.AC4 met `commands.py:1644`: `git diff` of the Task 5 start snapshot (350b4e75) against the working tree shows no change under `src/`.

## Constraints checked

- **Scope, no new option, nothing under `docs/`:** the source diff adds no `click.option`. The only `docs/` entry is the untracked `docs/memory/reflect/deviation-patterns-issue-1765.md`, which is byte-identical to the Task 1 start snapshot, so this build did not change it.
- **No model call, real run or tmux session:** the new tests patch the tmux launch function (`tests/swarm/test_tmux_detached.py:517-529`, `tests/swarm/test_auto_inject_guard.py:402-413`) and replay with the stub transport.
- **Failing first and move first:** fail logs exist for Tasks 1 to 4, and the single full swarm run is saved.
- **Launch folder unchanged:** `commands.py:1395` still passes `cwd=output_path`, and that line is not in the diff.
- **Argument positions:** the output argument is at positions 5 and 6 (`commands.py:1384-1385`), the flag follows at line 1388, and the staged job file is last at line 1389.
- **Order of the four existing refusals:** tmux at 1289, job id at 1298, session name at 1308 and output folder value at 1321 all still exit 2, ahead of the new check at 1341.
- **No file removed or moved, no fixture re-recorded:** the only changed tracked files are the four delivery files.
- **No existing test loosened:** the diff of the three test files has no removed line.
- **Staging:** nothing under `.claude/` or `.dev/issues/` is staged.

## Notes (not issues)

- `PKG/artifacts/retries/T2/notes.md:2` noted: all four answers are `n`. The test checks only the top level of the staged file for the key; the code writes no such key anywhere.
- `PKG/artifacts/retries/T4/notes.md:2` noted: all four answers are `n`. The 2 skipped tests skip when tmux is present, which is a wording mismatch only.
- noted: `PKG/artifacts/t1-fail.log:15` stops at the first failed assertion, so it shows the 3 workers but not "the job file's other values". The removed code in the diff confirms the old branch returned before the option blocks, so the claim is true.
- noted: `PKG/artifacts/t3-fail.log:40` says temporary copies `tests/swarm/tmp_t3_probe_a.py` and `tmp_t3_probe_b.py` were used. Neither exists now.
- noted: `PKG/progress.md`, `PKG/artifacts/pr-notes.md`, the logs and `PKG/artifacts/retries/` are still untracked. They must be staged with `git add .dev/tasks` before the commit.

## Saved prompts compared with the template

All five prompts (`PKG/artifacts/retries/T1` to `T5`, file `prompt-1-1.md`) have no template difference.

- Line 1 of each equals that task's start sha in the ledger.
- The opening line and the seven slot labels appear once each, in template order.
- The three later slots are empty.
- Every non-blank line after the last slot equals template lines 332 to 351 of `qa.md`, in the same order.

## Not checked

- I did not re-run any test or `make lint`.
- I cannot prove from the files that the full swarm run log was made after the move and before Task 2; I only confirmed its outcome line.
- I did not read `PKG/source.md`; I judged against the plan only.
- I did not check free text inside the filled task-brief, constraints and diff slots of the saved prompts, because slot content is outside the comparison.

| Status | Result |
|---|---|
| DONE | Reviewed all 24 acceptance criteria, the constraints, both notes files and the five saved prompts: no blocking defect. |
| NEXT | Stage the untracked package files with `git add .dev/tasks` before the commit. |
