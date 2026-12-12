# Names added by the design parts (not compared by the script unless listed in added-by-design.json)

## Part A

Names of the kinds the design check script compares (its `added-by-design.json` labels), one bullet per name. This part adds no error code, library module, data file or flag.

- `test_frontmatter_delimiters` (test_files): the existing repository test `tests/commands/test_frontmatter_delimiters.py`, every command opens with `---`; cited as a constraint on the command file.
- `test_coordinator_command` (test_files): the existing `tests/commands/test_coordinator_command.py`, whose checks of frontmatter, Activation, the usage stop, Boundaries and size the command test copies.
- `test_turn_end_marker` (test_files): the existing `tests/skills/test_turn_end_marker.py`, which fails a pause phrase with no `DECISION NEEDED:` line within 8 non-blank lines.
- `test_coordinator_protocol` (test_files): the existing `tests/skills/test_coordinator_protocol.py`, source of the 60-line ref cap, the router cap and the stub-first template check.

Other names this part adds (the script does not compare these). Files, templates and identifiers, one bullet per name:

- `templates/build/status.md`: the class B template of `status/<stamp>.md` (REQ names the file as class B but no template for it).
- `clickup/return-contract.yaml.tmp`: the temporary file renamed over the contract in the planning run folder.
- `<run id>-<worker id>.binding`: the guard's binding file beside the pointer (PLAN-DESIGN line 471), removed by `texts --check`.
- `slug()`: the title-to-key function of `lib/state.py` (rule in 5.1).
- `-2`, `-3` run id suffix: the free number added when a run folder of the computed id exists (DV-A1).
- `p-<nn>`: a row id of `preview.json`.
- `r-<nn>`: a row id of `changes.json`.
- `<gen>:<row id>`: a journal `action` for a row of an approved file.
- `ruling:<n>`: a journal `action` for an event a ruling caused.
- `import:<12 hex>`: a journal `action` for an import.
- `gen`: the preview generation counter of `state.json`, `preview.json`, `changes.json` and `handmade.json`.
- `new`: the `ev` word of `iterations.jsonl` for an iteration a `--plan-run` start meets first.
- `<link of [...]>`: the token in a `changes.json` comment that `apply --rollover` replaces with the new task's link.
- `form` values `plan-run`, `resume`, `status`: which invocation holds `run.lock`.
- `from` values `flag`, `index`, `none`: how `facts.json` found the previous iteration.
- `related` values `parent`, `link`, `assignee`: why a hand-made task relates to the iteration.

Schema keys this part adds, one bullet per file with each key named (REQ describes these files in words but gives no key names):

- locks: `verb`, `host`, `started`, `form`.
- `iterations.jsonl`: `iteration_id`, `title`, `start`, `end`, `key`, `handoff`, `quoted`, `channel`, `relayed_by`, `by`, `receipt_sha256`.
- `journal.jsonl`: `text`, `read`, `seen`, `answer`, `quoted`, `search`.
- `mapping.json`: `iteration.key`, `iteration.id`, `iteration.title`, `iteration.start`, `iteration.end`, `list.id`, `list.workspace_id`, `imported_from.path`, `imported_from.sha256`, `issue_index.<story>.item_key`, `issue_index.<story>.earlier`.
- `rulings.tsv`: columns `at`, `run`, `kind`, `key`, `value`, `quoted`, `channel`, `relayed_by`, `by`.
- `approvals.tsv`: columns `at`, `kind`, `line`, `digest`, `channel`, `relayed_by`, `quoted`, `by`, `confirmed_with`.
- `preview.json`: `gen`, `list_id`, `due_ms`, `unchanged`, `rows`, `action`, `requires`, `body`.
- `changes.json`: `task_id`, `iteration_key`, `list`, `seen`, `new`, `comment.text`, `comment.sha256`, `comment.marker`, `desc_sha256`, `requires`.
- `handmade.json`: `tasks`, `task_id`, `creator_id`, `desc_sha256`, `issues`, `related`, `offers`.
- `facts.json`: `flags.plan_run`, `flags.iteration`, `flags.previous`, `flags.config`, `team_file.path`, `team_file.pointer`, `team_file.sha256`, `token_user_id`, `list.id`, `list.name`, `list.folder_id`, `list.statuses`, `list.department_on_list`, `roster`, `plan.run_dir`, `plan.plan_hash`, `plan.record_first_line`, `iteration.time_zone`, `iteration.due_ms`, `previous.iteration_id`, `previous.key`, `previous.from`, `env_differs`.
- `state.json`: `iteration_key`, `form`, `plan_hash`, `gen`, `steps`, `ended`, `inputs`, `outputs`, `codes.<kind>.code`, `codes.<kind>.digest`, `stop.code`, `stop.step`, `stop.retry_after`.
- `receipt.json`: `run`, `source.plan_run`, `source.plan_hash`, `created[].item_key`, `created[].assignee_ids`, `closed[].iteration_key`, `closed[].at`, `changed[].kind`, `changed[].at`, `duplicates[].item_key`, `duplicates[].created_at`.

