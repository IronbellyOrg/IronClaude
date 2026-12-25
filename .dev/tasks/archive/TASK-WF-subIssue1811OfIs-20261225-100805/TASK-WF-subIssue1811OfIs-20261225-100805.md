---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-subIssue1811OfIs-20261225-100805
version: "1"
priority: High
created_date: "2026-12-25"
---

# Swarm run: background runs keep every option and find relative paths (sub-issue 1811)

Source: ./source.md
Goal: `superclaude swarm run --detached` starts a background job with the same settings as a normal run: every option reaches the job, a relative target or prompt folder is found, and a job the first checks would refuse is refused by the parent before anything is written or launched.

## Constraints

- Scope is deliverable D2 of the source only. No change for any other deliverable, no new command option, no change under `docs/` (the source lists no document line).
- No model call, no real swarm run and no tmux session. The tmux launch function is patched; a staged job is replayed with the stub transport from the folder the launch recorded (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it may already pass. The failing output and the passing output are saved under `./artifacts/`.
- Move first (rule R8 of the source): Task 1 moves the branch and deletes its copies, runs `uv run pytest tests/swarm` once, and saves that output, before any later task changes behaviour.
- Apart from that one run, run only the test files a task names while building. The full `uv run pytest tests/swarm` and `make lint` are the executor's gate before the single commit (rule R3 of the source).
- The background job keeps starting in the output folder (source, design decision item 4). Do not change the `cwd` passed to `launch_detached`.
- In the child's argument list the output argument stays at positions 5 and 6 and the staged job file stays last; `test_detached_parent_defers_completion_to_actual_child` in `tests/swarm/test_tmux_detached.py` (lines 487 to 490) pins both.
- The order of the refusals inside `_launch_detached_run` that exist today stays: tmux missing, job id, session name and missing output folder value are checked first and keep exit 2.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source). No existing test is loosened (the source found none that pins the old behaviour).
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

## Phase 1: One option path for normal and background runs

## Task 1: Move the background branch below the option blocks in `run_cmd`

In `src/superclaude/cli/swarm/commands.py`, function `run_cmd` (definition at line 1616): move the `if detached:` branch (lines 1765 to 1783) to just below the label block (lines 1866 to 1870) and above the comment that starts "Acquire before preflight" (line 1872). Delete the branch's own copies of the job-is-an-object check and of the target, output and transport overrides (lines 1766 to 1778), because the normal path's copies (lines 1790 to 1801) now run first. The moved branch keeps the `runtime.mode = "detached"` stamp, the call `_launch_detached_run(spec_dict=spec_dict, input_mode=mode)` and the `return`. The refusal of `--tui` with `--detached` (lines 1751 to 1757) stays where it is. The parent still does not claim the output folder (`_claim_active_output`, line 1878, stays below the branch). Update the comment above the branch and the comment at lines 1748 to 1750 so they describe the new place. Source: section D2, design decision item 1; sub-issue item 1.

The option blocks for reviewers (1821 to 1834), line cap (1844 to 1847), timeout (1855 to 1856) and label (1866 to 1870) then apply to background runs, and the reviewers range refusal (exit 2) fires before any launch.

Write the tests first, in `tests/swarm/test_tmux_detached.py`, with `swarm_tmux.is_tmux_available` and `swarm_tmux.launch_detached` patched as `test_detached_parent_defers_completion_to_actual_child` (line 453) does, and `HOME` set from `_child_env` (line 279).

- Lens mode, `--lens bare-review --detached --transport stub --target <file> --output <dir> --reviewers 4 --target-line-cap 100 --timeout-sec 30 --label L`: the staged job file `.swarm-detached-spec.json` holds `workers.count == 4`, 4 entries in `workers.models`, `target.truncation.line_cap == 100`, `workers.timeout_sec == 30`, `caller.invocation_label == "L"` and `normalization.recipe_args.caller_label == "L"`. Then run the recorded argument list unchanged with `subprocess.run` from the recorded folder with `_child_env`: exit 0 and `manifest.json` has `preflight.workers_requested == 4`.
- Job-file mode (job from `_completion_spec`, line 263) with `--detached` and none of the four options: the staged file's count, models, line cap, timeout and label equal the job file's values.
- `--lens bare-review --detached --reviewers 9 ...`: exit 2, the patched launch function is not called and no staged file exists.

Acceptance criteria:
- `./artifacts/t1-fail.log` holds the run of the three new tests before the move: the four-option test fails because the staged file holds 3 workers and the job file's other values; the `--reviewers 9` test fails because the parent exits 0 and launches; the no-option test may already pass and the log says so.
- `./artifacts/t1-move-swarm.log` holds one run of `uv run pytest tests/swarm` made after the move and before Task 2 starts, with no failure (rule R8).
- `./artifacts/t1-pass.log` holds the run of `uv run pytest tests/swarm/test_tmux_detached.py tests/swarm/test_tmux_fallback.py tests/swarm/test_run_tui_integration.py tests/swarm/test_swarm_run_inputs.py tests/swarm/test_commands_run.py` after the move, with every test passing.
- A normal run produces the same job as before: `tests/swarm/test_swarm_run_inputs.py` and `tests/swarm/test_commands_run.py` pass unchanged.
- Dependents keep working unchanged: `test_detached_parent_defers_completion_to_actual_child` (`tests/swarm/test_tmux_detached.py` line 453), `test_run_cmd_detached_exits_usage_when_tmux_missing` (`tests/swarm/test_tmux_fallback.py` line 166, still exit 2) and `test_fr3_tui_detached_rejected` (`tests/swarm/test_run_tui_integration.py` line 88, still exit 2).
- `run_cmd` holds one copy of the target, output and transport overrides.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1616

