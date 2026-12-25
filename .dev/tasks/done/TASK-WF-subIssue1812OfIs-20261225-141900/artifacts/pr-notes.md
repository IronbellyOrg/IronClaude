# Pull request notes for sub-issue 1812

Risk 1: a job file that names real models in `workers.models` used to run on the environment's models (`T2Model01` to `T2Model09`) and now calls the named ones. Lists of placeholder names, which includes every `--lens` run, are unchanged.
Risk 2: a job file can now choose which environment variables are read for the proxy address and key (it gives their names, never their values), so job files from other people must be treated as untrusted.

## Behaviours the sub-issue text does not name

1. A network error is saved by its class name only. When a request to the proxy fails with a network error before an answer arrives (other than a timeout, which saves empty text as before), the worker's saved error text is now the name of the error class (for example `ConnectError`), not the error's own text. Reason: the text of such an error can hold the whole key (a key with an inner line break) or part of the address (an address with an unsupported scheme), and with job-chosen variable names those values can come from any variable of the environment. The run writes this text to a `.raw.md` file.
2. A job whose proxy variable field is not shaped like a variable name is refused before the job record is written. `transport.base_url_env` and `transport.api_key_env` must be a letter or underscore followed by letters, digits or underscores. Reason: a key typed into a name field would otherwise be saved in `manifest.json` and printed. The refusal names the field and does not show the value. Known gap: a key made only of letters, digits and underscores passes this check and is still saved and printed as if it were a name. Newly refused: names with a hyphen or a dot (for example `MY-URL` or `my.url`), which the schema accepted before.
3. A record written with the practice transport (`stub`) can be refused when it is resumed on the real proxy. For a `stub` job the first checks reduce the worker count only to the number of listed names, not to the number of usable names (placeholder and GLM names count there), so its record can hold more workers than usable model names. A resume with `--transport openai_compat` is then refused with the pool-size error, before anything of the earlier run is removed. Lowering `workers.count` in the job file does not help on a resume, because a resume takes the worker count from the saved record: a new job is needed.

## Existing tests changed

- `EXPECTED_TOP_LEVEL_FIELDS` in `tests/swarm/test_manifest.py` (Task 2): the fixed list of the job record's top-level fields gets the seven new field names. Reason: the record has seven new optional fields.
- Existing tests changed under Task 5: none. The Task 5 diff only adds tests; no existing test pinned the text of a network error.
- Existing tests changed under Task 6: none. The Task 6 diff only appends new tests to `tests/swarm/test_openai_compat.py`, `tests/swarm/test_model_pool_guard.py` and `tests/swarm/test_resume_context.py`; the pass run `./artifacts/t6-pass.log` (246 passed, 1 skipped) needed no change to a test that was there before. No existing test expected the environment's models for a job that names real models (rule R4).
- Existing tests changed under Task 7: none for the reason of rule R4. One existing test was changed for another reason: `test_public_surface` in `tests/swarm/test_preflight.py` (the test that compares `preflight.__all__` with a fixed set) gets the one new name `RULE_ENV_NAME_INVALID`. Task 5 added that rule name to the public names of `src/superclaude/cli/swarm/preflight.py` and its pass run did not include `tests/swarm/test_preflight.py`; the Task 7 pass run found it. The test is extended by one name, not loosened.

## Failing and passing output

The full logs are tracked files of the pull request in this package's `artifacts/` folder. During the build the folder is `.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/`; the archive step at the end of the build moves the package, so in the pull request it is `.dev/tasks/done/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/`. Each line below is the last summary line of the named log, copied from the file.

| Task | Fail log (run before the code change) | Pass log (after the change) |
|---|---|---|
| 2 | `t2-fail.log`: 5 failed, 34 passed, 1 warning in 1.42s | `t2-pass.log`: 80 passed, 1 warning in 1.20s |
| 3 | `t3-fail.log`: 5 failed, 4 passed, 1 warning in 1.28s | `t3-pass.log`: 370 passed, 4 skipped, 1 warning in 16.36s |
| 4 | `t4-fail.log`: 3 failed, 19 passed, 1 warning in 0.99s | `t4-pass.log`: 176 passed, 1 warning in 10.25s |
| 5 | `t5-fail.log`: 8 failed, 2 passed, 71 deselected, 1 warning in 117.17s (0:01:57) | `t5-pass.log`: 244 passed, 3 skipped, 1 warning in 17.98s |
| 6 | `t6-fail.log`: 9 failed, 3 passed, 152 deselected, 1 warning in 1.27s | `t6-pass.log`: 246 passed, 1 skipped, 1 warning in 9.18s |
| 7 | `t7-fail.log`: 5 failed, 1 passed, 56 deselected, 1 warning in 0.82s | `t7-pass.log`: 270 passed, 2 skipped, 1 warning in 18.34s |

