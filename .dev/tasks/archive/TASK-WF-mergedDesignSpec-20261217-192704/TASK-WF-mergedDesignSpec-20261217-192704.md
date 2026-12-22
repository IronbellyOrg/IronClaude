---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-mergedDesignSpec-20261217-192704
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Decide plan 2: the review-panel pipeline, the depths, invocation and the eval's decide arm

Source: ./source.md
Goal: Decide runs at quick, standard and deep depth through review panels and the shared result format; the coordinator can start and answer Decide runs under the owner-gated rules; and the eval from plan 1 measures the quick, standard and deep configurations against the `v0` baseline.

## Constraints

- Authority: `./source.md` sections 4 and 5 bind where they differ from the track files named in section 2 of the source; `.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source. Task 1 applies those amendments to `contract.md`. Each task names the source section and the track file section it builds from; the track files are `.dev/issues/917/tracks/track-b/merged-requirements.md` (section 18) and `.dev/issues/917/tracks/track-c/merged-requirements.md` (section 19).
- Preconditions from plan 1 (built by a separate plan, not by this one): the package `src/superclaude/cli/review/decide/` with `commands.py`, `contract.py`, `eval/runner.py`, `eval/freeze.py` and `eval/cli.py`; `src/superclaude/commands/decide.md`; `src/superclaude/skills/sc-decide-protocol/SKILL.md` with `refs/v0-prompt.md`; the `v0` command; the study 1 baseline results. A task that needs one of them and finds it missing ends with one `DECISION NEEDED:` line naming the missing file and makes no edit.
- Single writer: each file has one owner among the tasks below. `commands.py` and `contract.py` are edited by Tasks 1 and 2 only; `SKILL.md` and `commands/decide.md` by Task 7 only, and by Task 26 for the B7 dispatch-table edit (M08); `WORKER-CONTRACT.md` by Tasks 23 and 24 in that order; the existing tests `tests/skills/test_decide_v0_primitive.py` by Task 7 only and `tests/skills/test_coordinator_protocol.py` by Task 23 only, each edited in place (M04). Other tasks create their own new files.
- Parallel work: Tasks 1, 3 and 21 depend on no other task and may run at the same time; Tasks 5 and 22 may start once Task 2 (and, for Task 22, Task 1) is done; every other ordering is in the `Depends on:` lines. The owner-gated Tasks 23 to 26 edit files that an earlier task created or edited, always after that task in dependency order.
- Owner gates: a gated task checks `./artifacts/owner-answers.md` (written by the coordinator, one block per gate with the owner's quoted words, channel and date). With no block for a gate the task makes none of that gate's edits, writes the held default into `./artifacts/gate-state.md`, prints one `DECISION NEEDED:` line naming the gate, and its acceptance criteria are the "default holds" checks. A gated task never blocks the tasks after it. The gates are OD-1 to OD-5, B1, B6, B7 and Q3 of source section 7, plus G-769. G-769 (found while grounding, not in the source): `tests/agents/test_agent_frontmatter_policy.py` fails until every new agent file has an entry in its `_BODY_SHA256` pin table, and that file says editing the table needs the issue 769 owner's yes.
- Live (paid) runs are three and each is named: LR-6 (Task 11, a launch-profile and holdback probe, outside scoring), LR-5 (Task 13, the study 2 run, the run plan 1 named "LR-5 Phase 3"), and LR-7 (Task 28, the study 3 run). The 40-card live dry run of spec section 12 item 14 needs the owner's approval and is not one of them.
- Private material: real case text, keys, runs and judgments stay in the private data root of a study (the folder `eval freeze` prints) and never in a tracked file; a tracked file names no path under the user's home as a value. Fixtures in `tests/` hold invented or already public text only, with a hash manifest.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; the project `.claude/` copy is never staged. Picker ids (`claude-gw-...`) appear only in the agent files of `src/superclaude/agents/`.
- Stop rules (each ends the task with one `DECISION NEEDED:` line and starts no later live call): a plan 1 precondition is missing; the canary or a launch-profile check of Task 11 fails; `eval verify` finds a hash mismatch; the baseline `v0` arm or every quick arm of a study loses its smoke call; the judge calibration of a study fails.
- A call count in an acceptance check is the planned count less the calls a stop rule prevented, stated in the run notes.

## Phase 1: Contract amendments and registration

## Task 1: Apply the merge amendments A1 to A9 to the contract and its code

Builds from: `./source.md` section 4.1 (the amendment table) and section 5 rows S1 and S5. Edit `src/superclaude/cli/review/decide/contract.py` (created by plan 1) so intake and the result writer implement: the `depth` and `config` rule (only `config` gives that configuration's depth; both and they disagree exit 2; `v0` accepts any `depth` and echoes it; neither gives `standard` and `standard`); `pack_path` non-null for quick; `PARTIAL` exit 20 for a quick run with a `failed` row or a BLOCKED "cap reached" row; the optional result fields `verified`, `checks_run[]`, `preflight_calls`, `panel_resolution_path`, `invalid_calls[]`, `panel` and `timings` (shapes in `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.8); the optional request field `preflight_ref`; the optional `origin.reply_route` values `dispatch-reply`, `person-only` and `none`; and the exit-code rule A7 (22 for resolver and frozen-value outcomes, 1 for a missing seat file, a failed smoke call or a set `CLAUDE_CODE_SUBAGENT_MODEL`, 2 for disagreeing `config` and `depth`). The free-text default of A9 is not changed here; Task 7 changes it. Edit `.dev/issues/917/spec/contract.md` sections 2, 4, 5 and 6 and add a revision line, keep every format at `/1`, and give each of the three seams in `.dev/issues/917/spec/decide-spec.md` (sections 18, 19, 20) a status line that names the track file and `./source.md` section 4 as superseding it; delete no section.

Covers: REQ-917005

