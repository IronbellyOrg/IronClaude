---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-subIssue1812OfIs-20261225-141143
version: "1"
priority: Medium
created_date: "2026-12-25"
---

# Swarm run: use the settings a job file gives, and keep them after a resume (sub-issue 1812)

Source: ./source.md
Goal: the settings a job file gives to `superclaude swarm run` (merge mode, status rule, recipe, schema version, salvage switch, the two proxy variable names and the model list) take effect on the first run and are still in effect after `--resume`, while a job record written before this change resumes exactly as it does today.

## Constraints

- Scope is deliverable D3 of the source only (findings C-0389, C-0463, C-0465). No change for any other deliverable and no new command option.
- Order (the source's "Needs first" and "Parallel" lines): deliverables 01 and 02 are already in the tree (the job record field `accepted_delimiters` at `src/superclaude/cli/swarm/models.py` line 1460, and the moved background branch in `src/superclaude/cli/swarm/commands.py`), so nothing waits on them. This work may run beside deliverable 06 only, because it shares `commands.py` and `preflight.py` with the other deliverables.
- Size: the tasks below add up to about 6 hours, under the source's 8 hour limit, so the plan is not split before the variable names and model list part (Tasks 5 to 7).
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport` or a patched dispatch or builder function (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. Every case marked "passes today" is written as its own test, so that it does not hide inside a test that fails. The failing output and the passing output are saved under `./artifacts/`.
- Move first (rule R8 of the source): Task 1 is a pure move, followed by one run of `uv run pytest tests/swarm` whose output is saved, before any later task changes behaviour.
- Apart from that one run, run only the test files a task names while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` and `make lint` are the executor's gate before the single commit (rule R3 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`), so that no live test sends a request (F1).
- Old job records (rule R5 of the source): every new field of the job record is optional with default `None`, and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. In this plan an old record is one that holds `accepted_workers` and lacks the seven new fields; a record without `accepted_workers` is already refused on a partial resume (`test_partial_provider_resume_refuses_unrecoverable_inputs`, `tests/swarm/test_resume_context.py` line 606) and that stays.
- The job record holds names of environment variables, never their values. No secret value may reach `manifest.json` or `return-contract.yaml`. Because a job file can now name the variables, Task 5 also makes the transport save a network error by its class name only, so that an error text cannot carry a variable's value into a saved file (finding F5 of the plan review, in the source's regeneration section). This change and the name-shape refusal of Task 5 (finding F3) are the two code changes in this plan that the sub-issue text does not name.
- The reflect command is unchanged: `src/superclaude/cli/reflect/ensemble.py` is not edited, and its calls (`_resolve_run_transport_factory` at line 177 without model names in production, `read_env_for_pool` at line 267 without `pool_models`) behave as before.
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4 of the source). `test_reviewers_does_not_inflate_spec_file_pool` (`tests/swarm/test_e2e_user_guide.py` line 569) must keep passing unchanged.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source).
- Under `docs/swarm` only the two lines Task 8 names are corrected (rule R6 of the source).
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

## Phase 1: One build of the resumed job

## Task 1: Build the resumed job once in `resume_mode` (pure move)

In `src/superclaude/cli/swarm/preflight.py`, function `resume_mode` (definition at line 1956): the function ends with two `JobSpec(...)` builds, one inside `if force_relens:` (lines 2083 to 2107) and one for the ordinary resume (lines 2109 to 2136). Replace them with one build. Before it, set four local values that are the only ones that differ between the two paths. Source: section D3, design decision item 1; sub-issue item 1.

- Lens name: the live lens name with `force_relens`, else `snapshot.name`.
- Prompt: with `force_relens` a `PromptSpec` from the live lens's `system_prompt_fragment` and `user_template`; else a copy of `manifest.accepted_prompt` when it is not `None`, else a `PromptSpec` from the snapshot.
- Recipe: the live lens's `recipe_name` with `force_relens`, else `snapshot.recipe_name`.
- Recommended next command template: the live lens's with `force_relens`; else the manifest's when it is not `None`, else the snapshot's.

Everything else (job id, caller, target, substitutions, workers, `TransportSpec(kind=manifest.preflight.transport_kind)`, `recipe_args`, `OnParseError(retain_raw=manifest.retain_raw)`, output) is written once. `resolve_lens(snapshot.name)` is still called only with `force_relens`, so its `KeyError` for an unregistered lens is unchanged. No behaviour changes in this task and no test is added.