## Part B

- `torn`: a journal event appended before the next event when the journal's last line has no newline (a host crash during an append); it records the fragment's byte offset and length so the reader skips exactly that line (section 7).

## Part C

- `iteration-key ruling`: a value of the contract's closed `waits` list, the wait for the `iteration-key` ruling (DV-C1).
- `update`: a key of the contract's `counts`, the number of `update-text` rows (DV-C4).
- `unexpected`: the printed reason and the contract `reason` for an exception that no rule names (11.2).
- `dashboard`: the WC-3 channel (b) word, refused by `ruling approve --channel` until the dashboard answer path is released (10.3).
- `<iteration>`: the part of an item name that holds the iteration title with its first letter in lower case (DV-C7).
- `time_zone`: the planning team file's time zone key (PLAN-DESIGN line 183), read for the due date (13.3).
- `kind`, `run`, `machine`, `owner_files`: the keys of the digest projection (10.2).
- `code`, `exit`, `kind`, `steps`, `meaning`, `told`: the keys of each object of `data/error-codes.json`, and `stop`, `wait`, `finding` the values of its `kind` (11).
- `not installed`, `call failed`, `no contract`, `contract unreadable`: the reasons of the planning record's line "ClickUp: not called (<reason>)" (12.4).
- `E-ITER-OVERWRITE-REFUSED`: the planning skill's code for a run file changed outside its one writer (PLAN-DESIGN line 723), named in the change paragraph of 12.6.
- `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/hooks/test_iterplan_worker_guard.py`: the planning skill's tests (PLAN-DESIGN lines 806, 809 and 129) that the change paragraph of 12.6 extends.

## Part D