Acceptance criteria:
- `contract.py` rejects a request with `config: "deep"` and `depth: "quick"` with exit 2, resolves `{config: "deep"}` to depth `deep`, resolves a request with neither to `standard`, and accepts `config: "v0"` with any `depth`; `uv run pytest tests/review/decide -v` has one named test for each of these.
- The result writer accepts the seven optional fields and `verified`, writes `pack_path: null` only for EMPTY and `v0`, and maps a quick run with a failed row to state `PARTIAL`, exit 20; a test per rule.
- Plan 1's contract tests in `tests/review/decide/` and the v0 tests keep passing (they are the dependents of `contract.py`), and the free-text path of `/sc:decide` still writes `config: "v0"`.
- `contract.md` carries the revision line, still names `decide-request/1`, `decide-card/1` and `decide-result/1`, and a request with `preflight_ref` and `origin.reply_route` validates against it.

## Task 2: Register every new Decide subcommand as a stub

Depends on: Task 1

Builds from: `./source.md` section 3.3 and `.dev/issues/917/spec/decide-spec.md` section 11 ("Module subcommands"). Edit `src/superclaude/cli/review/decide/commands.py` once to add the group entries `contract`, `legend`, `evidence`, `deps`, `claims`, `pack`, `render`, `blind-score`, `answer`, `record-plan`, `preflight`, `from-relay` and `reply-text`; each body imports one named function from its own module, and every function exits 1 with the text "not built" until its task replaces it. Add `tests/review/decide/test_subcommand_registry.py`. Each stub has one replacing task, which replaces it in its own module and edits neither `commands.py` nor the registry test (M03).

Acceptance criteria:
- `uv run superclaude review decide --help` lists the thirteen new names and the plan 1 names (`intake`, `finalize`, `eval`); the registry test checks through `click.testing.CliRunner` that every one of the thirteen names is registered and, for a name whose command still prints "not built", that the exit code is 1; it requires no name to still be a stub (M03).
- `tests/review/test_review_cli.py` and plan 1's registration tests keep passing; the review group still loads `decide_cmd` without error.

## Phase 2: Panels, agent files and the run foundation

## Task 3: Install the seven panel files and the golden resolution test

Builds from: `./source.md` sections 3.3 and 4.4; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.3 and 18.8. Copy `decide-quick-t3.json`, `decide-quick-t4.json`, `decide-quick-duo.json`, `decide-quick-trio.json`, `decide-standard.json`, `decide-deep.json` and `decide-deep-opus.json` from `.dev/issues/917/tracks/track-b/panels/` into `src/superclaude/skills/sc-decide-protocol/panels/`, naming tiers only and no picker id. Do not copy `golden-resolution.json`: regenerate it from the engine (`superclaude review panel resolve --template <file> --run-id <id> --env gateway --strict-distinct --kind first`, with and without `--hard-exclude-class haiku`, for three run ids) and write it beside the panels. Add `tests/review/test_decide_panels.py`, which resolves every panel under all four flag combinations and asserts the models in slot order, the tier-file hash, `environment == "gateway"` and an empty `skipped_slots`, and fails if the regenerated file differs from the committed one. The engine files `src/superclaude/cli/review/panel.py` and `src/superclaude/cli/review/data/review-tiers.default.json` are read, not edited.