Acceptance criteria:
- `./artifacts/t1-move-swarm.log` holds one run of `uv run pytest tests/swarm` made after the move and before Task 2 starts, with no failure (rule R8).
- `resume_mode` holds exactly one `JobSpec(` build.
- The tests that call `resume_mode` pass unchanged: `tests/swarm/test_force_relens.py`, `tests/swarm/test_resume_uses_manifest_lens.py`, `tests/swarm/test_manifest_durable.py`, `tests/swarm/test_raw_retention.py`, `tests/swarm/test_resume_context.py`, `tests/swarm/test_resume_crash_recovery.py` and `test_inv001_resume_mode_rehydrates_from_manifest` in `tests/swarm/test_inv_suite.py`.
- The one production caller, `_run_resume_branch` (`src/superclaude/cli/swarm/commands.py`, call at line 2729), is not edited.
- Start state: none, launch path unchanged: src/superclaude/cli/swarm/preflight.py:1956

## Phase 2: Settings are saved in the job record and restored on resume

## Task 2: Add seven optional fields to the job record and fill them in the first checks

Depends on: Task 1

In `src/superclaude/cli/swarm/models.py`, class `Manifest` (line 1335), after `accepted_delimiters` (line 1460), add seven fields, each with default `None`. Source: section D3, design decision items 2 and 3; part A.2 first D3 row; sub-issue item 2.

- `accepted_amalgamation_mode` (the merge mode, a string)
- `accepted_status_policy` (a `StatusPolicy`, class at line 515)
- `accepted_recipe` (a string)
- `accepted_schema_version` (a string)
- `accepted_salvage` (a boolean)
- `accepted_base_url_env` and `accepted_api_key_env` (names of environment variables, never their values)

In `src/superclaude/cli/swarm/preflight.py`, function `run_preflight`, the `Manifest(` build (lines 1891 to 1925): fill the seven fields from the accepted job, next to the existing `accepted_*` values (lines 1921 to 1924): `job.amalgamation_mode`, a copy of `job.status_policy`, `job.normalization.recipe`, `job.normalization.schema_version`, `job.normalization.on_parse_error.salvage`, `job.transport.base_url_env`, `job.transport.api_key_env`. `contract_version` stays `"1.0"`.

Write the tests first, in `tests/swarm/test_manifest.py`, beside the accepted-settings tests (lines 399 to 442).

- A `Manifest` with a non-default value in each of the seven fields (merge mode `normalize`, status floor 3 with `success_first` false, a recipe name, schema version `2.0`, salvage false, two custom variable names) is saved to JSON and loaded again, and the seven values are equal, with `accepted_status_policy` loaded as a `StatusPolicy`.
- A record's JSON without the seven keys loads with all seven equal to `None`.
- `EXPECTED_TOP_LEVEL_FIELDS` (line 66) gains the seven names after `accepted_delimiters`, in the order of the list above. This is the one existing pin that changes (rule R4); `test_manifest_declares_every_dm016_field` (line 122) uses it.
- `run_preflight` on a job with those non-default values and an `output_dir` writes a `manifest.json` that holds the seven values, and its `contract_version` is `"1.0"`.

Acceptance criteria:
- `./artifacts/t2-fail.log` holds the run of the new and changed tests before the code change: they fail because `Manifest` has no such fields.
- `./artifacts/t2-pass.log` holds the run of `uv run pytest tests/swarm/test_manifest.py tests/swarm/test_manifest_durable.py tests/swarm/test_preflight.py` after the change, with every test passing.
- A record written by `run_preflight` for a job with default settings holds merge mode `normalize+merge`, the default status rule (floor 2, success first, partial threshold 2), schema version `1.0`, salvage true, `T2ProxyUrl` and `T2ProxyKey`.
- The two callers of `run_preflight` (`src/superclaude/cli/swarm/commands.py` lines 1341 and 1915) are not edited in this task.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1656

## Task 3: Restore the saved settings in `resume_mode`

Depends on: Task 2

In `src/superclaude/cli/swarm/preflight.py`, in the one `JobSpec` build of `resume_mode` that Task 1 left: restore each saved value when its field is not `None`, and keep today's value when it is `None`. Source: section D3, design decision item 3 and the paragraph "What an old manifest resumes with"; sub-issue items 2 and 6.