- `resume`: the driver verb behind `--resume` (finds the run, takes or takes over the locks, checks the plan hash, prints the next verb).
- `--run-id`: the argument of `resume` and `status` that names a run by its id.
- `--ruling`: the `intake` argument that carries an `iteration-key` ruling line given with a `--plan-run` start.
- `--line`: the `ruling add` argument that carries the exact ruling line.
- `--retry`: the `texts --prepare` argument that gives failing blocks back to a replacement worker.
- `--scratch-list`: the `probe` argument naming the owner's scratch list for C-0's writes.
- `--out`: the `probe` argument naming the fixture folder.
- `ok`: the status word of a verb line that ended normally.
- `wait`: the status word of a verb line that waits for a person.
- `stop`: the status word of a verb line that stopped on a code.
- `METHODS`: the closed method set of `lib/clickup_api.py`.
- `ClickUpError`: the exception of `lib/clickup_api.py` carrying a closed reason (the name of `clickup_claim.py`'s, line 80).
- `retry_at`: the earliest retry time carried by a `rate_limited` error.
- `token_present`: the driver's only view of `CLICKUP_API_TOKEN`.
- `Client`: the ClickUp client class of `lib/clickup_api.py`.
- `allow`: the `Client` method that sets a step's write allow-list.
- `get_user`: `Client` call `GET /user`.
- `get_list`: `Client` call `GET /list/{list_id}`.
- `list_tasks`: `Client` call for the paged listing of the search scope.
- `get_task`: `Client` call `GET /task/{task_id}`.
- `create_task`: `Client` call `POST /list/{list_id}/task`.
- `update_task`: `Client` call `PUT /task/{task_id}`.
- `get_comments`: `Client` call reading a task's comments back to a time.
- `since_ms`: the time `get_comments` reads back to.
- `post_comment`: `Client` call `POST /task/{task_id}/comment`.
- `not_found`: helper reason for a task id that does not exist.
- `not_allowed`: helper reason for a write outside the step's allow-list.
- `page_cap`: helper reason for a paged read stopped by `max_pages` (the claim script's word, line 206).
- `issue`: the one public function of `lib/gh_read.py`.
- `READ_CONTRACT`: the constant naming `iteration-plan-read/1` in `lib/inputs.py`.
- `InputError`: the exception of `lib/inputs.py`.
- `intake_test`: `lib/inputs.py` function that applies the intake test.
- `plan_hash`: `lib/inputs.py` function that reads the planning run's current plan hash.
- `plan_projection`: `lib/inputs.py` function that builds `inputs/plan-projection.json`.
- `previous_projection`: `lib/inputs.py` function that builds `inputs/previous-projection.json`.
- `read_receipt`: `lib/inputs.py` function that reads a hand-made receipt.
- `SCHEMA`: the constant `iteration-clickup-map/1` in `lib/journal.py`.
- `append`: `lib/journal.py` function that appends and flushes one event.
- `events`: `lib/journal.py` function that reads an iteration's events.
- `rebuild`: `lib/journal.py` function that rebuilds `mapping.json`.
- `parse_recovery_line`: `lib/journal.py` function that reads a recovery line from a description.
- `unmapped_matches`: `lib/journal.py` function of the pre-create search.
- `review`: `lib/rollover.py` function that builds `rollover.json`.
- `outcome`: `lib/rollover.py` function for one story's outcome and rule.
- `item_action`: `lib/rollover.py` function for one old item's action.
- `clean_title`: `lib/texts.py` function holding the title-cleaning rule.
- `make_stub`: `lib/texts.py` function that builds `texts.md`.
- `check`: `lib/texts.py` function behind `texts --check`.
- `pointer`: `lib/texts.py` function that builds the worker's pointer file.
- `install_hashes`: `lib/texts.py` function for the install-folder hashes.
- `code`: `lib/approvals.py` function giving the 12-character code of a digest.
- `strip_block`: `lib/approvals.py` function that removes the approval-lines block before hashing.
- `parse`: `lib/approvals.py` function that reads an approval line.
- `record`: `lib/approvals.py` and `lib/state.py` function that records a row.
- `current`: `lib/approvals.py` function that says whether a line's digest is still current.
- `DEFAULT_PATH`: the default team file path constant of `lib/config.py`.
- `ConfigError`: the exception of `lib/config.py`, carrying the key path.
- `load`: `lib/config.py` function that loads the team file.
- `new_run`: `lib/state.py` function that makes a run folder.
- `lock`: `lib/state.py` function that takes a lock.
- `release`: `lib/state.py` function that releases a lock it owns.
- `writer_lock`: `lib/state.py` context manager for `writer.lock`.
- `take_over`: `lib/state.py` function behind `--take-over`.
- `iteration_key`: `lib/state.py` function that looks up or assigns the iteration key.
- `add_ruling`: `lib/state.py` function that appends to `rulings.tsv`.
- `sha256`: `lib/state.py` file hash function.
- `texts-stub.md`: the driver's byte copy of the stub, in the run folder.
- `{{RF_PLACEHOLDER:what_why}}`: the stub marker for the worker's sentences.
- `{{RF_PLACEHOLDER:acceptance}}`: the stub marker for the worker's acceptance lines.
- `prompts/clickup-text-r2.md`: the prompt of a replacement text worker.
- `clickup-text-1`: the first text worker's id (`clickup-text-2` for a replacement).
- `<run id>-<worker id>.binding`: the guard's binding file beside a pointer (PLAN-DESIGN line 471).
- `guard/<worker id>.log`: the guard's decision log in the run folder (PLAN-DESIGN line 473).
- `install-changed`: `E-CLK-WORKER-STALLED` cause, an installed file changed during S3.
- `foreign-change`: `E-CLK-WORKER-STALLED` cause, a run or record file changed during S3.
- `no-output`: `E-CLK-WORKER-STALLED` cause, the stub was not filled.
- `guard-not-run`: `E-CLK-WORKER-STALLED` cause, the guard left no log line.
- `test_intake.py`: the test file for the S0 stop codes.
- `tests/skills/iteration_clickup/fixtures/recorded/`: the folder of scrubbed recorded responses.
- `FakeClickUp`: the fake transport shape, as in `tests/skills/test_clickup_claim.py` line 101.
- `Crash`: the test-only exception that stops a verb at a named point.
- `test_script_imports_only_standard_library`: existing test in `tests/skills/test_clickup_claim.py` line 561.
- `_retry_after`: existing helper of `clickup_claim.py`, lines 97 to 101.
- `_REPO`: existing repository pattern of `clickup_claim.py`, line 77.
- `ORCA_START_RE`: existing pattern in `tests/skills/test_coordinator_protocol.py` line 47.
- `check_templates_stub_first`: existing check in `tests/skills/test_coordinator_protocol.py` line 183.
- `check_usage_stop_after_activation`: existing check in `tests/commands/test_coordinator_command.py` line 62.
- `check_activation`: existing check in the same file, line 71.
- `check_boundaries`: existing check in the same file, line 83.
- `test_unattended_sections_match_the_listed_commands`: existing test in `tests/skills/test_worker_contract.py` line 1577.
- `_OTHER_COMMANDS`: existing set in `tests/core/test_how_we_work_routing_table.py` line 27.
- `_POST_REFRESH_ADDITIONS`: existing set in `tests/recommend/test_routing_refresh.py` line 37.
- `SCAN_ROOTS`: existing tuple in `tests/skills/test_turn_end_marker.py` line 25.
- `tests/commands/test_frontmatter_delimiters.py`: existing test that every command opens with `---`.
- `tests/skills/test_turn_end_marker.py`: existing test of the `DECISION NEEDED:` marker.
- `tests/skills/test_clickup_claim.py`: existing tests of the claim script.
- `tests/hooks/test_estimate_agent_guard.py`: existing guard test whose shape the parity test copies.
- `tests/skills/test_coordinator_protocol.py`: existing coordinator protocol test.
- `tests/commands/test_coordinator_command.py`: existing coordinator command test.
- `tests/cli/test_verify_sync_hooks.py`: existing sync test.
- `tests/agents/test_agent_frontmatter_policy.py`: existing agent pin test (not edited).
- `tests/skills/test_model_alias_policy.py`: existing model pin test (not edited).
- `tests/cli/test_install_hooks.py`: existing hook install test (not edited).
- `test_worker_preflight.py`: PLAN-DESIGN's planning-side preflight test (line 808), not built.
- `src/superclaude/cli/install_skills.py`: the installer module read for C-0's shipping question.
- `docs/developer-guide/contributing-code.md`: the contributor rule of R24.
- `ic-skill-rules-and-models.md`: the source of R1 to R24.
- `docs/designs/sc-closeout.md`: the existing design beside which this design's copy goes.
- `docs/user-guide/commands.md`: the user guide registration file.
- `CHANGELOG.md`: the changelog registration file.
- `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`: the developer guide registration file.
- `src/superclaude/core/HOW-WE-WORK.md`: the routing guide that gets one row.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`: the byte copy of the routing guide.