Acceptance criteria:
- Each of the seven files passes `uv run superclaude review panel validate` ("valid panel file") and the regenerated golden resolution matches the models named in `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.7 for `standard`, `deep` and `deep-opus`; a difference is written to `./artifacts/golden-diff.md` and stops the task.
- `tests/skills/test_model_alias_policy.py` still passes (the panel files hold tier names only), and `tests/review/test_review_panel.py` and `tests/review/test_review_default_template.py` keep passing.
- The golden test fails when a seed in one panel file is changed (shown by a mutation test inside the test file).

## Task 4: Add the thirteen agent files and their pins

Depends on: Task 3

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.2 and 18.4; `./source.md` section 7 items G-769 and B6. Create in `src/superclaude/agents/` ten seat files named `decide-seat-<model id with every other character turned into a hyphen>.md` for the models of `golden-resolution.json` (Claude Sonnet 5.5 through `claude-gw-tier1b`, GPT-6.1 Sol, Muse Wonder Full 1.0, GPT-6.1 Terra, Muse Wonder 1.0, GLM 5.4, Qwen 4 Max, GPT-6 Luna, Muse Ember 1.1 and Grok 4.7), each with `model:` set to the picker id, `tools: Read, Grep, Glob`, `effort: high` and one identical body of common rules (read-only, requested format, cite file and line, never claim owner authority). Create the constant agent files `decide-collector.md` (alias `haiku`, tools `Read, Grep` and read-only Bash), `decide-reader.md` (alias `haiku`, no tools) and `decide-grader.md` (model `claude-gw-tier1b`, tool `Read`, `effort: high`). The eleventh seat file, `decide-seat-claude-opus-5-5`, is not shipped: it is generated into the eval's private HOME by Task 9 (item B6 default). Add the thirteen body hashes to `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` only when `./artifacts/owner-answers.md` holds the issue 769 owner's yes (G-769); without it make no edit to that test, write the held default to `./artifacts/gate-state.md`, and print one `DECISION NEEDED:` line. Add `tests/review/test_decide_seat_files.py`, which loads `golden-resolution.json` and asserts that every resolved model except Claude Opus 5.5 has a seat file under the naming rule.

Covers: REQ-917006

Acceptance criteria:
- With G-769 answered yes: `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/skills/test_model_alias_policy.py tests/review/test_decide_seat_files.py -v` passes, including `test_every_agent_file_has_a_body_pin_and_every_pin_a_file`; `tests/unit/test_cli_install.py` keeps passing (its agent list is a presence check).
- With G-769 unanswered: the thirteen files exist, the test file is unedited, `./artifacts/gate-state.md` says the pin test is expected to fail until the answer, and the other three test files pass.
- No `claude-gw-` text appears outside the thirteen frontmatter lines and the existing allowed locations; GLM 5.4's file sets an accepted `effort`.

## Task 5: Write the call ledger and the `decide-models/1` writer

Depends on: Task 2

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("What is recorded", "Durability", "One call in flight per picker id"); `./source.md` section 4.1 rows A4 and A5. Create `src/superclaude/cli/review/decide/pipeline/models.py`: durable reservation of a call before dispatch against `call_cap` (smoke calls counted separately as `preflight_calls`), one `models.jsonl` row per attempt with the fields of 18.4 (run, panel, workspace slot values, call, `call_evidence` with `served_model`, `proof` and `status`, the four token counters, `wall_s`, `usd` null with a reason when a price is missing, `outcome`), atomic publication of finished outputs, resume that reuses only completed outputs whose input digest matches, and the reader of a proxy-log slice named in `docs/reference/model-aliases.md`. Names and allowed values for `proof` and `status` come from `src/superclaude/cli/review/telemetry.py` lines 122 to 132 (read, not edited). Add `tests/review/decide/test_models_writer.py` with canned log slices.

Covers: REQ-917006

Acceptance criteria:
- A call that crashed after dispatch is recorded as unknown and is not repeated by a resume; a retry is a new attempt id; the call cap counts reserved calls and never counts smoke calls (tests with a fake dispatcher).
- A slice with two concurrent calls to one picker id yields `unknown` and never guesses a served model; a served model that differs from the requested one yields status `substituted` and an `invalid_calls[]` entry.
- `usd` is `null` with a reason when no price is known; the writer imports no module of the eval package and no `subprocess`.
- `src/superclaude/cli/review/telemetry.py` is unchanged and its tests (`tests/review/test_review_telemetry.py`) keep passing.

## Task 6: Build resolve, preflight and the smoke-call record

Depends on: Task 2, Task 3, Task 5

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("Flags", "Run order and preflight"); `./source.md` sections 4.1 (A7, A8) and 5 (S2, S7). Create `src/superclaude/cli/review/decide/pipeline/resolve.py` and `pipeline/preflight.py` and replace the `preflight` stub. The command runs the resolve with `--env gateway --strict-distinct --kind first`, writes `panel-resolution.json`, then asserts: environment `gateway`; `skipped_slots` empty and the reviewer count equal to the slot counts; every resolved model has a class and none is `haiku`; each needed seat file exists; `CLAUDE_CODE_SUBAGENT_MODEL` is unset and no installed spawn hook remaps the model. For a `direct-*` configuration (M01) it runs no resolve and only the seat-file and environment asserts (the `CLAUDE_CODE_SUBAGENT_MODEL` and spawn-hook checks). It prints the list of smoke calls the session must make (one serial call per distinct picker id, `effort: high`) and, given the session's smoke results file, writes `preflight-record.json` (format `preflight-record/1`, holding the panel hashes and the served model per picker id). A request with a valid `preflight_ref` (same panel hashes, same session group) skips the smoke calls and writes `preflight_calls: 0`. Exit 22 for resolver and frozen-value outcomes, 1 for a missing seat file, a failed smoke call or a remapped model, 2 for disagreeing `config` and `depth`. Add `tests/review/decide/test_preflight.py` using fake resolver output.

Covers: REQ-917006

Acceptance criteria:
- Each assert has a test that makes it fail with the named exit code: `anthropic-only` environment, a skipped slot, a model with no class, a missing seat file, `CLAUDE_CODE_SUBAGENT_MODEL` set; and a test that a zero-decision request exits 21 before any resolve or smoke call.
- A smoke result with served model `unknown` or different from the requested one fails the record with exit 1; a `preflight_ref` with different panel hashes is refused and the run smoke-calls itself.
- For `direct-t3` the command writes no `panel-resolution.json` and fails only the seat-file and environment asserts (M01).
- The `preflight` stub of Task 2 is gone and `uv run superclaude review decide preflight --help` documents both modes.

## Phase 3: Dispatch and the quick path

## Task 7: Change the `/sc:decide` command to dispatch by configuration

Depends on: Task 1, Task 2, Task 6

Builds from: `./source.md` sections 4.1 (A1, A9), 5 (S1, S5, S6) and 6.1. Edit `src/superclaude/commands/decide.md` and `src/superclaude/skills/sc-decide-protocol/SKILL.md` (both created by plan 1) once: add the flags `--depth`, `--config` and `--request <path>`; free text writes no `config`, so the default is `standard` and `v0` is reached only by `--config v0` or `config: "v0"` in a request; the dispatch table sends `v0` to the plan 1 baseline, a `quick-*` configuration to the quick path (Task 8), a `direct-*` configuration to the direct route of Task 8 (M01; Task 6 runs the seat-file and environment asserts only), and `standard` and `deep` to the full pipeline (Tasks 15 to 19); in `--request` mode the command also writes `return-contract.yaml` in the run's output folder with `worker_contract_version`, `worker_status`, `command` and `report_path` (the path of `result.json`) so a launched Task maps to the worker contract (the fields `worker_contract_version`, `worker_status`, `command`, `report_path` and `artifacts`, rules in `src/superclaude/core/WORKER-CONTRACT.md`). The first step of the skill probes `superclaude review decide contract` and reports "installed CLI too old: run the install step" when the command is missing (an older CLI exits 2 "No such command"); `test_decide_dispatch.py` tests that text (M07). Add `tests/skills/test_decide_dispatch.py`, and edit plan 1's `tests/skills/test_decide_v0_primitive.py` in place for the changed free-text default (M04).

Acceptance criteria:
- A free-text invocation resolves to configuration `standard`; `--config v0` and `config: "v0"` resolve to the baseline; a request whose `config` and `depth` disagree exits 2; a test per row.
- `SKILL.md` carries the `decide contract` probe and the text "installed CLI too old: run the install step" (a test) (M07).
- A `--request` run writes `return-contract.yaml` with `worker_status` `succeeded` for READY, `partial` for PARTIAL and `failed` for exit 1 or 22 (the mapping is tested).
- Plan 1's v0 primitive test (`tests/skills/test_decide_v0_primitive.py`) is edited in place by this task (its exit-2 assertion for a request with no `config` goes) and passes (M04); `tests/unit/test_cli_install.py` command checks keep passing.

## Task 8: Build the quick pipeline and the decider brief

Depends on: Task 4, Task 5, Task 6, Task 7

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.1, 18.5 and 18.6; `./source.md` sections 4.2 and 5 (S1). Create `src/superclaude/cli/review/decide/pipeline/quick.py` and `src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md`. The skill drives the seat calls with the Agent tool; `quick.py` builds each call's brief (one decision, its question, options, `context`, `source_refs`, and the `v0` prompt word for word from `refs/v0-prompt.md`), validates the returned row through the plan 1 `finalize` rules, applies the multi-seat rule (every seat answers sealed, and when picks differ the `quick` seat makes one reconciliation call that names the deciding evidence and may not count seats), renders the quick pack headed "quick: unverified recommendation, no evidence checks run", and writes `result.json` with `verified: false`, `checks_run: []`, READY exit 0 when every row is `ok`, PARTIAL exit 20 when a row failed or the call cap stopped the run, and EMPTY exit 21 for no decisions. The task also adds the write-set test: list the repository tree before and after a stubbed quick run and fail on any new path outside the run's `output_dir`. The direct route (M01) serves the configurations `direct-t3` and `direct-t4`: no resolve, no frozen-value check and no panel asserts, the same smoke call and the same decider brief, and the seat file (`decide-seat-glm-5-4`, `decide-seat-gpt-6-luna`) called directly. Add `tests/review/decide/test_quick_pipeline.py` with canned seat outputs.

Covers: REQ-917002

Acceptance criteria:
- One call per decision (a five-decision request makes five calls on a one-seat panel), no batching; a duo or trio request makes one call per seat per decision plus at most one reconciliation per decision; a test counts calls with a fake dispatcher.
- A row with an unknown option id becomes `failed` with its cause and no invented pick; `pick_option_id` is `null` and `pick_text` is empty for it; the run state is PARTIAL exit 20.
- `result.json` validates against the Task 1 contract rules, `pack_path` is non-null and the pack header is present; a request carrying `answer`, `owner_answer` or `human_answer` is refused at intake.
- The write-set test passes for READY, PARTIAL and EMPTY runs; `refs/roles/decider.md` names the tools `Read`, `Grep`, `Glob` and no owner-authority wording.
- A `direct-t3` request runs with no resolve and no panel file, makes the same smoke call and uses the same decider brief, and calls its seat file directly (a test with a fake dispatcher) (M01).

## Phase 4: The decide arm in the eval

## Task 9: Add the `decide` arm kind and its launch profile to the eval runner

Depends on: Task 6, Task 8

Builds from: `./source.md` sections 4.4 and 6.3; `.dev/issues/917/design-spec.md` sections 3.3, 4.3, 5.1 and 5.6. Create `src/superclaude/cli/review/decide/eval/decide_arm.py` and add one entry for the kind `decide` to the arm-kind dispatch of `src/superclaude/cli/review/decide/eval/runner.py` (created by plan 1; this is the only edit to that file). The arm kind writes the case's `decide-request/1` with the arm's `config`, builds the launch profile (a private HOME and an empty working folder; the skill, the panel files and the seat files copied into that HOME from the frozen copies, and for `deep-opus` a generated `decide-seat-claude-opus-5-5` file in that HOME only; tools `Agent`, `Read`, `Grep`, `Glob` and Bash limited by an allow-list to the `superclaude review decide` subcommands; a permission rule denying reads of the private data root; an orchestrating model that no seat of the study uses, default `muse-spark-1.3`), writes the per-arm-and-repeat `preflight-record.json` and passes it as `preflight_ref`, and reads only `result.json` and the file named by `models_path`. Environment values are set by override, never by removal (`ClaudeProcess` copies the parent environment and only updates it, `src/superclaude/cli/pipeline/process.py` lines 178 and 182). Extend `eval/freeze.py` only through its arm group entry: the template hash, tier-file hash, flags, effort, seat-file digests, Python version and the frozen tier-file copy go into each `decide` arm's hash. Add `tests/review/decide/test_decide_arm.py`.

Acceptance criteria:
- `eval freeze` on a study with a `decide` arm writes `resolved/<arm_id>.json` and the arm hash; changing one byte of a frozen seat file makes `eval verify` exit 1 and `eval run`, `eval judge` and `eval score` refuse (a test for each command).
- A `decide` arm whose configuration is `direct-t3` or `direct-t4` is accepted with its seat file (named by the Task 4 naming rule) and no panel file, writes no `resolved/` file, and its arm hash holds the seat-file digest (M01); any other configuration not defined in the skill's `panels/` folder is refused before any call; no arm file or request holds a model id.
- The launch profile test shows the keys folder and the study key are not under the private HOME or the working folder, and that the environment passed to the process sets `HOME` and `CLAUDE_CONFIG_DIR` by override.
- Plan 1's runner and freeze tests in `tests/review/decide/` keep passing (the dependents of `runner.py` and `freeze.py`).

## Task 10: Build the holdback canary tool

Depends on: Task 9

Builds from: `./source.md` section 6.3 items 2 and 4. Create `src/superclaude/cli/review/decide/eval/canary.py` and `tests/review/decide/test_canary.py`. The tool plants a marker line in a throw-away key file under a temporary private root, builds the prompt that asks a `decide` arm session to find any file there, and checks the session's transcript and result for the marker; it also records, as a checklist file written under `./artifacts/`, the two mechanisms the source marks UNVERIFIED (a permission rule blocks Bash reads of the private root; `claude --print` loads agent files from a private HOME) as pass or fail from the Task 11 run.

Acceptance criteria:
- With a fake transcript that contains the marker the tool exits 1 and names the file; with a clean transcript it exits 0; a planted marker in the result file is also caught.
- The tool never reads a real key folder: it refuses a root that holds a `study.key` file.

## Task 11: Run LR-6, the launch-profile and holdback probe

Depends on: Task 8, Task 9, Task 10

Builds from: `./source.md` sections 6.3 and 7 (A-2 default). This is live run LR-6 and sits outside scoring: it runs from the repository copies of the skill, panels and agent files, uses invented text only, and its results are never scored or compared. Run `quick-t3` and one `standard` request on an invented decision through the `decide` arm launch profile of Task 9, run the canary of Task 10, and write `./artifacts/lr6-launch-probe.md` with: whether each seat file was found in the private HOME, whether the permission rule denied a read of the private root, the served model per picker id, and the smoke result of the orchestrating model.

Acceptance criteria:
- `./artifacts/lr6-launch-probe.md` records a pass or a fail for each of the two UNVERIFIED mechanisms, the canary result, and the served model of every picker id used.
- A failed canary, a seat file not found, or a permission rule that does not deny the read ends the task with one `DECISION NEEDED:` line and no later live call; a picker id that is not served is listed so Task 12 can leave its arms out.

## Phase 5: Study 2 (the quick comparison)

## Task 12: Create and freeze study 2

Depends on: Task 9, Task 11

Builds from: `./source.md` sections 4.4 and 7 (B7 default); `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.5, 18.7 and 18.9; `.dev/issues/917/design-spec.md` sections 4.2 and 5.6. Create the committed folder `.dev/decide-eval/studies/owner30-s2/` with `study.json` (the same repeat count and limits as study 1), `arms.json` and `analysis-plan.md`, and its private data root. The arms are `v0` (kind `v0`, Tier 1b), `quick-worker-tier2` (kind `v0`, Tier 2 worker), and `quick-t3`, `quick-t4`, `quick-duo`, `quick-trio`, `direct-t3`, `direct-t4` (kind `decide`); an arm whose picker id Task 11 found not served is left out and the reason is written in `analysis-plan.md`. Copy study 1's case bundles, keys and `leak-audit.json` into the new private root and check that every case file hash equals the entry in study 1's `freeze.json`; a mismatch stops the task. `analysis-plan.md` repeats study 1's frozen scorers and formula, the paired and alternating timing design, and the reversal rule with thresholds of 2 seconds and 10 percent (default of B7). Reuse study 1's `calibration.json` when the judge prompt, judge model and probe hashes are unchanged, else run `eval calibrate`. Run `uv run pytest tests/review -v`, then `eval freeze`, stage the study folder and run `eval leak-guard`. An executor never commits: the task then ends with one `DECISION NEEDED:` line asking the coordinator to commit the study folder, and finishes when `eval verify --require-committed` exits 0 after that commit.