## Phase 2: The child gets what the job file cannot carry and finds its files

## Task 2: Pass `--auto-inject-guard` to the background job as a flag

Depends on: Task 1

In `src/superclaude/cli/swarm/commands.py`: give `_launch_detached_run` (line 1274) a keyword argument `auto_inject_guard: bool = False`, and pass `auto_inject_guard=auto_inject_guard` from the moved branch in `run_cmd`. When it is true, the child's argument list (lines 1353 to 1362) gains the literal `--auto-inject-guard` after the output folder value and before the staged job file path, so the output argument stays at positions 5 and 6 and the job file stays last. The flag is not written into the job file, because the job schema refuses unknown fields. Source: section D2, design decision item 2; sub-issue item 2.

Write the test first, in `tests/swarm/test_auto_inject_guard.py`, with the tmux functions patched as in Task 1: a job file with `lens` `custom` and an absolute `custom_prompt_dir` built with `_write_three_files` (line 63; the job dict as in the custom prompt case of `_recorded_run_prompt`, `tests/swarm/test_injection_guard_all_paths.py` lines 640 to 652; give it a `job_id` without a dot, F3), started with `--detached --auto-inject-guard --output <dir>`. The recorded argument list holds `--auto-inject-guard` exactly once, at the place just before the last argument, `argv[5:7]` is still the output argument and `argv[-1]` is the staged file. The same start without the option, with a `system.txt` that holds the guard sentence (F4), gives an argument list without the flag. The staged job file holds no key named `auto_inject_guard`.

Acceptance criteria:
- `./artifacts/t2-fail.log` holds the run of the new test before the change: it fails because the recorded argument list has no `--auto-inject-guard`.
- `./artifacts/t2-pass.log` holds the run of `uv run pytest tests/swarm/test_auto_inject_guard.py tests/swarm/test_tmux_detached.py` after the change, with every test passing.
- `_launch_detached_run` still has one caller, `run_cmd`, and that call passes the option's value.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1274

## Task 3: Make a relative target and prompt folder absolute before the job file is written

Depends on: Task 2

In the moved background branch of `run_cmd` (`src/superclaude/cli/swarm/commands.py`), before `_launch_detached_run` is called: when `target.path` is a non-empty string that is not an absolute path, replace it with the absolute path based on the caller's current folder; do the same for the top-level `custom_prompt_dir`. Absolute values, empty values and missing keys are left as they are. Only the background branch does this; a normal run keeps the path as given. The child still starts in the output folder. Source: section D2, design decision items 3 and 4; sub-issue item 3.

Write the tests first, with the tmux functions patched as in Task 1 and the caller's folder set with `monkeypatch.chdir(tmp_path)`.

- In `tests/swarm/test_tmux_detached.py`: a job from `_completion_spec` (line 263) started with `--detached --target "target with spaces.txt"` (the relative name of the file that helper writes) and an output folder. The staged file's `target.path` is the absolute path. Running the recorded argument list unchanged from the recorded folder with `_child_env` gives exit 0, `return-contract.yaml` says `status: success`, and `manifest.json` records the absolute target path.
- Same file: the same start with the absolute target path leaves `target.path` in the staged file equal to the given string.
- In `tests/swarm/test_auto_inject_guard.py`: the job of Task 2 with a relative `custom_prompt_dir` whose `system.txt` lacks the guard sentence, started with `--detached --auto-inject-guard`. The staged file's `custom_prompt_dir` is absolute, and running the recorded argument list from the recorded folder gives exit 0.

Acceptance criteria:
- `./artifacts/t3-fail.log` holds the run of the new tests before the change: the relative target test and the relative prompt folder test fail because the staged file holds the relative path and the replayed child cannot find it from the output folder; the absolute path test may already pass and the log says so.
- `./artifacts/t3-pass.log` holds the run of `uv run pytest tests/swarm/test_tmux_detached.py tests/swarm/test_auto_inject_guard.py tests/swarm/test_swarm_run_inputs.py` after the change, with every test passing.
- A normal run (no `--detached`) with a relative target still records the path as given: `tests/swarm/test_swarm_run_inputs.py` passes unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1616

## Phase 3: The parent refuses what the background job would refuse

## Task 4: Check the staged job in the parent before anything is written or launched

Depends on: Task 3

In `_launch_detached_run` (`src/superclaude/cli/swarm/commands.py` line 1274): after the four refusals that exist today (tmux missing, job id, session name, missing output folder value; lines 1283 to 1322) and before the output folder is created (line 1326), run the same first checks the background job would run, and write nothing. Source: section D2, design decision item 5; sub-issue item 4.