The tests that pass in a fail log are tests the file already held (the fail runs of Tasks 2 and 4 ran whole test files) plus the new cases the plan marks as passing before and after the change. Two fail logs were not written again after a later change to their tests: `t3-fail.log` (one entry was removed from a test's list after the first passing run showed that resume does restore it) and `t7-fail.log` (it holds the first form of the two run command tests, which set the proxy kind in the job file; after the review they pass `--transport openai_compat` with a job file that says `stub`. The option is written into the job before the first checks, so the old code gets the same job either way; this is read from the source, not run again).

## Stated limits

- An old job record (written before this change) keeps the environment's models and the default variable names (`T2ProxyUrl`, `T2ProxyKey`) on resume.
- A record written with the practice transport can be refused when it is resumed on the real proxy (behaviour 3 above).
- The missing-variable error's hint sentence still names the default variables, also when the job names its own.
- When every model name a job gives is a GLM name, the transport error names `workers.models` as the missing item, but its hint sentence still advises setting a `T2Model0N` slot, which is not read in that case. In the first checks the same job is refused with the existing text that the configured model pool is empty, which does not say that names holding `glm` are never used.
- The schema version reaches the side file (`.meta.json`), while the built-in recipes still write `1.0` into the final text.
- A key made only of letters, digits and underscores passes the name-shape check (known gap of behaviour 2).
- The pool-size refusal still advises setting `T2Model0N` slots, which are not read when the job's own names form the pool. Its advice to reduce `workers.count` is right for a new run only. With job-named models the refusal appears only on a resume of a practice-transport record, where lowering `workers.count` does not help and a new job is needed.

## Edits outside the plan text, ordered with the plan approval

The coordinator's approval said: "While building, also reword the two extra comment passages in commands.py (lines 690 to 694 and 718 to 719) and correct the two note sentences; do not change the approved plan text, record the extra edits in the task evidence." Done under Task 6, comments and documentation text only, in `src/superclaude/cli/swarm/commands.py`:

- The two passages of the transport builder's documentation text (the `workers_requested` argument and the `ModelPoolTooSmallError` line under Raises) now say the chosen pool, not the environment pool.
- Three comments that Task 5 made false were reworded: the sentence that the proxy name parameters exist "purely for parameterization", the comment above the run path's transport build, and the comment above the resume path's transport build. Two short comments beside them that named the environment pool or a `T2Model0N` model were reworded the same way.
- The two note sentences are corrected in this file: the advice about `workers.count` (last stated limit) and the follow-up list below.

Under Task 7 the sentence about the default of the `pool` argument in the documentation text of `run_preflight` (`src/superclaude/cli/swarm/preflight.py`) was extended, because Task 7 made it incomplete.

## Follow-up for the coordinator (not edited here: only two lines under `docs/swarm` may change)

These lines say a model slot is mandatory, which is no longer true for a job that names real models:

- `docs/swarm/env-readiness.md` lines 36, 66, 76 to 77
- `docs/swarm/runbook.md` lines 109, 113 to 114

Changed after the first final review of the build (three wording fixes found by the repeated task reviews, no behaviour change): the documentation text of `ModelPoolTooSmallError` in `src/superclaude/cli/swarm/commands.py` now says that for a `stub` job the first checks reduce the worker count only to the number of listed names; the user guide sentence says that a name holding `glm` is never used; the command reference row says that with `--force-relens` the recipe comes from the current lens.

Also untouched and now incomplete: the documentation text of `_resolve_run_transport` in `src/superclaude/cli/swarm/commands.py` (it says the builder makes one transport per `T2Model0N` slot; with real names in the job it makes one per named model); the comment at `src/superclaude/cli/swarm/lenses/reflect_review.py` line 14 (models come from the environment slots, not from the job's model list) and the opening sentence of the documentation text of `resume_mode` in `src/superclaude/cli/swarm/preflight.py` (lens-derived fields come from the lens snapshot; the recipe now comes from the job's saved value first, as the field list below that sentence says).