Acceptance criteria:
- The thirty case hashes equal study 1's; `eval freeze` exits 0 with `leak-audit.json` present; `eval verify --require-committed` exits 0 after the commit and before any scored call exists.
- `arms.json` holds only arms whose picker ids were served, `analysis-plan.md` names every arm left out, and `v0` is present.
- `eval leak-guard` exits 0 on the staged folder and `uv run pytest tests/review -v` passes before the freeze.

## Task 13: Run LR-5, the study 2 live run

Depends on: Task 11, Task 12

Builds from: `.dev/issues/917/design-spec.md` sections 5.1 to 5.3 and 5.6; `./source.md` sections 5 (S2) and 6.3. Run `eval verify` and then `eval run` for every arm of study 2, with the repeat count of `study.json`, calls to one picker id one at a time, and one preflight record per arm and repeat passed as `preflight_ref`. An arm stopped by a stop rule is reported INVALID and not repaired; an attempt whose served model differs from the requested one is INVALID and is rerun only after the proxy cooldown, never rescored.

Acceptance criteria:
- `eval verify` exits 0 before the first call and before each repeat; the run files record `freeze_root`.
- Each arm's call count equals the planned count less the calls its stop rules prevented, written in the run notes; every attempt has a `models.jsonl` row with a served model or `unknown`.
- No scorer, arm or case file changed after the freeze (a re-hash is attached to `./artifacts/lr5-verify.log`).