- `amalgamation_mode` from `accepted_amalgamation_mode`, else the `JobSpec` default (`normalize+merge`).
- `status_policy` from a copy of `accepted_status_policy`, else the default `StatusPolicy()`.
- `normalization.schema_version` from `accepted_schema_version`, else `1.0`.
- `normalization.on_parse_error.salvage` from `accepted_salvage`, else true. The test is `is not None`, so a saved false stays false.
- `transport.base_url_env` and `transport.api_key_env` from the two saved names, else the `TransportSpec` defaults (`T2ProxyUrl`, `T2ProxyKey`).
- Recipe: on an ordinary resume, `accepted_recipe` when it is a non-empty string, else `snapshot.recipe_name` (the source's one written exception to "an empty saved value is kept": an empty or missing recipe falls back to the lens snapshot, as today). With `force_relens` the recipe and the prompt come from the live lens and every other setting comes from the record.

In the same function, reword the passage of its documentation text (lines 1991 to 1993) that says `transport.base_url_env` keeps its default on resume: after this task the two variable names are restored, and `output.dir` and the `runtime` settings are still not.

`_run_resume_branch` (`src/superclaude/cli/swarm/commands.py`) already reads `rehydrated_spec.amalgamation_mode` (line 2766) and `rehydrated_spec.normalization.recipe` (line 2767), and passes `rehydrated_spec.status_policy` to the result step (`reduce_wave3` call, lines 3048 to 3053), so the restored merge mode, recipe and status rule reach the resumed run without an edit there. The recipe name is written into each worker's side file by `src/superclaude/cli/swarm/normalize.py` (lines 345 to 350).

Write the tests first, in `tests/swarm/test_resume_context.py`. Stub transport or patched dispatch only. Helpers: `_fresh` (line 27) builds the first run. `_resume` (line 70) forbids any redispatch and expects three skipped workers, so every case below that removes a worker's files calls the `run` command with `--resume` itself. `_legacy` (line 254) removes the target and leaves new keys in place, so it does not make an old record in this plan's sense: add one small helper to the test file that removes exactly the seven new keys from `manifest.json`, and use it for every old-record case here and in Tasks 5 and 6.

- All workers succeed: a job with merge mode `normalize`, status floor 3 and the recipe `passthrough` (registered in `src/superclaude/cli/swarm/recipes/__init__.py`, and not the default lens's recipe) is run, one worker's files are removed and the job is resumed. `resume_mode` returns the same three values, the resumed `return-contract.yaml` shows merge mode `normalize` and status `success`, no `merged.md` exists in the output folder, and the redispatched worker's `.meta.json` holds the recipe `passthrough`.
- Two of three succeed: the same job is resumed with a patched dispatch that returns a failed worker for the removed slot. The resumed `return-contract.yaml` shows status `failed`, because two successes are below the saved floor of 3 (with the default floor of 2 it would be `partial`). This is a separate case because below the floor no merged file is written whatever the merge mode is, so the first case alone would not prove the status rule.
- Present values: a record with schema version `2.0`, salvage false, `success_first` false and two custom variable names gives a `resume_mode` job with exactly those values.
- Missing values, as its own test (passes today; the log says so): the same record with the seven keys removed by the new helper gives merge mode `normalize+merge`, the default status rule, the snapshot's recipe, schema version `1.0`, salvage true, `T2ProxyUrl` and `T2ProxyKey`.
- Empty recipe, as its own test (passes today; the log says so): a record whose `accepted_recipe` is an empty string resumes with the snapshot's recipe.
- Changed lens, ordinary resume, as its own test (passes today, because today's resume already reads the lens snapshot in the record and not the live registry; the log says so): with the live lens registry patched to a different prompt and recipe, an ordinary resume returns the record's prompt and recipe.
- Changed lens with `force_relens=True`: for a record that holds non-default values in the seven fields, only the prompt, the recipe, the lens name and the recommended next command template differ from the ordinary resume, and merge mode, status rule, schema version, salvage and the two variable names still come from the record.
- The bytes of `manifest.json` are equal before and after each resume in these tests.
- Coverage guard: build a job with a non-default value in every setting of the job file, run `run_preflight` with an output folder, call `resume_mode` on the written record, and compare the resumed job with the job as the first checks accepted it (the job after `run_preflight`, because a custom prompt folder changes the prompt fields there), both as dictionaries. The test first asserts that every leaf setting of the built job differs from the default `JobSpec`; a leaf that cannot differ is on a short written list with its reason. Every key path that differs between the two jobs must be on a second list written in the test, with one reason per entry: for example `output.dir`, which the resume command sets from `--output`, and `runtime.on_completion.write_done_sentinel`, which resume does not restore (a known limit that this deliverable does not change). A setting added later fails the test either way: the non-default check if the test does not set it, the comparison if resume drops it.
- No-secret test, as its own test (passes today; the log says so): with `T2ProxyKey` set to a marker string and the stub transport, neither `manifest.json` nor `return-contract.yaml` holds the marker after a run and after a resume.

Acceptance criteria:
- `./artifacts/t3-fail.log` holds the run of the new tests before the code change: the two resumed-run cases, the present-values test, the `force_relens` test and the coverage guard fail because resume returns the defaults; the missing-values test, the empty-recipe test, the ordinary changed-lens test and the no-secret test pass, and the log says so.
- `./artifacts/t3-pass.log` holds the run of `uv run pytest tests/swarm/test_resume_context.py tests/swarm/test_force_relens.py tests/swarm/test_resume_uses_manifest_lens.py tests/swarm/test_manifest_durable.py tests/swarm/test_raw_retention.py tests/swarm/test_resume_crash_recovery.py tests/swarm/test_inv_suite.py` after the change, with no failure and only the skips the test files declare (F1).
- The two lists of the coverage guard are in the test file, and each entry has a reason.
- An old record resumes with the values of the source's paragraph "What an old manifest resumes with", and its bytes do not change.
- The documentation text of `resume_mode` no longer says that `transport.base_url_env` keeps its default.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1956

## Phase 3: The run uses the saved settings

## Task 4: Pass the schema version and the salvage switch to both `normalize_wave2` calls

Depends on: Task 3

In `src/superclaude/cli/swarm/commands.py`: `normalize_wave2` (`src/superclaude/cli/swarm/normalize.py` line 489) already accepts `schema_version` and `salvage_enabled`, and both calls leave them out. Source: section D3, design decision item 4; sub-issue item 3.

- Run path, call at line 2218: add `schema_version=inline_job.normalization.schema_version` and `salvage_enabled=inline_job.normalization.on_parse_error.salvage`.
- Resume path in `_run_resume_branch`, call at line 2954: add the same two arguments from `rehydrated_spec.normalization`.

Stated limit: the schema version reaches the worker's side file (`.meta.json`), which is what the source asks for. The built-in recipes write a fixed `"schema_version": "1.0"` into the final text itself (for example `src/superclaude/cli/swarm/recipes/bare_review_v1.py` line 284), and this task does not change them, so a job with version `2.0` shows `2.0` in the side file and `1.0` in the matching final file. Task 8 puts this in the pull request notes.

Write the tests first, in `tests/swarm/test_parse_error_salvage.py`, with the recipe fixture `install_recipe` the file's existing run tests use (for example `test_salvage_disabled_blocks_promotion`, line 268) and a patched dispatch that returns one worker with status `parse_error` and a salvageable body (the stub transport always returns success, so it cannot produce this worker).

- New run through the `run` command with `normalization.on_parse_error.salvage` false and `normalization.schema_version` `2.0` in the job file: the worker stays `parse_error`, its `.meta.json` holds `salvage_reason` `rejected_salvage_disabled` and schema version `2.0`.
- The same job with salvage true, as its own test: the worker is promoted, which proves the body was salvageable (the promotion passes today; the schema version `2.0` in the side file fails today).
- Resumed run: the salvage-off job above with that worker's files removed is resumed with `--resume`; the redispatched worker stays `parse_error` with the same reason and schema version.

Acceptance criteria:
- `./artifacts/t4-fail.log` holds the run of the new tests before the code change: the salvage-off tests fail because the worker is promoted, and every test fails on the side file's schema version, which is `1.0`.
- `./artifacts/t4-pass.log` holds the run of `uv run pytest tests/swarm/test_parse_error_salvage.py tests/swarm/test_resume_context.py tests/swarm/test_commands_run.py` after the change, with every test passing.
- A job with default settings produces the same side files as before: the 16 existing tests of `tests/swarm/test_parse_error_salvage.py` pass unchanged.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:2218

## Task 5: Pass the job's proxy variable names to both transport builds, and save a network error by its class name

Depends on: Task 4

In `src/superclaude/cli/swarm/commands.py`: `_resolve_run_transport_factory` (line 643) already accepts `proxy_url_env` and `proxy_key_env` and falls back to `T2ProxyUrl` and `T2ProxyKey` when they are `None`; both callers leave them out. Source: section D3, design decision item 5; sub-issue item 3.

- Run path, call at line 1998: pass `proxy_url_env` and `proxy_key_env` from the accepted job's `transport.base_url_env` and `transport.api_key_env` (the same job the first checks accepted and the record saved).
- Resume path, call at line 2860: pass the two names from `rehydrated_spec.transport`. For an old record Task 3 leaves these at `T2ProxyUrl` and `T2ProxyKey`, so its resume reads the same variables as today.

In `src/superclaude/cli/swarm/preflight.py`, function `run_preflight`, right after the `_coerce_jobspec` call, raise `PreflightError` when `transport.base_url_env` or `transport.api_key_env` does not fully match `[A-Za-z_][A-Za-z0-9_]*`. The message names the field and never holds the value (finding F3: a key written into one of these fields would otherwise be saved in the record and printed after `missing:`). Raising there comes before `manifest.json` or `return-contract.yaml` is written, and the background parent calls `run_preflight` (`commands.py` line 1341) before it writes the staged job file, so a `--detached` run is covered too.

In `src/superclaude/cli/swarm/transports/openai_compat.py`, method `send`, the `except httpx.RequestError` branch (lines 414 to 432): save the error's class name (`type(exc).__name__`) as the worker's answer in place of `str(exc)`. Reason (finding F5 of the plan review, established by reading the HTTP library and not by a run): the error text of a key with an inner line break holds the whole key, and the error text of an address with an unsupported scheme holds the part before `://`; the run writes the worker's answer to a `.raw.md` file. The status `proxy_error`, the missing HTTP code and the model identity stay as they are. Before the edit, search `tests/` for an assertion on the saved text of a network error; any test that pins the text is changed and listed in `./artifacts/pr-notes.md` (the plan's reading found none: `test_openai_compat.py` lines 292 to 313 assert the status and the model only). The answer saved for a reply with an HTTP status other than 200 (lines 437 to 443) is the server's own text and is not changed.

Write the tests first, in `tests/swarm/test_openai_compat.py`, with environment values set by `monkeypatch` and no request sent (the builder is called directly, the `run` command is stopped by a patched dispatch, or the transport uses `httpx.MockTransport`).

- Direct builder call, as its own test (passes today; the log says so): `_resolve_run_transport_factory("openai_compat", ...)` with `proxy_url_env="MyUrl"` and `proxy_key_env="MyKey"`, those two variables set and `T2ProxyUrl` and `T2ProxyKey` unset, builds a transport whose address and key are the values of `MyUrl` and `MyKey`.
- A `run` of a job file with `transport.base_url_env` `MyUrl` and `transport.api_key_env` `MyKey`, with the builder patched to record its keyword arguments: the recorded `proxy_url_env` and `proxy_key_env` are `MyUrl` and `MyKey`.
- The same job with `MyUrl`, `T2ProxyUrl` and `T2ProxyKey` unset and the real builder: the command exits 1, and the part of the printed error between `missing:` and the next full stop names `MyUrl` and does not name `T2ProxyUrl`. The error's fixed hint sentence, which follows and always names `T2ProxyUrl` and `T2ProxyKey` (`TransportEnvError`, lines 158 to 166), is not changed and not asserted on.
- A resume of that job's record with the builder patched: the recorded names are `MyUrl` and `MyKey`.
- Old record, as its own test (passes today; the log says so): a resume of an old record (the seven keys removed with the helper of Task 3) with the builder patched records `T2ProxyUrl` and `T2ProxyKey`, or `None` for both.
- Network error: a transport on `httpx.MockTransport` whose handler itself raises `httpx.LocalProtocolError` with a message that holds a marker string (the mock replaces the layer that would raise such an error for a real bad key, so the handler must raise it). `send` returns status `proxy_error`, the answer equals `LocalProtocolError`, and the marker is not in the answer.
- Name shape (F3), once for each of the two fields holding `sk-marker-value`: a foreground `run` of the job with the `stub` transport and an output folder exits 1, the printed text does not hold the value and no `manifest.json` exists. In `tests/swarm/test_tmux_detached.py`, the same job through the helper `_refused_before_launch` (a `--detached` run) is refused and its output does not hold the value.

Acceptance criteria:
- `./artifacts/t5-fail.log` holds the run of the new tests before the code change: the `run` tests and the new-record resume test fail because the builder receives no variable names and reads `T2ProxyUrl`, and the network-error test fails because the answer holds the marker, and the name-shape tests fail because the job is accepted (F3); the direct builder test and the old-record test pass, and the log says so.
- `./artifacts/t5-pass.log` holds the run of `uv run pytest tests/swarm/test_openai_compat.py tests/swarm/test_model_pool_guard.py tests/swarm/test_resume_context.py tests/swarm/test_t2_env_contract.py tests/swarm/test_battle_resume_20261120.py tests/swarm/test_tmux_detached.py` (the last file for F3) after the change, with no failure and only the skips the test files declare (F1).
- The code writes neither variable's value into a file under the output folder: the job record and the missing-variable error hold only text shaped like a variable name (F3), and a network error is saved by its class name. Text that a server sends back in an error reply is saved as the worker's answer, as today; this plan does not filter it.
- The third caller of the builder, `resolve_t2_transport_factory` (`src/superclaude/cli/reflect/ensemble.py` line 155), is not edited and `uv run pytest tests/cli/reflect/test_ensemble_unit.py` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:1998

## Phase 4: Model names in the job file form the pool

## Task 6: One placeholder constant, the `pool_models` keyword, and real names handed to the reader

Depends on: Task 5

Source: section D3, design decision items 6 and 7; part A.2 second and third D3 rows; sub-issue item 4.

- In `src/superclaude/cli/swarm/config.py`, beside the T2 constants (lines 52 to 64), add one constant for the placeholder prefix with the value `lens-default-model-` and add it to `__all__`. In `src/superclaude/cli/swarm/commands.py` replace the two literals in code (lines 890 and 1838) with it. The written model names do not change. The comment at line 1814 and the help text of the scaffold command at line 4298 also hold the text; they are prose, cannot use the constant and stay as they are.
- In `src/superclaude/cli/swarm/transports/openai_compat.py`, add two small functions, so that Task 7 uses the same rules. The first returns the real names of a model list: each name is stripped first, an empty name is dropped, and then a name that starts with the placeholder prefix is dropped (strip before the prefix test, so a name with a leading space before the prefix is still a placeholder). The second applies the skip filter of line 219 to a list of names (a name that holds `glm` in any letter case is left out).
- In the same file, give `read_env_for_pool` (line 184) a new optional keyword `pool_models` with default `None`. When it is `None` the numbered slots are read as today. When it is given, those names form the pool in the given order and the slots are not read; each name is stripped, an empty name is dropped and the skip function above applies. The proxy address and key are read as before. When the given list leaves no usable name, the `TransportEnvError` names `workers.models` in place of the slot range.
- In `_resolve_run_transport_factory` (`src/superclaude/cli/swarm/commands.py` line 643), `openai_compat` branch: take the real names of `models` with the first function. If there is at least one, pass them as `pool_models`; otherwise pass nothing, so the environment slots are used as today. The pool-size check against `workers_requested` (the `ModelPoolTooSmallError` raise) stays and now counts the pool that was chosen. The `stub` branch is unchanged. Reword the passage of the function's documentation text (lines 683 to 687) that says model names are ignored for `openai_compat`.
- Resume path, call at line 2860: when the record is old (`manifest_obj.accepted_base_url_env is None`) and the transport kind in use for this resume is `openai_compat` (`resolved_transport_kind`, lines 2761 to 2765, which is the record's kind unless `--transport` overrides it), pass no model names, so an old record keeps the environment pool and a resumed slot keeps its model (design decision item 9, sub-issue item 6). A record with the new fields passes `rehydrated_spec.workers.models` as today.
- Stated and intended: a record with the new fields that was written with the `stub` transport keeps its worker count as given (Task 7 does not reduce it for `stub`). When it is resumed with `--transport openai_compat`, the builder takes the real names of the record; if fewer usable names than workers remain, the resume is refused with the existing pool-size error. The refusal comes before the old completion marker is removed (lines 2866 to 2872 against 2892 to 2897), so nothing is lost. The record's names were never checked for the proxy, so a refusal is the right answer; Task 8 puts it in the pull request notes.

Write the tests first. No request is sent: the builder is called directly and the model bound to each slot is read from the built transport, as `test_factory_forwards_temperature_to_transport` (`tests/swarm/test_model_pool_guard.py` line 82) does. Environment slots hold at least two other model names in every builder test.

- In `tests/swarm/test_openai_compat.py`: `read_env_for_pool(..., pool_models=["b-model", " a-model ", ""])` returns the models `b-model`, `a-model` in that order with slot variables set to other names; with `pool_models=["glm-x"]` it raises `TransportEnvError` whose text names `workers.models`. As its own test (passes today; the log says so): without the keyword the result equals today's.
- In `tests/swarm/test_model_pool_guard.py`: the builder with `models=["real-b", "real-a"]` binds slot 0 to `real-b` and slot 1 to `real-a`; with `["lens-default-model-0", "real-a", "GLM-5"]` the pool is `real-a` only and neither the placeholder nor the skipped name is bound; with `models=["real-a"]` and `workers_requested=2` it raises `ModelPoolTooSmallError`; with `[" lens-default-model-0", "real-a"]` the pool is `real-a` only. As their own tests (pass today; the log says so): with only placeholder names the builder binds the environment's models, and with `["lens-default-model-0", " "]` it also binds the environment's models.
- In `tests/swarm/test_resume_context.py`: a resume of an old `openai_compat` record with the builder patched records no real model names in `models`; a resume of an old `stub` record with `--transport openai_compat` and the builder patched also records no real model names; a record with the new fields written with the `stub` transport and three workers whose names are `["real-a", "GLM-5", "real-b"]`, with one worker's files removed, is resumed with `--transport openai_compat`, the proxy variables set and three environment slots holding other model names (so that today the resume builds its transports) and the send step (`superclaude.cli.swarm.dispatch.dispatch_wave1`) patched by a recording stand-in (F2): the command exits with a code other than 0, prints the pool-size error, and `manifest.json` and the remaining worker files are unchanged. `test_partial_resume_preserves_provider_request_and_policy` (line 485) still gets the job's own names for a record written by the new code (its assertion at line 576 is unchanged).

Acceptance criteria:
- `./artifacts/t6-fail.log` holds the run of the new tests before the code change: the `pool_models` tests fail because the keyword does not exist, the builder tests with real names fail because the environment's models are bound in place of the named ones, the two old-record resume tests fail because the record's names are passed, and the third resume test fails because today nothing refuses the resume (F2); the three tests marked above pass, and the log says so.
- `./artifacts/t6-pass.log` holds the run of `uv run pytest tests/swarm/test_openai_compat.py tests/swarm/test_model_pool_guard.py tests/swarm/test_coder_tier_env_2026_10.py tests/swarm/test_resume_context.py tests/swarm/test_e2e_user_guide.py tests/cli/reflect/test_ensemble_unit.py tests/cli/reflect/test_fallback_slot_factory.py` after the change, with no failure and only the skips the test files declare (F1).
- No code under `src/superclaude/cli/swarm/` builds a placeholder name from a literal: a search for `lens-default-model-` there shows the constant in `config.py`, the comment at `commands.py` line 1814 and the help text at line 4298 (line numbers before this work), and nothing else.
- The documentation text of `_resolve_run_transport_factory` no longer says that model names are ignored for `openai_compat`.
- The other callers of `read_env_for_pool` are not edited and behave as before: `read_env` (`src/superclaude/cli/swarm/transports/openai_compat.py` line 240) and `_lazy_openai_factory` (`src/superclaude/cli/reflect/ensemble.py`, call at line 267).
- Any existing test that fails only because it expected the environment's models for a job that names real models is changed and listed in `./artifacts/pr-notes.md` with that reason (rule R4); the plan's reading found none, so the list may be empty and then says so.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:643

## Task 7: Reduce the worker count to the usable names in the first checks, and refuse a list with none

Depends on: Task 6

In `src/superclaude/cli/swarm/preflight.py`, function `run_preflight`, the pool guard (lines 1849 to 1873). Today the pool is the job's `workers.models` list as given. Change it for `openai_compat` jobs only, and only when the caller passed no `pool` argument. Source: section D3, design decision item 8; sub-issue item 5.

- When the list holds at least one real name (the first function of Task 6: stripped, not empty, not a placeholder), the pool is the list of usable names: the real names with the skip function of Task 6 applied.
- When the list holds no real name, the pool is the list as given, as today (the environment supplies the models later).
- The rest of the guard is unchanged and now works on that pool: no usable name gives the existing empty-pool refusal (rule `inv007.env_missing`, `check_empty_pool` at line 942) before the `Manifest(` build, so no `manifest.json` is written; more workers than usable names gives the existing reduction with a logged warning under the `warn` policy, and the record's `workers_requested` is the reduced number.
- Jobs with the `stub` transport keep today's pool (the list as given), because placeholder names are valid practice model names there; `test_reviewers_does_not_inflate_spec_file_pool` (`tests/swarm/test_e2e_user_guide.py` line 569) pins that path and stays unchanged.

`job.workers.models` itself is not rewritten, so the record keeps the accepted list and the builder of Task 6 derives the same pool from it with the same two functions.

Write the tests first, in `tests/swarm/test_model_pool_guard.py`, calling `run_preflight` with an `openai_compat` job and an output folder, and `caplog` for the warning.

- Three workers and the names `["real-a", "lens-default-model-1", "GLM-5", "real-b"]`: the returned record has `workers_requested` 2, a warning is logged, and `manifest.json` is written.
- Three workers and the names `["GLM-5", "glm-6"]`: `PreflightError` with rule `inv007.env_missing`, and no `manifest.json` exists in the output folder.
- As its own test (passes today; the log says so): three workers and three placeholder names give `workers_requested` 3 and no warning.
- Through the `run` command with `--transport openai_compat`, the proxy variables set, the builder's transports replaced by a patched dispatch: the first job above runs with 2 workers and exit 0; the second exits 1 and leaves no `manifest.json`.

Acceptance criteria:
- `./artifacts/t7-fail.log` holds the run of the new tests before the code change: the first case fails because `workers_requested` is 3, and the second fails because the job is accepted and the record is written; the placeholder test passes, and the log says so.
- `./artifacts/t7-pass.log` holds the run of `uv run pytest tests/swarm/test_model_pool_guard.py tests/swarm/test_inv005_pool_guard.py tests/swarm/test_inv007_empty_pool.py tests/swarm/test_preflight.py tests/swarm/test_e2e_user_guide.py tests/swarm/test_tmux_detached.py tests/swarm/test_resume_context.py` after the change, with no failure and only the skips the test files declare (F1).
- Both callers of `run_preflight` keep working unchanged: the background parent's check (`src/superclaude/cli/swarm/commands.py` line 1341) refuses a list with no usable name before launch with exit 1, and the run path (line 1915) prints the refusal the way it does today.
- A run whose worker count was reduced builds its transports without `ModelPoolTooSmallError`, because the record's `workers_requested` equals the number of usable names.
- Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/preflight.py:1656

## Phase 5: Documents and pull request notes

## Task 8: Correct the two document lines and write the pull request notes

Depends on: Task 7

Read each document line before editing it; the list comes from reading (rule R6 of the source). Change nothing else under `docs/swarm`.

- `docs/swarm/command-reference.md` line 264, the `manifest.json` row: add the seven new fields to the field list with a short plain description (the job's merge mode, status rule, recipe, schema version, salvage switch and the names of the two proxy variables, restored on `--resume`; names only, never values).
- `docs/swarm/user-guide.md` line 323, the sentence that model slots are read in order from `T2Model01` to `T2Model09`: add that a job file whose `workers.models` list names real models uses those names in place of the slots, that names starting with `lens-default-model-` are placeholders and leave the slots in use, and that the worker count is reduced to the number of usable names.

Write `./artifacts/pr-notes.md` for the pull request text.

- First lines, as the source's risk rows require: a job file that names real models used to run on the environment's models and now calls the named ones (placeholder lists, including every `--lens` run, are unchanged); a job file can now choose which environment variables are read for the proxy address and key (names only), so job files from others must be treated as untrusted.
- The two changes the sub-issue text does not name, and why (Task 5): a network error is now saved by its class name, not its text; a job whose proxy variable field is not shaped like a variable name is now refused (F3).
- The tests that pinned the old behaviour and were changed, each with its reason: `EXPECTED_TOP_LEVEL_FIELDS` in `tests/swarm/test_manifest.py`, and any test listed under Tasks 5 and 6.
- The failing and passing output (rule R1 of the source): for each of Tasks 2 to 7, the last summary line of its fail log and of its pass log, copied from the files, and the path of this package's `artifacts/` folder from the repository root, where the full logs are tracked files of the pull request.
- The stated limits: an old job record keeps the environment's models and the default variable names on resume; a record written with the practice transport can be refused when it is resumed on the real proxy (Task 6); the missing-variable error's hint sentence still names the default variables (Task 5); the schema version reaches the side file, while the built-in recipes still write `1.0` into the final text (Task 4); a key made only of letters, digits and underscores passes the name-shape check, so it is still saved and printed as if it were a name (F3).

Acceptance criteria:
- The two document lines describe the behaviour after Tasks 2 to 7, and `git diff --stat -- docs/swarm` shows exactly these two files with one changed line or paragraph each.
- `./artifacts/pr-notes.md` exists, holds the two risk sentences in its first lines, and holds one fail summary line and one pass summary line for each of Tasks 2 to 7.
- No file under `src/` or `tests/` changes in this task.