- Run `run_preflight` (`src/superclaude/cli/swarm/preflight.py` line 1656) with `auto_inject_guard=auto_inject_guard` and without an `output_dir` argument, so no job record is written. This one call holds the schema check (line 1729) and the first checks.
- Run it on a deep copy of the job dict, never on the dict that is staged, because `run_preflight` fills the prompt fields of the dict it is given from `custom_prompt_dir` (line 1725).
- In that copy set `output.dir` to the empty string. `emit_env_missing_contract` (`src/superclaude/cli/swarm/preflight.py` line 1000) writes `return-contract.yaml` into `job.output.dir` when no model is configured, and with an empty value it writes nothing. The schema accepts an empty `output.dir` (`src/superclaude/cli/swarm/schema.py` line 362).
- On `PreflightError`, print the refusals the way the normal path does (`_emit_preflight_failures`, as at lines 1885 to 1890) and exit with `EXIT_INVALID`. Nothing is created and `launch_detached` is not called.

Write the tests first, in `tests/swarm/test_tmux_detached.py`, with the tmux functions patched as in Task 1. Each refused case uses an output folder that does not exist yet and compares the list of every file and folder under `tmp_path` before and after the call.

- A job whose target has fewer than 50 non-whitespace bytes (rule `imm4.target_too_small`): exit 1, the rule name is printed, the launch function is not called, and the file list is unchanged.
- A job the schema refuses (an unknown top-level key): exit 1, not launched, file list unchanged.
- A job with `transport.kind` `openai_compat` and an empty `workers.models` list: exit 1, rule `inv007.env_missing` is printed, not launched, file list unchanged, and no `return-contract.yaml` anywhere under `tmp_path`. Missing server settings (the `T2*` variables) are still caught only by the background job (F1).
- A `custom` lens job that passes: the staged file's `prompt.system` and `prompt.user_template` equal the job file's values (the check did not write into the staged job).
- A passing `openai_compat` job with `T2ProxyKey` set to a marker string, `T2ProxyUrl` set and three model variables set: the staged file's text does not hold the marker string.

Acceptance criteria:
- `./artifacts/t4-fail.log` holds the run of the new tests before the change: the three refused cases fail because the parent exits 0, launches and writes the staged file; the two passing-job cases may already pass and the log says so.
- `./artifacts/t4-pass.log` holds the run of `uv run pytest tests/swarm/test_tmux_detached.py tests/swarm/test_tmux_fallback.py tests/swarm/test_auto_inject_guard.py tests/swarm/test_non_claude_caller.py tests/swarm/test_run_tui_integration.py` after the change, with every test passing or skipped for a missing tmux.
- Dependents keep working unchanged: `test_run_cmd_detached_exits_usage_when_tmux_missing` (`tests/swarm/test_tmux_fallback.py` line 166) still gets exit 2, because the tmux refusal stays first; `test_detached_parent_defers_completion_to_actual_child` (`tests/swarm/test_tmux_detached.py` line 453) still passes for every parameter set, and its staged file still equals what the parent resolved.
- A job refused by the parent leaves no file and no folder behind, including the output folder.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1274

## Phase 4: A new option cannot be dropped unnoticed

## Task 5: Add the test that classifies every option of `run_cmd`, and the pull request notes

Depends on: Task 4

In `tests/swarm/test_swarm_run_inputs.py`, add three written sets of parameter names and a small helper that returns the parameter names of a command that are in none of the sets or in more than one. Source: section D2, last row of the failing-first table; sub-issue last test row.

- Carried in the job file: `spec_path`, `stdin_mode`, `lens`, `target_path`, `output_dir`, `transport_kind`, `reviewers`, `target_line_cap`, `timeout_sec`, `label`. The child's `--output` argument is derived from the job's output folder, so `output_dir` is counted here and not as a child flag.
- Passed as a child flag: `auto_inject_guard`.
- Used by the parent only: `resume_job_id`, `force_relens`, `detached`, `tui`.

The test reads the names from `run_cmd.params` (`src/superclaude/cli/swarm/commands.py`, options declared at lines 1437 to 1615) and asserts that the helper returns nothing and that no written name is missing from `run_cmd.params`. A second test builds a throwaway Click command with one extra option and asserts that the helper names it, which shows that a new unclassified option fails the first test.

Also write `./artifacts/pr-notes.md` with the three sentences the pull request must carry: `--detached --reviewers 9` (out of range) is now refused before launch, where it was accepted and ignored; the job record of a background run now holds the absolute target path; a background job that is refused for a reason only it can see leaves no state file (stated limit of the source).

Acceptance criteria:
- `./artifacts/t5-pass.log` holds the run of `uv run pytest tests/swarm/test_swarm_run_inputs.py` with every test passing. There is no failing-first log for the classification test, because it describes the options as they are after Tasks 1 and 2; the second test is the proof that an unclassified option is caught.
- Every parameter of `run_cmd` is in exactly one of the three sets, and the sets name no parameter that does not exist.
- `./artifacts/pr-notes.md` exists and holds the three sentences.
- No file under `src/` changes in this task.