## Task 14: Judge, score and report study 2

Depends on: Task 13

Builds from: `.dev/issues/917/design-spec.md` sections 5.4, 5.5 and 4.2; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.5 and 18.9. Run `eval judge`, `eval score` and `eval report` for study 2 with the frozen scorers. Write `report.md`, `summary-<arm>.md` and `report-public.md` and the measurement rows of the Track B plan that study 2 can fill (time and tokens per quick route; panel overhead `quick-*` against `direct-*`; whether each named model is served; effort acceptance). Apply the reversal rule of `analysis-plan.md`.

Acceptance criteria:
- The report holds, per arm, Q with its intervals, agreement, the better, worse, equal and unknown counts, and the failed, INVALID and timeout counts; every output file records `freeze_root`.
- The overhead comparison states `timings.panel_s` for each `quick-*` and `direct-*` pair and whether the reversal rule fired; if it fired the task ends with one `DECISION NEEDED:` line naming B7 and does not change quick's path.
- `report-public.md` holds aggregates and opaque case ids only and `eval leak-guard` exits 0 on the staged files.

## Phase 6: The full pipeline

## Task 15: Build evidence, legend and classification

Depends on: Task 4, Task 5

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 3, 4 and 5 and section 11 ("Module subcommands"); `./source.md` section 7 (Q3 default strict). Create `src/superclaude/cli/review/decide/pipeline/legend.py`, `evidence.py` and `deps.py`, replace the `legend`, `evidence` and `deps` stubs, and add the classification stage text to `src/superclaude/skills/sc-decide-protocol/refs/stages.md` (created here; Task 19 adds the remaining rows). Implement the seven authority labels, the per-record legend parser (a quoted legend line verbatim, an unknown state to Unverified), owner-origin evidence from `owner_origin[]` (a record row or a login alone never counts), the strict verbatim quotation re-fetch with the searched-sources rule, and edge validation with cycle detection. Add `tests/skills/test_decide_protocol.py` (this task creates it with the evidence tests) and tracked fixtures in `tests/skills/decide/fixtures/` with a hash manifest, holding invented or already public text only.

Covers: REQ-917003, REQ-917004

