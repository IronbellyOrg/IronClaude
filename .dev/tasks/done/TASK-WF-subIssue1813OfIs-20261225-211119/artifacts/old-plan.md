---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-subIssue1813OfIs-20261225-210640
version: "1"
priority: High
created_date: "2026-12-25"
---

# Swarm run: never call models when the results cannot be kept, and always leave a final state (sub-issue 1813)

Source: ./source.md
Goal: `superclaude swarm run` refuses a run before any model is called when its results could not be kept or finished (no output folder, a recipe or template that would fail later), and a run that is accepted but cannot reach its models ends with a result file, a final state and a completion file that say `failed`.

## Constraints

- Scope is deliverable D4 of the source only (findings C-0388, C-0462, C-0464). No change for any other deliverable, no new command option, and no change of an exit code other than the ones the source names (exit codes in general belong to deliverable D5).
- This plan replaces a first plan that failed its review. Reference 3 of the source lists that review's findings; each one is built into the task it belongs to and is named there by its id (B1 to B4, M1 to M10, N1, N2).
- Order: deliverables 01, 02 and 03 are merged, so nothing waits. This work may run beside deliverable 06 only.
- Line numbers in this plan were read at commit `34bcf5b39`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only.
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, a patched `dispatch_wave1`, or the real transport builder with the proxy variables unset or set to dummy values and the send step replaced (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. A case that passes today is its own test. The failing output and the passing output are saved under `./artifacts/`.
- "Pass" for a test file or a test command means no failure and only the skips the test files themselves declare (`tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` skip some cases on every machine).
- Moves first (rule R8): Task 1 and the first half of Task 3 are pure moves. After each, one run of `uv run pytest tests/swarm` is saved before behaviour changes.
- Apart from those runs, only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the transport call path changes) and `make lint` are the executor's gate before the single commit (rule R3).
- Lesson 1 of the last pull request: the code that builds the model pool has a first-run form (`run_cmd`) and a resume form (`_run_resume_branch`). Task 6 tests both with the real builder `_resolve_run_transport_factory`, not only with a replaced one.
- Lesson 2 of the last pull request: a generated record of more than 1000 lines is not committed. Task 10 lists each such file with its sha256 in `./artifacts/raw-records.md` and the list is checked before the commit.
- Old job records (rule R5): this work adds no field to the job record. `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. A record written before deliverable 03, whose rebuilt recipe is empty, still resumes (Task 5).
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4).
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6), one rule: under `docs/swarm` only the passages the sub-issue lists are corrected, each at its current line number and only when the code change makes it wrong (Task 9). A passage outside that list is never edited, also when the change makes it wrong; Task 10 names each such passage in `./artifacts/pr-notes.md` as a follow-up for the coordinator.
- Left alone on purpose and said so in `./artifacts/pr-notes.md`: after a crash or Ctrl-C the state stays `dispatching` (resume works from it); a resume refused before it starts keeps the earlier files; a failure while writing the result file still produces no completion file.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

## Phase 1: One ending for every run

## Task 1: Add `_finish_run` and use it for new and resumed runs (pure move)

In `src/superclaude/cli/swarm/commands.py` add `_finish_run(contract, output_dir, job_id, on_completion)`: it writes the `terminal` state with `_write_swarm_state` and then, when `on_completion.write_done_sentinel` is true, calls `emit_done_sentinel(contract.status, (output_dir / RESULT_CONTRACT_FILENAME).resolve())` (`src/superclaude/cli/swarm/reduce.py` line 383). Use it at the two endings that hold this code today: the new run (`run_cmd`, lines 2343 to 2365) and the resume (`_run_resume_branch`, lines 3157 to 3168). Source: section D4, design decision item 5; sub-issue item 5.

The new run has two cases the move must keep exactly: with no output folder nothing is written, and with a folder but no result (`result_contract is None`) the `terminal` state is written and no completion file. Task 2 and Task 4 later make both cases unreachable for an accepted run; this task only moves code. No test is added.

Acceptance criteria:
- `./artifacts/t1-move-swarm.log` holds one run of `uv run pytest tests/swarm` made after the move and before Task 2 starts, with no failure (rule R8).
- `emit_done_sentinel(` is called at one place in `commands.py` (inside `_finish_run`); `_emit_killed_done_sentinel` (line 4095) is not touched.
- `tests/swarm/test_done_sentinel.py` and `tests/swarm/test_commands_run.py` pass unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:1675

## Phase 2: A place for the results

## Task 2: Use the job file's output folder, and refuse a run that has none

Depends on: Task 1

In `run_cmd` (`src/superclaude/cli/swarm/commands.py`, definition at line 1675). Source: section D4, design decision items 1, 2 and 9; sub-issue items 1 and 2; finding C-0388.

- The folder is worked out once: the `--output` value, else `output.dir` of the job (today lines 1938 to 1941, the value `claim_output`). Move this above the background branch (line 1913). The job is already read at that point (`_resolve_input_mode`, line 1802) and the `--output` value is already copied into it (lines 1832 to 1833). A lens run (`--lens`) starts with an empty `output.dir` (line 977), so without `--output` it is refused too.
- One check, after the last option block (the `--label` block, lines 1900 to 1904) and before the background branch: when the folder is missing, not a string, or all blank, print one message that names both `--output` and `output.dir` and exit with `EXIT_USAGE` (2). The value is trimmed only for this test; a valid name keeps its spaces.
- Pass the worked-out folder to `run_preflight` as `output_dir` (line 1946 passes the flag alone today), so a job file with `output.dir` and no `--output` gets its job record, logs, state, result files and completion file.
- Finding M9: `--output` cannot name an existing file (the option refuses it, lines 1546 to 1549), but `output.dir` of a job file can, and the job record writer then fails while creating the folder (`src/superclaude/cli/swarm/preflight.py` line 1529). `run_cmd` catches `OSError` around the `run_preflight` call (lines 1943 to 1948), prints one message that names the folder and the error, and exits with `EXIT_INVALID` (1). No Python error trace reaches the user.
- In `src/superclaude/cli/swarm/preflight.py`, `emit_env_missing_contract` (line 1075): replace the strip of `job.output.dir` by a blank test, so the folder name is used unchanged.
- `_launch_detached_run` (line 1304) keeps its own folder message (lines 1346 to 1357) as a second line of defence; the new check runs first for a background run, so nothing is staged and no session is started.

Write the tests first, in `tests/swarm/test_swarm_run_inputs.py`.

- A job-file run and a stdin run (`--stdin`) that name `output.dir` and pass no `--output`, stub transport: `manifest.json`, the state file, the per-worker files, `return-contract.yaml` and `done.json` are in that folder. Fails today (nothing is written).
- No folder at all, and an all-blank `output.dir` (`"   "`): exit 2, the message names `--output` and `output.dir`, `dispatch_wave1` is not called. Parametrized over `stub` and `openai_compat`, and over a normal run and a background run. The background cases replace the tmux launcher `launch_detached`, the way `_patch_launch` in `tests/swarm/test_tmux_detached.py` (lines 517 to 529) does, and not the command's own `_launch_detached_run` (finding N1); the replaced launcher must not be called. The normal-run cases and the background case with an all-blank folder fail today (the background message at line 1350 tests only for an empty value). The background case with no folder at all passes today (exit 2 from that message): it is its own test case and is named as passing in the fail log.
- A folder name with a space at its start and end, given in `output.dir` with no `--output`: the files are written in the folder of exactly that name. Fails today (nothing is written).
- Finding M9: `output.dir` names an existing file, no `--output`, stub transport: exit 1, the message names that path, the output holds no `Traceback`, `dispatch_wave1` is not called and the file is unchanged. Fails today in a different way (the run dispatches and writes nothing); the fail log says so.

Existing pin that changes (rule R4): the `no-output` case of `test_completion_not_fabricated_without_terminal_reduction` (`tests/swarm/test_commands_run.py` line 1039). Its job file names a folder; the case must also empty `output.dir` and then expects exit 2 and no `done.json`.

Acceptance criteria:
- The new tests fail before the change (`./artifacts/t2-fail.log`) and pass after it (`./artifacts/t2-pass.log`), together with `tests/swarm/test_swarm_run_inputs.py`, `tests/swarm/test_commands_run.py` and `tests/swarm/test_tmux_detached.py`.
- Every other test that runs `swarm run` without any folder and expected a dispatch is listed in `./artifacts/pr-notes.md` with its change; none is deleted.
- The `--resume` path (which requires `--output` already) is unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1675

## Phase 3: Checks before any model is called

## Task 3: One shared file-name helper, and the file-name template check

Depends on: Task 2

First a pure move. The template half of `discover_succeeded_slots` (`src/superclaude/cli/swarm/commands.py`, lines 2469 to 2522: it parses the template, allows only the fields `lens`, `index` and `model_slug`, renders one name per worker with the sample model name `slot`, confines it to the folder and builds one pattern per worker) moves into a helper in `src/superclaude/cli/swarm/preflight.py`. `discover_succeeded_slots` calls the helper and keeps its signature, its `ValueError` texts and its two-argument form. Its one production caller (`_run_resume_branch`, line 2811) and its test callers (`tests/swarm/test_crash_recovery_e2e.py`, `tests/swarm/test_resume_crash_recovery.py`, `tests/swarm/test_raw_retention.py`) are not edited. The helper does only what the moved code does today, so resume reads the same files as before. Save one run of `uv run pytest tests/swarm` after the move.

Then the check: a second function in `preflight.py` that calls the helper and adds two tests the moved code does not make. It returns a failure under a new rule name `RULE_FILENAME_TEMPLATE` (value `output.filename_template`, path `output.filename_template`) when one of these holds:

- the helper raises (no `index` field; a field other than the three; a name outside the folder);
- two workers get the same name;
- a worker's name fits another worker's pattern, or fits the pattern of the standard template `{lens}-{index:02d}-{model_slug}.md` under another worker number. For this test each worker's name is rendered with the sample model name `slot` and also with one sample model name per other worker that starts with that worker's two-digit number and a hyphen (for example `01-x`), because resume is ambiguous exactly for such model names (`commands.py` lines 2547 to 2548). Finding M10.

Two rules for the call, both from the review:

- Finding B3: the check renders with `job.output.lens_name` exactly as the job holds it, an empty string included, and never falls back to the lens. That is the value the run itself uses for worker file names (`commands.py` line 2244; a `--lens` job always sets it, line 979; nothing fills it in for a job file). With the template `{lens}/{index:02d}-{model_slug}.md` and an empty lens name the name starts with `/`, leaves the folder and is refused here, instead of failing at the folder guard (`commands.py` lines 1145 to 1149) after the models answered.
- Finding M7: `run_preflight` (`preflight.py`, line 1662) calls the check after the worker count has been lowered to the number of usable models (lines 1923 to 1932), directly before the `if failures:` test (line 1945), and renders for the lowered count.

The check works without an output folder too (the background parent checks a copy with an empty `output.dir`, `commands.py` line 1368): the names are then confined to a placeholder folder. The failure joins the `failures` list, so it is reported with the other rules, no job record is written and the exit code is 1. Source: section D4, design decision item 3, third bullet; sub-issue item 3; finding C-0462.

Write the tests first, in `tests/swarm/test_preflight.py`.

- File-name templates with no index, an unknown field, a `../` prefix, `{index!s:.0}` (every worker gets the same name) and `{lens}-{model_slug}-{index:02d}.md` (with a model name such as `01-x` the name of worker 0 fits the standard pattern of worker 1) are each refused under `output.filename_template`. These fail today: no such rule.
- The default template and one nested template (`runs/{lens}-{index:02d}-{model_slug}.md`) are accepted, with a lens name and with an empty lens name. These pass today, are their own test and are named as passing in the fail log.
- Finding M7: a job that asks for more workers than usable models, under the `warn` policy, with a template that is refused only for the higher count, is accepted (the test builds such a case from the same-name rule, or the implementer shows with one assertion that the check received the lowered count).
- Add `RULE_FILENAME_TEMPLATE` to the expected set of `test_public_surface` (an existing pin that grows, rule R4).

One test through `run_cmd` (file `tests/swarm/test_swarm_run_inputs.py`), finding B3: a job file with `"lens_name": ""` (the key is required by the job schema, `src/superclaude/cli/swarm/schema.py` lines 354 to 360) and the template `{lens}/{index:02d}-{model_slug}.md`, stub transport: exit 1, the error names `output.filename_template`, `dispatch_wave1` is not called and no `manifest.json` is written. Fails today (the run dispatches).

Acceptance criteria:
- `./artifacts/t3-move-swarm.log` holds the run after the move with no failure; `./artifacts/t3-fail.log` and `./artifacts/t3-pass.log` hold the new tests before and after the check.
- `discover_succeeded_slots` and the new check call the same helper (one definition of the allowed fields), and `discover_succeeded_slots` accepts every template it accepted before the move (`tests/swarm/test_crash_recovery_e2e.py`, `tests/swarm/test_resume_crash_recovery.py` and `tests/swarm/test_raw_retention.py` pass unchanged).
- Every bundled lens still starts: `tests/swarm/test_bundled_lenses.py`, `tests/swarm/test_validate_all_lenses.py` and `tests/swarm/test_per_lens_templates.py` pass unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1662

## Task 4: Check the recipe and the next-command template in the first checks

Depends on: Task 3

In `run_preflight`, Phase 3, next to the existing guards (after the close-marker rule, lines 1842 to 1859), add two more failures to the same `failures` list. Source: section D4, design decision item 3, first two bullets; sub-issue item 3.

- Recipe, rule name `RULE_RECIPE` (value `normalization.recipe`): an empty `job.normalization.recipe` is refused; the name `custom` is refused (it is registered but always raises, `src/superclaude/cli/swarm/recipes/custom.py` line 301); any other name is passed to `_resolve_recipe` (`src/superclaude/cli/swarm/normalize.py` line 236), the same call `normalize_wave2` makes (line 537), and a `KeyError` or `TypeError` is a refusal. The message names the field and the registered recipe names. A name of the `custom-py` form gets no special path: it goes through the same lookup and is refused (finding N2).
- Next-command template, rule name `RULE_NEXT_COMMAND_TEMPLATE` (value `recommended_next_command_template`): render `job.recommended_next_command_template` with `_render_recommended_next_command` (`src/superclaude/cli/swarm/reduce.py` line 448) and the job's substitutions, twice: once with the "no files" values `run_cmd` uses (`<no-bare-files>` for `suspect_files`) and once with long sample values for `suspect_files` and `compare_files`. Any exception is a refusal. An empty template passes.

Put each check in its own small function in `preflight.py` (each takes the job and returns a list of failures), because Task 5 calls them separately on resume.

Write the tests first, in `tests/swarm/test_preflight.py`: an unknown recipe, the recipe `custom`, an empty recipe, a `custom-py` style name and a next-command template with an unbalanced brace are each refused under their own rule name; one job with three faults (a bad recipe, a bad next-command template and a bad file-name template) raises one `PreflightError` that holds all three. Add the two rule names to the expected set of `test_public_surface`.

Existing pins that change (rule R4), each named in `./artifacts/pr-notes.md`:
- `tests/swarm/test_custom_prompt_dir.py` lines 76 and 371 send the unregistered recipe `custom-v1` through `run_preflight`: give those fixtures a registered recipe.
- The `no-recipe` case of `test_completion_not_fabricated_without_terminal_reduction` (`tests/swarm/test_commands_run.py` line 1039) expects exit 0 and now gets exit 1 with the recipe rule; still no `done.json`.
- Any other test that starts a new job with an empty or unregistered recipe: found by running `tests/swarm` after the change; each gets a registered recipe unless the test is about the recipe itself.

Acceptance criteria:
- `./artifacts/t4-fail.log` and `./artifacts/t4-pass.log` hold the new tests before and after the change.
- For each bad recipe or template: exit 1 through `run_cmd`, the message names the field, `dispatch_wave1` is not called, no `manifest.json` is written.
- The background parent's check (`_launch_detached_run`, line 1370) refuses the same jobs before anything is staged (one test in `tests/swarm/test_tmux_detached.py`), because it calls `run_preflight`.
- Every bundled lens still starts: `tests/swarm/test_bundled_lenses.py`, `tests/swarm/test_validate_all_lenses.py` and `tests/swarm/test_per_lens_templates.py` pass unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1662

## Task 5: Run the checks on resume, before the old completion file is removed

Depends on: Task 4

In `_run_resume_branch` (`src/superclaude/cli/swarm/commands.py`, line 2650): after the job is rebuilt by `resume_mode` (the `ResumeDelimitersError` refusal is at lines 2778 to 2781) and the workers still to be sent are known (`remaining_indices`, lines 2823 to 2825), and before the old completion file is removed (`(output_path / DONE_SENTINEL_FILENAME).unlink()`, line 2987), call the two functions of Task 4 on the rebuilt job, under these rules (finding B4):

- The next-command check runs on every resume.
- The recipe check runs only when at least one worker remains to be sent and the rebuilt recipe (`recipe_name`, line 2807) is not empty. That is the same condition under which resume uses the recipe today (line 3029: `if redispatched and recipe_name`). A record written before deliverable 03 saved no recipe, and for a `custom` lens its rebuilt recipe is empty (`preflight.py` lines 2191 to 2192); such a record resumes as today (rule R5). A resume with nothing to send does not use the recipe and is not refused for it.

A failure prints the same rule block as a first run and exits with `EXIT_INVALID` (1). This holds with and without `--force-relens` (with it, the recipe and the template come from the live lens). Nothing is written before the refusal. Source: section D4, design decision item 4; sub-issue item 4. The two limits on the recipe check narrow item 4 of the sub-issue text; Task 10 says so in the pull request notes.

Write the tests first, in `tests/swarm/test_resume_context.py`.

- Refused: a job record whose saved recipe is changed to an unregistered name, and one whose saved next-command template has an unbalanced brace, each resumed with and without `--force-relens` where the fault survives the flag (with `--force-relens` the live lens supplies both values, so the fault is injected through a replaced lens resolver). Each record comes from a finished practice run, so the folder holds an older `done.json`; one worker's files are then removed, so the resume has work to do and reaches the line that removes `done.json`. Each is refused with exit 1, the rule name is in the error text, and every earlier file in the folder, the old `done.json` included, is byte for byte unchanged. These fail today because the old `done.json` is removed before the bad recipe or template is noticed.
- Still resumes, older record: a record whose rebuilt recipe is empty (the saved recipe fields removed, as in a record from before deliverable 03), one worker's files removed: the resume is not refused by the recipe rule and ends as it does today. Passes today; its own test, named as passing in the fail log.
- Still resumes, nothing to send: a finished record with an unregistered saved recipe and no worker to send: the resume rebuilds the result and exits 0. Passes today; its own test, named as passing in the fail log.

Existing pin that changes (rule R4), finding M1: `tests/swarm/test_force_relens.py` line 88 sets `MUTATED_RECIPE` to `verdict-only-v1`, a name that is not registered (the registered name is `verdict_only_v1`, `src/superclaude/cli/swarm/recipes/__init__.py` lines 183 to 190). The test at line 383 (`test_cli_resume_force_relens_uses_live_lens`) sends every worker again with that recipe and expects exit 0, so it would now be refused. Change the constant to `verdict_only_v1`; the test's own assertions (lines 442 and 449) compare with the constant and stay as they are. The test at line 513 has nothing to send and passes with either value. Named in `./artifacts/pr-notes.md`.

Acceptance criteria:
- `./artifacts/t5-fail.log` and `./artifacts/t5-pass.log` hold the new tests before and after the change.
- `tests/swarm/test_resume_context.py`, `tests/swarm/test_force_relens.py` and `tests/swarm/test_resume_crash_recovery.py` pass; the only edit in `tests/swarm/test_force_relens.py` is the constant at line 88.
- A resume of a record with a valid recipe and template is unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:2650

## Phase 4: A final state when the models cannot be reached

## Task 6: A new run whose transport cannot be built ends with a failed result, a final state and a completion file

Depends on: Task 5

In `run_cmd`, the `except (TransportEnvError, ModelPoolTooSmallError)` block (`src/superclaude/cli/swarm/commands.py`, lines 2037 to 2048): keep the message, then, instead of exiting with nothing written, end the run through a new helper and exit with `EXIT_INVALID` (1). Source: section D4, design decision item 6; sub-issue item 6; finding C-0464.

The helper (one function in `commands.py`, used again by Task 7) takes plain values: the number of requested workers, merge mode, status rule, output folder, job id, lens, lens source, caller, target, caller metadata, the completion switch, the list of files of this run to name in the result, and an optional mapping of extra top-level keys for the result file. It does this:

- It builds one `WorkerResult` per requested worker with `status="proxy_error"`, `attempts=0` and `index` set to the worker's number, from 0 to the count minus 1 (finding M3; the field defaults to 0, `src/superclaude/cli/swarm/models.py` line 1117).
- It calls `reduce_wave3` (`src/superclaude/cli/swarm/reduce.py` line 536) with those records, the other arguments of the normal call (lines 2326 to 2341 of `commands.py`), an empty next-command template, and the `artifacts` argument built from the file list it was given (finding M5). Without that argument the result builder names every job record, state file and log file that exists in the folder (`reduce.py` lines 646 to 660), an older job's files included.
- It writes the extra keys, when given, into the result file with the existing atomic writer.
- It calls `_finish_run`.

For this task the caller passes the count from `preflight_result.manifest.preflight.workers_requested` and, as the file list, the job record and the state file, which this run has written by then (the first state write is at line 1992), and no log file.

Finding B1: the job object that holds the merge mode, the status rule and the completion switch is built after the transport today, by `inline_job = _from_dict(JobSpec, spec_dict)` (line 2068), and `_from_dict` is imported inside `run_cmd` directly above it (line 2066) and nowhere at the top of the file (lines 54 to 61). Both lines, the import and the assignment, move together above the transport build (line 2023). The assignment only reads the job the first checks accepted.

No worker file is written and `dispatch_wave1` is not called. The resume form stays a refusal that writes nothing (source, design decision item 10): `_run_resume_branch`, the `except` block at lines 2917 to 2929, is not changed.

Write the tests first.

- `tests/swarm/test_done_sentinel.py`, builder replaced by one that raises `TransportEnvError`: `return-contract.yaml`, the state file with `terminal` and `done.json` exist; the result says `failed`; it holds one `proxy_error` record with 0 attempts per requested worker, the records are numbered 0 to the count minus 1, and its counts match; the suggested next command is an empty string; `dispatch_wave1` was not called. With `runtime.on_completion.write_done_sentinel` false, the result file and the state exist and `done.json` does not.
- Same file, first-run form with the real builder: a job for `openai_compat` that names real models in `workers.models` (so the first checks, which do not read the proxy variables, accept it), run with the proxy variables unset (`T2ProxyUrl`, `T2ProxyKey` removed from the environment). The error text holds `cannot construct` (the refusal comes from the transport builder, not from the first checks); the same three files exist; `swarm status` on the folder prints `terminal_status=failed`; `done.json` points to a result file that exists. Fails today (no file is written). This test also proves finding B1: it runs the real `run_cmd` through the moved lines.
- Same file, reused folder (finding M5): the folder already holds an older job's `execution-log.jsonl` and `execution-log.md` with a marker text; after the failed start the new result file does not name either log file.
- `tests/swarm/test_resume_crash_recovery.py`, resume form with the real builder: the record comes from a first run for `openai_compat` with real model names, dummy proxy variables and a replaced send step; one worker's files are removed so the resume must build the transport; the proxy variables are then unset. The resume is refused with exit 1, the error text holds `cannot construct`, and every earlier file is byte for byte unchanged. The source says this passes today; it is its own test, is named as passing in the fail log and must keep passing.

Existing pins that change (rule R4), each named in `./artifacts/pr-notes.md`:
- The `transport` case of `test_completion_not_fabricated_without_terminal_reduction` (`tests/swarm/test_commands_run.py` line 1039) now expects exit 1 and a `done.json` that says `failed` and points to an existing result file.
- Finding M2: `tests/swarm/test_tmux_detached.py` lines 789 to 808 run a background child with no proxy settings and assert at line 808 that no `done.json` exists. The child now ends through the helper, so the assertion becomes: `done.json` exists, says `failed` and points to an existing result file.
- `tests/swarm/test_e2e_user_guide.py` (the refusal that leaves nothing, near line 694 in the source's reading) is checked and changed the same way if it pins the old behaviour.

Acceptance criteria:
- `./artifacts/t6-fail.log` and `./artifacts/t6-pass.log` hold the new tests before and after the change; the resume test's output is in `./artifacts/t6-resume-today.log`.
- `tests/swarm/test_done_sentinel.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` pass, and `uv run pytest tests/cli/reflect` passes (the transport builder's callers).
- No key value and no proxy address appears in the result file, the state file or `done.json` (one assertion with a marker value in the environment for the `ModelPoolTooSmallError` case).
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1675

## Task 7: The empty model list ends the same way

Depends on: Task 6

Today an empty model list is refused by the first checks (`check_empty_pool`, rule `inv007.env_missing`), and `emit_env_missing_contract` (`src/superclaude/cli/swarm/preflight.py` line 1006) writes a result file by hand with `workers_failed: 0`, no final state and no completion file. Change: in `run_cmd`, the `except PreflightError` block (lines 1949 to 1954) ends the run through the helper of Task 6 when all of these hold: the empty-pool rule is the only failed rule in the error (finding M8), and the output folder could be created (`err.env_missing_contract_path` is set). The run then has one `proxy_error` record with 0 attempts per requested worker (`workers.count` of the job), a result with status `failed` whose counts say so, the `terminal` state, and `done.json` when the job allows it. The exit code stays 1 and the rule block on stderr stays. Source: section D4, design decision item 7; sub-issue item 6, last sentence.

When the error holds the empty-pool rule together with any other rule (for example a bad recipe), the run stays a plain refusal as today: the hand-written file, no state file, no `done.json` (finding M8; `preflight.py` line 1952 writes that file whenever the empty-pool rule is among the failures, and this is not changed).

The result file keeps the two keys other code and documents read today, `reason: env-missing` and `preflight_failures` (read by `tests/swarm/test_inv007_empty_pool.py`, `tests/swarm/test_inv_suite.py`, `tests/swarm/test_e2e_user_guide.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_preflight.py`, `tests/swarm/test_imm6_atomic_write.py`, `tests/swarm/test_output_confinement.py` and `src/superclaude/skills/sc-bare-review/SKILL.md`). How the values reach `run_cmd`: the `except` block has no first-check result, so `PreflightError` (`preflight.py` line 228) gains one optional attribute that holds the checked job (`JobSpec`), set by `run_preflight` only where it sets `env_missing_contract_path`. `run_cmd` builds the helper's plain values from that job the way the hand-written file does today (`preflight.py` lines 1100 to 1125: job id, caller, lens, lens source, target with an empty checksum) and passes `reason` and `preflight_failures` as the extra keys; the helper writes them before `_finish_run`, so the completion file never points to a file without them.

Two more rules for this ending, from the review:

- Finding M5: the first checks raise this refusal (`preflight.py` lines 1945 to 1958) before the job record is written (lines 2012 to 2014), and no log file is written. The file list given to the helper therefore names the state file only, which `_finish_run` writes directly after; it names no job record and no log file, so an older job's files in a reused folder are not named.
- Finding M4: this ending is an accepted ending in the sense of Task 8. Before it writes the result file, the `except` block removes an older `done.json` in the folder (a missing file is fine).

`emit_env_missing_contract` itself is not changed apart from Task 2's blank test, so a call of `run_preflight` outside `run_cmd` (the background parent's check with an empty folder, direct test calls) behaves as today; in `run_cmd` the helper's file replaces the hand-written one.

Write the tests first, in `tests/swarm/test_inv007_empty_pool.py` (implementer's choice in the source), each through `run_cmd` with an empty model list and an output folder.

- The result file says `failed`, counts one failed worker per requested worker, numbers the records from 0, holds `reason: env-missing` and `preflight_failures`; the state file says `terminal`; `done.json` exists and points to the result file; `dispatch_wave1` was not called. Fails today.
- Finding M4, in a folder that holds an older `done.json` with a marker text: with the completion file switched off no `done.json` remains; with it switched on the new `done.json` says `failed` and does not hold the marker. Both fail today (the older file stays).
- Finding M5, in a folder that holds an older job's `manifest.json` and `execution-log.jsonl` with a marker text: the new result file names neither. Its `artifacts.state_path` names this run's state file (Review 2 finding F1). That assertion fails first, because the path is empty today; the two older files are not named today either, and the fail log says so.
- Finding M8, an empty model list together with an unregistered recipe, in two cases (Review 2 finding F2). Both: exit 1, both rule names in the error, the hand-written result file as today, no state file. In an unused folder there is no `done.json`; in a folder that holds an older `done.json` with a marker text, that file is unchanged byte for byte. The state-file and `done.json` checks pass today; the test as a whole depends on Task 4 and is named so in the fail log.

An existing assertion on `workers_failed == 0` for this file, if one exists, is an old pin and is named in `./artifacts/pr-notes.md` (rule R4).

Acceptance criteria:
- `./artifacts/t7-fail.log` and `./artifacts/t7-pass.log` hold the new tests before and after the change.
- The seven test files named above pass; each changed assertion is listed in `./artifacts/pr-notes.md`.
- Any other first-check refusal (for example a target that is too small) still leaves no state file and no `done.json`: the `preflight` case of `test_completion_not_fabricated_without_terminal_reduction` passes unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1675

## Task 8: An accepted new run removes an older completion file

Depends on: Task 7

In `run_cmd`, directly after the first checks have accepted the job (after the `except PreflightError` block, line 1954) and before the first state write (line 1992) and the transport build (line 2023): remove an existing `done.json` in the output folder, the way resume does (lines 2986 to 2995: a missing file is fine, any other `OSError` is a refusal with exit 1 before any state is written; the new job record is already written by then, and the notes say so). The failed-start path of Task 6 runs after this point, so its new `done.json` replaces the old one, and with the completion file switched off no older `done.json` stays beside a failed result. The empty-model-list ending removes the older file itself (Task 7). A run refused by the first checks, by the folder check or by the active-run claim leaves the older file as it was. Source: section D4, design decision item 8; sub-issue item 7.

Write the tests first (implementer's choice of file; `tests/swarm/test_done_sentinel.py` fits): in a folder that holds an older `done.json` with a marker text, an accepted stub run has no older `done.json` at the moment `dispatch_wave1` is called (the replaced dispatch function reads the folder) and ends with a new one (fails today: the older file is still there during dispatch); a failed start with the completion file switched off leaves no `done.json` at all (fails today); a run refused by the first checks (a target that is too small) leaves the older file byte for byte unchanged (passes today; its own test, named as passing in the fail log).

Existing pin that changes (rule R4), finding M2: `tests/swarm/test_resume_crash_recovery.py`, the test at lines 1290 to 1320. Its replaced dispatch records at line 1298 whether `done.json` exists during dispatch, and for the mode `fresh` line 1319 requires that the older file is still there. After this task no mode has an older `done.json` during dispatch: the assertion for `fresh` becomes the same as for the resume modes. Named in `./artifacts/pr-notes.md`.

Acceptance criteria:
- `./artifacts/t8-fail.log` and `./artifacts/t8-pass.log` hold the new tests before and after the change.
- `tests/swarm/test_done_sentinel.py`, `tests/swarm/test_commands_run.py`, `tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1675

## Phase 5: Documents and records

## Task 9: Correct the listed document passages this change makes wrong

Depends on: Task 8

Each passage is read before it is edited, and only a sentence the code change makes wrong is changed (rule R6 and the document rule under Constraints). The sub-issue's list, with where each passage is at commit `34bcf5b39` (finding B2):

- `docs/swarm/command-reference.md`: the passage "When `--output` is set and the spec names a normalization recipe" (listed 23 to 26, the sentence starts at line 22), line 45 (the `--output` row: "without it, a spec-file run dispatches but writes nothing"), line 68 (the exit code 1 row) and the passage on when no completion file is produced (listed 273 to 276, today lines 272 to 277).
- `docs/swarm/user-guide.md`: the sentence "A spec-file run without `--output` dispatches but writes nothing to disk" (listed 188, today lines 186 to 188). The listed 532 is today's table row 537, the row that begins "`run` exits 0 but no files on disk": it is found by that text and corrected. The listed 535 is today's row 540, the row that begins "No `done.json` after a run": it is found by that text, compared with the new behaviour and edited only if it is then false. Today's rows 532 to 536 are not the listed ones and are not touched.
- `docs/swarm/README.md` lines 147 and 148 ("The `--output` flag is what wires these artifacts").
- `docs/swarm/operator-runbook.md` lines 71 and 72 ("without it, a spec-file run dispatches but writes nothing").

The corrected sentences say: the folder comes from `--output` or from `output.dir`; a run with neither is refused with exit 2; a bad recipe, file-name template or next-command template is refused by the first checks with exit 1; a run that cannot build its transport, or whose only first-check failure is an empty model list, ends with a failed result file, the final state and the completion file. A listed passage the change does not make wrong is left alone and named in `./artifacts/pr-notes.md`.

No other passage under `docs/swarm` is edited. The ones known to become wrong are named for Task 10, not changed here: `docs/swarm/README.md` lines 132 to 136, `docs/swarm/user-guide.md` lines 350 to 353, `docs/swarm/observability-procedure.md` lines 163 to 182 and `docs/swarm/oq-resolutions.md` lines 121 to 123.

Acceptance criteria:
- `git diff --stat -- docs/swarm` shows no file other than the four above, and every changed line belongs to a passage of the list above; there is no other change under `docs/swarm`.
- `./artifacts/pr-notes.md` says for each listed passage whether it was corrected or left alone, with the reason for each one left alone.
- The tests that read these documents (`tests/swarm/test_e2e_user_guide.py` and any test under `tests/` that greps `docs/swarm`) pass.
- Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:1675

## Task 10: Write the pull request notes and the list of large generated records

Depends on: Task 9

Write `./artifacts/pr-notes.md` with these parts:

- What changed, in plain words.
- The behaviours that now refuse a run that used to start (no folder on any transport; empty recipe; recipe `custom`; a `custom-py` style recipe name, which goes through the ordinary lookup, finding N2; the refused file-name templates; an `output.dir` that names a file), each with its message.
- Every existing test that was changed and why (rule R4), among them the three cases of `test_completion_not_fabricated_without_terminal_reduction`, the two fixtures of `tests/swarm/test_custom_prompt_dir.py`, the constant in `tests/swarm/test_force_relens.py`, `tests/swarm/test_tmux_detached.py` line 808 and the `fresh` mode in `tests/swarm/test_resume_crash_recovery.py`.
- Where this work is narrower than the sub-issue text (finding B4): on resume the recipe is checked only when a worker remains to be sent and the rebuilt recipe is not empty, so that older job records still resume (rule R5); and the empty-model-list ending applies only when that is the only first-check failure (finding M8).
- The document passages corrected, the listed ones left alone, and, as follow-ups for the coordinator, each unlisted passage the change makes wrong and what is wrong in it (finding B2): `docs/swarm/README.md` lines 132 to 136, `docs/swarm/user-guide.md` lines 350 to 353, `docs/swarm/observability-procedure.md` lines 163 to 182, `docs/swarm/oq-resolutions.md` lines 121 to 123, and any other one found while building.
- The limits of a reused output folder (finding M6), as notes with no behaviour change: a failed start replaces the older job's result file, because the folder claim blocks only simultaneous use and is released at exit (`commands.py` lines 116 to 120); a later resume there can count the older job's worker files as finished when that job used the same lens name and file-name layout (`commands.py` lines 2525 to 2597); a background run returns before its child removes the older `done.json`, so a caller that waits for `done.json` the way `docs/swarm/monitoring-patterns.md` lines 68 to 70 and 80 to 82 describe sees the older file at once. `docs/swarm/README.md` line 129 advises a fresh folder per job.
- The limits left on purpose (the `dispatching` state after a crash or Ctrl-C, a refused resume keeps earlier files, no completion file when the result file cannot be written).
- Read, not run (finding N2): an empty `--output` value may arrive as `.` (`commands.py` lines 1548 and 1833). A possible difference between the lens name a first run and a resume use for an older record is a follow-up note only.
- Any other behaviour the sub-issue text does not name, in its own section.

Write `./artifacts/raw-records.md`: one line per file under this package that has more than 1000 lines, with its line count and sha256; such a file is kept out of the commit. When there is none, the file says so and gives the command that was used to count.

Acceptance criteria:
- `./artifacts/pr-notes.md` holds every part listed above; each changed test is named with its file, and each follow-up document passage with its file and lines.
- `./artifacts/raw-records.md` exists and every file it lists is absent from `git diff --cached --name-only`.
- Start state: none, launch path unchanged: src/superclaude/cli/swarm/commands.py:1675