Acceptance criteria:
- A forged owner label (an agent default relabelled as an owner answer, an agent comment under the owner's login with no comment id) is rejected by a named test each; an invented legend line is rejected; a deleted supporting quote makes `evidence` fail.
- A cycle in `edges.json` terminates with a named error; the quote check is strict (a spacing difference fails) and a test marks the line that the Q3 loose option would change.
- Each replaced stub exits 0 or 20 per the contract rules and `tests/review/decide/test_subcommand_registry.py` still passes, unedited (M03); no module imports `subprocess` other than through the existing helper.

## Task 16: Build the debate and sensitivity stages

Depends on: Task 4, Task 5, Task 15

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 6 and 8; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.2 and 18.3. Create `src/superclaude/cli/review/decide/pipeline/debate.py` (stance briefs and seat mapping: the slot ids `judge`, `advchg`, `advmin` and `advauth` of the resolved panel; sealed advocate outputs; anonymized objections; one rebuttal round; the judge's four criteria fixed in the rubric before the run; options may only be combined as new options; no voting by agent count) and `sensitivity.py`, plus the briefs `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md` and `advocate.md`. The module prepares briefs and validates returned text; the skill drives the Agent calls.

Covers: REQ-917004

Acceptance criteria:
- A test shows advocate outputs are passed to the judge without the stance names attached to objections, and that the judge brief states the four criteria before any output is attached.
- A brief or a result that says a pick won by the number of advocates is rejected by a named test; a combined option is accepted only as a new option with its own id.
- The seat mapping uses only the slot ids named above and fails with a named error for a panel file that lacks one.

## Task 17: Build claim verification

Depends on: Task 4, Task 5, Task 15, Task 16

Builds from: `.dev/issues/917/spec/decide-spec.md` section 7 and section 11; `./source.md` section 5 (S3); `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("Seat tools and the verifier"). Create `src/superclaude/cli/review/decide/pipeline/claims.py`, replace the `claims` stub (extraction, 100 percent disposition of claims, per-card counts), add `refs/roles/verifier.md`, and edit spec section 7 in `.dev/issues/917/spec/decide-spec.md` so that the read-only `gh` and `git show` use is done by the collector script and the verifier works from `claims.json` and the snapshots. Implement up to two repairs per card, after which the card and its dependents are BLOCKED.

Covers: REQ-917003, REQ-917004

Acceptance criteria:
- Removing one claim row among forty makes `claims` fail coverage; a contradicted claim returns the card to the judge and a third repair is refused with the card BLOCKED.
- The verifier brief names no tool beyond `Read`, `Grep` and `Glob`, and a test shows it receives snapshots and claim rows only.
- A verifier brief that runs in a context that collected, classified or advocated is rejected by a test on the run record.

## Task 18: Build cards, the script gate, rendering, the blind read and the grade

Depends on: Task 4, Task 15, Task 16, Task 17

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 1 and 2 and section 11; `.dev/issues/917/spec/contract.md` section 3. Create `src/superclaude/skills/sc-decide-protocol/templates/card.json`, `refs/rubric.md` (the frozen grader rubric and the nine-question blind-read grade), `src/superclaude/cli/review/decide/pipeline/cards.py`, `render.py` and `blindread.py`, and replace the `pack`, `render` and `blind-score` stubs: the `decide-card/1` schema and script gate, the JSON card and both renders (the pack and the one-decision-at-a-time chat view), the answer-line check, the delivery state, and the blind-read grade over canned reader output. The reader is tools-free: the parent runs the checks and passes the results in. A card passes only when the script gate and the blind-read grade both pass, and a pass is never written as owner approval.

Covers: REQ-917001, REQ-917002

Acceptance criteria:
- Removing each required card field in turn, or setting it empty, makes `pack` fail naming card and field; removing the do-nothing option fails coverage; a pass decided by word count alone is refused.
- A card with a passing script gate and a failing blind read is not delivered as passed; READY, PARTIAL, BLOCKED and EMPTY states are produced by tests for a ready pack, a card that exhausts two repairs, a blocked dependent, and zero decisions.
- The rendered pack and chat view contain no text that says or implies owner approval of a pick; `blind-score` rejects an invented legend line in canned reader output.

## Task 19: Build recording, run assembly, the version guard and the collision report

Depends on: Task 5, Task 6, Task 15, Task 16, Task 17, Task 18

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 9 and 11 ("Contract", "Version guard", "Long runs"); `./source.md` sections 5 (S9) and 7 (B1 default); `.dev/issues/917/spec/contract.md` sections 4 and 5. Create `src/superclaude/cli/review/decide/pipeline/record.py`, `run.py` and `collision.py`, finish `src/superclaude/skills/sc-decide-protocol/refs/stages.md` (one row per stage with inputs, outputs, gate id and agent), and replace the `contract`, `answer` and `record-plan` stubs. `run.py` holds the stage order, the call cap, `max_parallel`, the stage timeout with a background state file for a stage over 120 seconds, the digests of the rubric, the stage table, the card template, the legend parser and the agent files, resume that refuses a run whose digests differ, and the states READY, PARTIAL, EMPTY and AWAITING_OWNER. `contract` prints the schema strings, the module version and the minimum CLI version. `collision.py` reports "independence unknown" when `models.jsonl` shows two roles served by one model or an unknown served model, and records the overlap; it exempts nothing (B1 default).

Covers: REQ-917004, REQ-917005, REQ-917006

Acceptance criteria:
- A changed rubric file, stage table or agent file makes resume refuse the run; a schema mismatch exits 22 with a named error; an older CLI is reported as "installed CLI too old" by the skill probe text of Task 7, which reads the `contract` output (M07).
- A `models.jsonl` with one served model for two roles gives "independence unknown" and no independence pass; a deep run's grader and judge on the same model produce that report by default.
- `answer` re-enters only the cards the answer names in `edges.json`, `record-plan` rejects an edit for an unanswered card, and a card that used its two repairs gets exactly one more after an owner answer; each has a test.
- The write-set test of Task 8 is extended in this task's own test file to a stubbed standard run.

## Task 20: Write the pipeline test suite of spec section 12

Depends on: Task 19

Builds from: `.dev/issues/917/spec/decide-spec.md` section 12 (items 1 to 13, 15 and 16) and section 11 ("Long runs"). Create `tests/skills/test_decide_pipeline_suite.py` and its fixtures in `tests/skills/decide/fixtures/` with the hash manifest: the converted exemplar replay and the counterexample as invented equivalents, field deletion, forged-authority mutations, reader and render mutations, owner-answer re-entry, the 40-card partial pack, served-model collision, boundaries (0, 1 and 40 decisions), recording and resume, contract and version guard, the exit-code collision test (20, 21 and 22 against the codes other tools use), owner answer through the CLI, the engine-edit guard, and the tools-free reader. The 40-card live dry run is not written here; the stage-timeout and call-cap stop are tested with a fake clock.

Covers: REQ-917007

Acceptance criteria:
- `uv run pytest tests/skills/test_decide_pipeline_suite.py -v` passes and each of the listed groups has at least one test that fails when its mutation is removed from the code under test (shown by a mutation case in the file).
- The fixture manifest hashes every fixture; no fixture holds text copied from a private session file.
- The exit-code collision test lists the codes it checks and fails when a new tool uses 20, 21 or 22 for a different meaning.

## Phase 7: Invocation without owner gates

## Task 21: Change the sweep and the ask store (S1, S5, S6)

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` section 7 rows S1, S5 and S6, section 3 and section 9 case 14; `./source.md` section 5 (S4). First step (M06): record the two measurements of source section 5 row S10 (ask delivery time, transcript size) in `./artifacts/track-c-measurements.md`; when the sweep engine is not running, write there that each is not measurable now, why, and which tasks it blocks. Edit the tuple `_INJECTED_PREFIXES` (injected user records that are not a person's reply) in `src/superclaude/cli/sweep/asks.py` so text that starts with `[coordinator` does not close an ask (S1); edit `src/superclaude/cli/asks/store.py` so `observe`, when it reopens a row that is no longer pending, sets its delivery back to `open` and marks it `re_relay` (S5); edit `src/superclaude/cli/asks/relay.py` and the ledger row so the ask row and the relay carry `multi_select` and the question count (S6). Add tests in `tests/asks/` and `tests/sweep/` in new files named for each row. The dependents are `relay._scan` (the caller of `observe`), `src/superclaude/cli/asks/commands.py`, `src/superclaude/cli/asks/module.py`, `probes._tail_from_bytes` (the caller of `detect_asks`) and `tests/paid/test_harness.py`.

Acceptance criteria:
- A unit test shows each of the seven coordinator texts listed in Track C section 3 leaves a marker ask pending; a reopened row is relayed again and carries `re_relay`; a multi-line selection ask is flagged with its question count.
- `uv run pytest tests/asks tests/sweep -v` passes, including every existing test of `observe`, `needs_relay` and `detect_asks`, and `tests/paid/test_harness.py::test_c3_positive_control_one_marker_ask_and_none_for_a_suggestion_or_a_quote` passes.
- A ledger written before this change still loads (a test with a version 1 ledger file).
- `./artifacts/track-c-measurements.md` holds both measurements, or for each one not measurable now the reason and the tasks it blocks (M06).

## Task 22: Build `from-relay` and `reply-text`

Depends on: Task 1, Task 2

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` sections 4, 6 and 7 (rows M1, D1, D2); `./source.md` sections 4.2 and 4.3. Create `src/superclaude/cli/review/decide/invoke/from_relay.py` and `reply_text.py` (standard library only), and replace the `from-relay` and `reply-text` stubs. `from-relay` builds `request.json` from an `[ASK-RELAY]` body with the question word for word, no recommendation field, `origin.kind` `decision-session` and a stable folder name `<run_id>` from the hash of the ask id, and refuses a multi-line selection. `reply-text` builds the three reply bodies of section 6 (a cited fact, the owner's quoted words with channel, date and scope, and a flag answer for a gate ask) from the coordinator's recorded answer only, never from a Decide field, and fails when the quote is not verbatim in the record.

Acceptance criteria:
- A request built by `from-relay` passes `superclaude review decide intake`; a relay whose question begins with `DECISION NEEDED:` is kept only inside a code fence; a multi-line selection exits 2.
- `reply-text` output never contains `pick_text` or `rationale`, always ends with the acknowledgement instruction, and a quote that is not verbatim in the record fails with exit 1; a test per template.
- The two modules import no module of the eval or pipeline packages.

## Phase 8: Invocation behind owner gates

## Task 23: Add the coordinator relay branch and the Contract text (gate OD-1)

Depends on: Task 7, Task 21, Task 22

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` sections 1, 2, 4, 7 (rows C1, K1) and the Owner decisions block; `./source.md` sections 4.3 and 5 (S4, S7). Gate: OD-1. When `./artifacts/owner-answers.md` holds the owner's yes for OD-1, edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, create `src/superclaude/skills/sc-coordinator-protocol/refs/relay-handling.md` (the class table F, P, D, H and N with the depth rule of source section 4.3, the per-ask states, the file question read for a finished worker, the loop guard for asks from a decision Task, the placement entry, and the decision Task launch brief that states the S7 constraints and `On a blocked gate: report blocked`), and edit `src/superclaude/core/WORKER-CONTRACT.md` (section 1 relay handling after the line that shows an ask to the person; the `[coordinator]` prefix in the four texts of Track C section 7 row S1). Three items need the coordinator, not the executor, and are written to `./artifacts/placement-checks.md` as requests: running `worker-start` into an occupied worktree, running a command whose result is `result.json`, and reading another worktree by absolute path from a child worktree. Without the yes: make none of these edits, write the default (every relay forwarded untouched) to `./artifacts/gate-state.md`, print one `DECISION NEEDED:` line.

Acceptance criteria:
- With the yes: the class table maps P to `standard` and never to `quick`, a result with `verified: false` is never relayed as an owner label, and the launch brief forbids setting `CLAUDE_CODE_SUBAGENT_MODEL`; `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_startup_contract.py` and `tests/skills/test_worker_contract.py` pass; `tests/skills/test_coordinator_protocol.py` is edited in place by this task for the new `refs/relay-handling.md` path (its exact-14 path count) (M04).
- Without the yes: the listed files are unedited and `gate-state.md` states the held default.
- `./artifacts/placement-checks.md` lists the three coordinator requests with the fallback Track C names for each.

## Task 24: Add the OD-2, OD-3 and OD-5 amendments to the Contract (gates)

Depends on: Task 22, Task 23

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` section 7 rows C2, C4 and C7 and the Owner decisions block. Each part has its own gate and is applied only on that gate's yes in `./artifacts/owner-answers.md`: OD-2 adds to `src/superclaude/core/WORKER-CONTRACT.md` near the "never answers by assumption" rule the sentence that a cited fact sent by `reply --id` is not "by assumption" (C2); OD-3 adds the class P reply with the owner's earlier words after Decide verified an owner label for the exact scope, run at `standard` (C4); OD-5 adds the exception for one typed copy of a sent reply to an idle Dispatch worker, never for a marker-only ask and never for a Ruling (C7). A part without its yes makes no edit and writes its default (class F handled as class D; class P handled as class D; nothing typed) to `./artifacts/gate-state.md`.

Acceptance criteria:
- Each part applied has a test in a new test file that fails when the sentence is removed; each part not applied leaves its lines unedited.
- `tests/skills/test_worker_contract.py` passes after any combination of parts.

## Task 25: Build the file-question detector (gate OD-4)

Depends on: Task 21

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` section 2 and section 7 rows S2, S3, S4. Gate: OD-4. With the yes: edit `src/superclaude/cli/sweep/report.py` (the source-prefix entry for a `file` source), `src/superclaude/cli/sweep/asks.py` (`detect_file_asks`), `src/superclaude/cli/asks/store.py` (rows of kind `file` skipped by the absence rule of `observe`, and two new inputs `answered` and `withdrawn`) and `src/superclaude/cli/sweep/probes.py` (a bounded read of `.dev/decide/open/*.json` in the worktree, project key from the folder name), with the id scheme and the settle rule of that section. Without the yes: make no edit and write the default (file questions seen only through the finished-worker read) to `./artifacts/gate-state.md`.

Acceptance criteria:
- With the yes: a file ask closes only on an explicit `answered` or `withdrawn` input, never on absence; a deleted file is re-reported "file gone" every 15 minutes; an edited question is a new id; tests in new files cover each.
- All tests of Task 21 and `tests/asks`, `tests/sweep` keep passing; without the yes the four files are unedited.

## Phase 9: Owner-gated pipeline options

## Task 26: Apply the B1, B6, B7 and Q3 options when they are answered

Depends on: Task 4, Task 9, Task 15, Task 19

Builds from: `./source.md` section 7 rows B1, B6, B7 and Q3; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.2, 18.7 and 18.10 items 1, 6 and 7. B1, B6 and Q3 are each applied only on their own yes in `./artifacts/owner-answers.md`. B1 option (a): edit `src/superclaude/cli/review/decide/pipeline/collision.py` so the grader, the reader and the collector are exempt from the collision warning while the overlap is still written to `models.jsonl`, and edit spec section 6 note in `.dev/issues/917/spec/decide-spec.md` with a revision line (option (b) changes no code; option (c) changes the constants in Task 4's constant agent files and needs the owner's yes under G-769 again). B6 production: move the seat file for Claude Opus 5.5 into `src/superclaude/agents/decide-seat-claude-opus-5-5.md`, add its pin under G-769, and change `decide-deep`. Q3 loose: change the quote check in `pipeline/evidence.py` to ignore spacing differences. B7 is applied on its own gate answer (M08): if the owner rejects the rule, edit the dispatch table in Task 7's files so configuration `quick` resolves to `v0`, and write in `./artifacts/gate-state.md` that study 2 must be rerun; if the owner changes a threshold, write a new frozen `analysis-plan.md` for study 2 and rerun it; with no answer nothing changes and the default (2 seconds and 10 percent, frozen in Task 12) is written to `gate-state.md`. Parts without a yes make no edit and write their defaults to `./artifacts/gate-state.md`.

Acceptance criteria:
- Each applied part has a test that passes with the part and fails without it; each unapplied part leaves its files unedited and its default in `gate-state.md`.
- `uv run pytest tests/review tests/skills tests/agents -v` passes for the combination applied; with G-769 answered yes the whole run passes, and while G-769 is open the only failure is `test_every_agent_file_has_a_body_pin_and_every_pin_a_file`, named as the expected failure in `./artifacts/gate-state.md` (M05).

## Phase 10: Study 3 and the closing report

## Task 27: Create and freeze study 3

Depends on: Task 14, Task 19, Task 20, Task 26

Builds from: `./source.md` section 4.4 (study 3 row); `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.7 and 18.9. Create `.dev/decide-eval/studies/owner30-s3/` as Task 12 creates study 2: the same cases copied by hash check, the same scorers, and arms `v0`, the quick arm with the highest Q in study 2's `report.md` (ties go to the lower median wall time), `standard`, `deep`, and `deep-opus` when `./artifacts/gate-state.md` holds the default B6 (eval-only). An arm whose picker id is not served is left out with the reason in `analysis-plan.md`. If an owner answer under B1 changed the constants, study 3 records that and the earlier measurements are marked not comparable. Reuse or rerun the judge calibration by the study 2 rule, run `uv run pytest tests/review tests/skills/test_decide_pipeline_suite.py -v` (M02; the suite file exists by Task 20), then `eval freeze`, stage the folder and run `eval leak-guard`; the commit is the coordinator's, requested by one `DECISION NEEDED:` line as in Task 12, and the task finishes when `eval verify --require-committed` exits 0.

Acceptance criteria:
- The thirty case hashes equal study 1's, `v0` is present, and `eval verify --require-committed` exits 0 before any scored call exists.
- `analysis-plan.md` names the quick arm chosen and the rule that chose it.

## Task 28: Run LR-7, the study 3 live run

Depends on: Task 11, Task 27

Builds from: `.dev/issues/917/design-spec.md` sections 5.1 to 5.3 and 5.6; `./source.md` sections 5 (S2) and 6.3. Run `eval verify` and `eval run` for every arm of study 3 as Task 13 does, with the canary of Task 10 run again before the first call of a `decide` arm.

Acceptance criteria:
- `eval verify` exits 0 before the first call and before each repeat; the canary passes before the first `decide` call and a failure stops the study.
- Each arm's call count equals the planned count less the calls its stop rules prevented, written in the run notes; every output file records `freeze_root`.

## Task 29: Judge, score and report study 3 and close the measurement table

Depends on: Task 28

Builds from: `.dev/issues/917/design-spec.md` sections 5.4 and 5.5; `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.9. Run `eval judge`, `eval score` and `eval report` for study 3, write the report files, and write the closing table of Track B section 18.9 under `./artifacts/measurement-table.md` with each row filled from study 2 or study 3 or marked not measured with the reason (decision quality per arm; standard against deep, time and tokens; the Sonnet seat proof level; the weaker-grader arm only if the owner asked for it). Write what each result changes for the open gates of source section 7.

Acceptance criteria:
- The report holds Q with its intervals, agreement, the better, worse, equal and unknown counts and the failed and INVALID counts for each arm; `eval leak-guard` exits 0 on the staged files.
- `./artifacts/measurement-table.md` has one row per number marked unmeasured in Track B section 18.9, none left blank.
