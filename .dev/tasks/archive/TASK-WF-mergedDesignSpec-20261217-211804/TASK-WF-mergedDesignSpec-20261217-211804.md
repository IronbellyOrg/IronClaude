---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-mergedDesignSpec-20261217-211804
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Decide plan 2: the review-panel pipeline, the depths, invocation, the eval's decide arm and the shadow phase

Source: ./source.md
Goal: Decide runs at quick, standard and deep depth through review panels and the shared result format; the coordinator can start and answer Decide runs under the owner's answers; the eval from plan 1 measures the quick, standard and deep configurations against the `v0` baseline; and the deployment and testing phase (shadow runs, a scoring table) has its recorder built and tested.

## Constraints

- Authority: `./source.md` sections 4 and 5 bind where they differ from the track files named in section 2 of the source; `.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source. Task 1 applies those amendments to `contract.md`. Each task names the source section and the track file section it builds from; the track files are `.dev/issues/917/tracks/track-b/merged-requirements.md` (section 18) and `.dev/issues/917/tracks/track-c/merged-requirements.md` (section 19). The owner's answers are in `.dev/issues/917/owner-direction-20261217-addendum-1.md` and `.dev/issues/917/owner-direction-20261217-addendum-2.md` (the owner's words are quoted verbatim in their appendices); where an addendum disagrees with a track file or an earlier text, the addendum wins.
- Preconditions from plan 1 (built by a separate plan, not by this one): the package `src/superclaude/cli/review/decide/` with `commands.py`, `contract.py`, `eval/runner.py`, `eval/freeze.py` and `eval/cli.py`; `src/superclaude/commands/decide.md`; `src/superclaude/skills/sc-decide-protocol/SKILL.md` with `refs/v0-prompt.md`; the `v0` command; the study 1 baseline results and its frozen `analysis-plan.md`. A task that needs one of them and finds it missing ends with one `DECISION NEEDED:` line naming the missing file and makes no edit.
- Single writer: each file has one owner among the tasks below. `commands.py` and `contract.py` are edited by Tasks 1 and 2 only; `SKILL.md` and `commands/decide.md` by Task 7 only; `WORKER-CONTRACT.md` by Tasks 23 and 24 in that order; `refs/relay-handling.md` by Tasks 23 and 27 in that order; the existing tests `tests/skills/test_decide_v0_primitive.py` by Task 7 only and `tests/skills/test_coordinator_protocol.py` by Task 23 only, each edited in place. Other tasks create their own new files.
- Parallel work: Tasks 1, 3 and 21 depend on no other task and may run at the same time; Tasks 5 and 22 may start once Task 2 (and, for Task 22, Task 1) is done; every other ordering is in the `Depends on:` lines.
- Owner answers: the owner has answered Q3 (loose), OD-1 to OD-5, B1 (option a), B6 (eval-only unless the 25 percent margin is met) and B7 (kept with the 40 percent reversal test). Each task that builds one of them quotes the addendum row that authorizes it and is not gated. Still open, each with a default that holds and no task waiting on it: G-769, A-1, A-2 and SH-1 to SH-3 of source section 7. A gated edit (only G-769) checks `./artifacts/owner-answers.md` (written by the coordinator, one block per gate with the owner's quoted words, channel and date); with no block it makes none of that gate's edits, writes the held default into `./artifacts/gate-state.md`, and prints one `DECISION NEEDED:` line naming the gate. G-769 (found while grounding, not in the source): `tests/agents/test_agent_frontmatter_policy.py` fails until every new agent file has an entry in its `_BODY_SHA256` pin table, and that file says editing the table needs the issue 769 owner's yes.
- Live (paid) runs are three and each is named: LR-6 (Task 11, a launch-profile and holdback probe, outside scoring), LR-5 (Task 13, the study 2 run, the run plan 1 named "LR-5 Phase 3"), and LR-7 (Task 29, the study 3 run). The 40-card live dry run of spec section 12 item 14 needs the owner's approval and is not one of them. The one-week shadow run of source section 4.5 is a host step run by the coordinator, not a task of this plan.
- Frozen numbers: the owner's numbers are named fields of the frozen analysis plans and are hashed with the scorers group: `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (M01: the owner's rule "count 25% fewer bad decisions"; a bad decision is an arm's call that the Track A judges rate worse than the owner's answer, a failed call counting as bad, so bad is 1 minus the not-worse rate Q; `deep-opus` enters the production deep panel only if its bad count is at most 0.75 times that of the best non-Opus configuration on the same cases and its consistency, the share of cases where all repeats agree, is no lower; both fields are defined in the analysis plans of studies 2 and 3 and copied from plan 1's analysis plan), `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (study 2). A change means a rerun, never a rescore.
- Private material: real case text, keys, runs and judgments stay in the private data root of a study (the folder `eval freeze` prints) and never in a tracked file; a tracked file names no path under the user's home as a value. Fixtures in `tests/` hold invented or already public text only, with a hash manifest.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; the project `.claude/` copy is never staged. Picker ids (`claude-gw-...`) appear only in the agent files of `src/superclaude/agents/`.
- Stop rules (each ends the task with one `DECISION NEEDED:` line and starts no later live call): a plan 1 precondition is missing; the canary or a launch-profile check of Task 11 fails; `eval verify` finds a hash mismatch; the baseline `v0` arm or every quick arm of a study loses its smoke call; the judge calibration of a study fails.
- A call count in an acceptance check is the planned count less the calls a stop rule prevented, stated in the run notes. For an arm whose number of calls depends on the data the planned count is a range from the fewest possible calls to its call cap, and the check is that the count lies inside it (M04).

## Phase 1: Contract amendments and registration

## Task 1: Apply the merge amendments A1 to A9 to the contract and its code

Builds from: `./source.md` section 4.1 (the amendment table) and section 5 rows S1 and S5. Edit `src/superclaude/cli/review/decide/contract.py` (created by plan 1) so intake and the result writer implement: the `depth` and `config` rule (only `config` gives that configuration's depth; both and they disagree exit 2; `v0` accepts any `depth` and echoes it; neither gives `standard` and `standard`); `pack_path` non-null for quick; `PARTIAL` exit 20 for a quick run with a `failed` row or a BLOCKED "cap reached" row; the optional result fields `verified`, `checks_run[]`, `preflight_calls`, `panel_resolution_path`, `invalid_calls[]`, `panel` and `timings` (shapes in `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.8); the optional request field `preflight_ref`; the optional `origin.reply_route` values `dispatch-reply`, `person-only` and `none`; and the exit-code rule A7 (22 for resolver and frozen-value outcomes, 1 for a missing seat file, a failed smoke call or a set `CLAUDE_CODE_SUBAGENT_MODEL`, 2 for disagreeing `config` and `depth`). The free-text default of A9 is not changed here; Task 7 changes it. Edit `.dev/issues/917/spec/contract.md` sections 2, 4, 5 and 6 and add a revision line, keep every format at `/1`, and give each of the three seams in `.dev/issues/917/spec/decide-spec.md` (sections 18, 19, 20) a status line that names the track file and `./source.md` section 4 as superseding it; delete no section. Intake writes `intake_start` into `run-clock.json` in the run's output folder (F1).

Covers: REQ-917005

Acceptance criteria:
- `contract.py` rejects a request with `config: "deep"` and `depth: "quick"` with exit 2, resolves `{config: "deep"}` to depth `deep`, resolves a request with neither to `standard`, and accepts `config: "v0"` with any `depth`; `uv run pytest tests/review/decide -v` has one named test for each of these.
- The result writer accepts the seven optional fields and `verified`, writes `pack_path: null` only for EMPTY and `v0`, and maps a quick run with a failed row to state `PARTIAL`, exit 20; a test per rule.
- Plan 1's contract tests in `tests/review/decide/` and the v0 tests keep passing (they are the dependents of `contract.py`), and the free-text path of `/sc:decide` still writes `config: "v0"`.
- `contract.md` carries the revision line, still names `decide-request/1`, `decide-card/1` and `decide-result/1`, and a request with `preflight_ref` and `origin.reply_route` validates against it.
- A test runs intake on a valid request and finds `intake_start` in `run-clock.json` in the output folder (M2).

## Task 2: Register every new Decide subcommand as a stub

Depends on: Task 1

Builds from: `./source.md` section 3.3 and `.dev/issues/917/spec/decide-spec.md` section 11 ("Module subcommands"). Edit `src/superclaude/cli/review/decide/commands.py` once to add the group entries `contract`, `legend`, `evidence`, `deps`, `claims`, `pack`, `render`, `blind-score`, `answer`, `record-plan`, `preflight`, `from-relay`, `reply-text`, `shadow-pair`, `shadow-record`, `shadow-table`, `models-ledger` and `quick-run` (M03: the entry of the call ledger writer, replaced by Task 5, and the entry that runs `quick.py`, replaced by Task 8); each body imports one named function from its own module, and every function exits 1 with the text "not built" until its task replaces it. Add `tests/review/decide/test_subcommand_registry.py`. Each stub has one replacing task, which replaces it in its own module and edits neither `commands.py` nor the registry test (M03).

Acceptance criteria:
- `uv run superclaude review decide --help` lists the eighteen new names and the plan 1 names (`intake`, `finalize`, `eval`); the registry test checks through `click.testing.CliRunner` that every one of the eighteen names, `models-ledger` and `quick-run` included, is registered and, for a name whose command still prints "not built", that the exit code is 1; it requires no name to still be a stub (M03).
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

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.2 and 18.4; `./source.md` section 7 items G-769 and B6. Create in `src/superclaude/agents/` ten seat files named `decide-seat-<model id with every other character turned into a hyphen>.md` for the models of `golden-resolution.json` (Claude Sonnet 5.5 through `claude-gw-tier1b`, GPT-6.1 Sol, Muse Wonder Full 1.0, GPT-6.1 Terra, Muse Wonder 1.0, GLM 5.4, Qwen 4 Max, GPT-6 Luna, Muse Ember 1.1 and Grok 4.7), each with `model:` set to the picker id, `tools: Read, Grep, Glob`, `effort: high` and one identical body of common rules (read-only, requested format, cite file and line, never claim owner authority). Create the constant agent files `decide-collector.md` (alias `haiku`, tools `Read, Grep` and read-only Bash), `decide-reader.md` (alias `haiku`, no tools) and `decide-grader.md` (model `claude-gw-tier1b`, tool `Read`, `effort: high`). The eleventh seat file, `decide-seat-claude-opus-5-5`, is not shipped: B6 was answered "eval-only unless the margin is met", so it is generated into the eval's private HOME by Task 9. Add the thirteen body hashes to `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` only when `./artifacts/owner-answers.md` holds the issue 769 owner's yes (G-769); without it make no edit to that test, write the held default to `./artifacts/gate-state.md`, and print one `DECISION NEEDED:` line. Add `tests/review/test_decide_seat_files.py`, which loads `golden-resolution.json` and asserts that every resolved model except Claude Opus 5.5 has a seat file under the naming rule.

Covers: REQ-917006

Acceptance criteria:
- With G-769 answered yes: `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/skills/test_model_alias_policy.py tests/review/test_decide_seat_files.py -v` passes, including `test_every_agent_file_has_a_body_pin_and_every_pin_a_file`; `tests/unit/test_cli_install.py` keeps passing (its agent list is a presence check).
- With G-769 unanswered: the thirteen files exist, the test file is unedited, `./artifacts/gate-state.md` says the pin test is expected to fail until the answer, and the other three test files pass.
- No `claude-gw-` text appears outside the thirteen frontmatter lines and the existing allowed locations; GLM 5.4's file sets an accepted `effort`.

## Task 5: Write the call ledger and the `decide-models/1` writer

Depends on: Task 2

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("What is recorded", "Durability", "One call in flight per picker id"); `./source.md` section 4.1 rows A4 and A5. Create `src/superclaude/cli/review/decide/pipeline/models.py` and replace the `models-ledger` stub with its entry (M03; the way a live session calls the writer): durable reservation of a call before dispatch against `call_cap` (smoke calls counted separately as `preflight_calls`), one `models.jsonl` row per attempt with the fields of 18.4 (run, panel, workspace slot values, call, `call_evidence` with `served_model`, `proof` and `status`, the four token counters, `wall_s`, `usd` null with a reason when a price is missing, `outcome`), atomic publication of finished outputs, resume that reuses only completed outputs whose input digest matches, and the reader of a proxy-log slice named in `docs/reference/model-aliases.md`. Names and allowed values for `proof` and `status` come from `src/superclaude/cli/review/telemetry.py` lines 122 to 132 (read, not edited). Add `tests/review/decide/test_models_writer.py` with canned log slices.

Covers: REQ-917006

Acceptance criteria:
- A call that crashed after dispatch is recorded as unknown and is not repeated by a resume; a retry is a new attempt id; the call cap counts reserved calls and never counts smoke calls (tests with a fake dispatcher).
- A slice with two concurrent calls to one picker id yields `unknown` and never guesses a served model; a served model that differs from the requested one yields status `substituted` and an `invalid_calls[]` entry.
- `usd` is `null` with a reason when no price is known; the writer imports no module of the eval package and no `subprocess`.
- A test runs `models-ledger` through `click.testing.CliRunner`: it reserves a call, finishes it and finds one `models.jsonl` row; the "not built" text of its stub is gone (F5).
- `src/superclaude/cli/review/telemetry.py` is unchanged and its tests (`tests/review/test_review_telemetry.py`) keep passing.

## Task 6: Build resolve, preflight and the smoke-call record

Depends on: Task 2, Task 3, Task 4, Task 5

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("Flags", "Run order and preflight"); `./source.md` sections 4.1 (A7, A8) and 5 (S2, S7). Create `src/superclaude/cli/review/decide/pipeline/resolve.py` and `pipeline/preflight.py` and replace the `preflight` stub. The command runs the resolve with `--env gateway --strict-distinct --kind first`, writes `panel-resolution.json`, then asserts: environment `gateway`; `skipped_slots` empty and the reviewer count equal to the slot counts; every resolved model has a class and none is `haiku`; each needed seat file exists; `CLAUDE_CODE_SUBAGENT_MODEL` is unset and no installed spawn hook remaps the model. When the run is an eval arm's, it also compares the resolved panel with the arm's frozen values (template hash, tier-file hash, flags and resolved models) and exits 22 on any difference (M05). For a `direct-*` configuration (M01) it runs no resolve and only the seat-file and environment asserts (the `CLAUDE_CODE_SUBAGENT_MODEL` and spawn-hook checks); `direct-t3` names the seat file `decide-seat-glm-5-4` and `direct-t4` names `decide-seat-gpt-6-luna`, and the preflight record of a direct run holds the configuration name and the seat-file digest in place of panel hashes (N3). It prints the list of smoke calls the session must make (one serial call per distinct picker id, `effort: high`) and, given the session's smoke results file, writes `preflight-record.json` (format `preflight-record/1`, holding the panel hashes (or, for a direct run, the configuration name and seat-file digest) and the served model per picker id). A request with a valid `preflight_ref` (same panel hashes or, for a direct run, same configuration and digest, and the same session group) skips the smoke calls and writes `preflight_calls: 0`. Exit 22 for resolver and frozen-value outcomes, 1 for a missing seat file, a failed smoke call or a remapped model, 2 for disagreeing `config` and `depth`. Add `tests/review/decide/test_preflight.py` using fake resolver output.

Covers: REQ-917006

Acceptance criteria:
- Each assert has a test that makes it fail with the named exit code: `anthropic-only` environment, a skipped slot, a model with no class, a missing seat file, `CLAUDE_CODE_SUBAGENT_MODEL` set; and a test that a zero-decision request exits 21 before any resolve or smoke call; one test per mismatch (template hash, tier-file hash, flag, resolved model) shows exit 22 against the arm's frozen values (M05).
- A smoke result with served model `unknown` or different from the requested one fails the record with exit 1; a `preflight_ref` with different panel hashes, or a direct-run record used for the other direct configuration, is refused and the run smoke-calls itself.
- For `direct-t3` the command writes no `panel-resolution.json` and fails only the seat-file and environment asserts (M01).
- The `preflight` stub of Task 2 is gone and `uv run superclaude review decide preflight --help` documents both modes.

## Phase 3: Dispatch and the quick path

## Task 7: Change the `/sc:decide` command to dispatch by configuration

Depends on: Task 1, Task 2, Task 6

Builds from: `./source.md` sections 4.1 (A1, A9), 5 (S1, S5, S6) and 6.1. Edit `src/superclaude/commands/decide.md` and `src/superclaude/skills/sc-decide-protocol/SKILL.md` (both created by plan 1) once: add the flags `--depth`, `--config` and `--request <path>`; free text writes no `config`, so the default is `standard` and `v0` is reached only by `--config v0` or `config: "v0"` in a request; the dispatch table sends `v0` to the plan 1 baseline, a `quick-*` configuration to the quick path (Task 8: the skill makes the seat calls with the Agent tool between `quick-run --prepare` and `quick-run --finish`, M03, F2), a `direct-*` configuration to the direct route of Task 8 (the same two sub-steps) (M01; Task 6 runs the seat-file and environment asserts only), and `standard` and `deep` to the full pipeline (Tasks 15 to 19); in `--request` mode the command also writes `return-contract.yaml` in the run's output folder with `worker_contract_version`, `worker_status`, `command` and `report_path` (the path of `result.json`) so a launched Task maps to the worker contract (the fields `worker_contract_version`, `worker_status`, `command`, `report_path` and `artifacts`, rules in `src/superclaude/core/WORKER-CONTRACT.md`). The first step of the skill runs `superclaude review decide --help` and reports "installed CLI too old: run the install step" when the command `decide` is unknown (an older CLI exits 2 "No such command") or the listed names lack `contract` (M07, N4); the probe reads only the registered names, so it works while a later task's stub still prints "not built". `test_decide_dispatch.py` tests that text. Add `tests/skills/test_decide_dispatch.py`, and edit plan 1's `tests/skills/test_decide_v0_primitive.py` in place for the changed free-text default (M04).

Acceptance criteria:
- A free-text invocation resolves to configuration `standard`; `--config v0` and `config: "v0"` resolve to the baseline; a request whose `config` and `depth` disagree exits 2; a test per row.
- `SKILL.md` carries the `decide --help` probe and the text "installed CLI too old: run the install step" (a test with a fake help output that lacks `contract`) (M07).
- A `--request` run writes `return-contract.yaml` with `worker_status` `succeeded` for READY, `partial` for PARTIAL, `failed` for exit 1 or 22, `failed` with reason `empty` for EMPTY (exit 21), `failed` for a usage error (exit 2) and `blocked` for AWAITING_OWNER, the four statuses of the worker contract (M06; the mapping is tested row by row).
- Plan 1's v0 primitive test (`tests/skills/test_decide_v0_primitive.py`) is edited in place by this task (its exit-2 assertion for a request with no `config` goes) and passes (M04); `tests/unit/test_cli_install.py` command checks keep passing.

## Task 8: Build the quick pipeline and the decider brief

Depends on: Task 4, Task 5, Task 6, Task 7

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.1, 18.5 and 18.6; `./source.md` sections 4.2 and 5 (S1). Create `src/superclaude/cli/review/decide/pipeline/quick.py` (replace the `quick-run` stub with the entry that runs it, M03) and `src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md`. The skill makes the seat calls with the Agent tool; `quick-run` dispatches none and has two sub-steps (F2). `quick-run --prepare` builds each call's brief (one decision, its question, options, `context`, `source_refs`, and the `v0` prompt word for word from `refs/v0-prompt.md`) and reserves the calls in the ledger; `quick-run --finish <seat outputs folder>` validates the returned rows through the plan 1 `finalize` rules, writes `models.jsonl` and applies the multi-seat rule (every seat answers sealed); `--finish` has three outcomes (M1): all rows valid and picks agree, so it writes `result.json` and the pack; picks differ for a decision, so it writes `reconcile-needed.json` (the decisions and the deciding-evidence brief for the `quick` seat, which may not count seats) and exits 3, a code that means "re-run after the reconciliation call", is not a run state and is none of the contract's 0, 1, 2, 20, 21 and 22; or a second `--finish` is given `--reconciled <folder>` (the output of the one reconciliation call the skill makes in between) and then writes the result. The first `--finish` reserves that call in the ledger, it counts against the call cap, and it has a `models.jsonl` row (M1). When it writes the result it renders the quick pack headed "quick: unverified recommendation, no evidence checks run", and writes `result.json` with `verified: false`, `checks_run: []`, READY exit 0 when every row is `ok`, PARTIAL exit 20 when a row failed or the call cap stopped the run, and EMPTY exit 21 for no decisions. The task also adds the write-set test: list the repository tree before and after a stubbed quick run and fail on any new path outside the run's `output_dir`. The direct route (M01) serves the configurations `direct-t3` and `direct-t4`: no resolve, no frozen-value check and no panel asserts, the same smoke call and the same decider brief, and the seat file (`decide-seat-glm-5-4`, `decide-seat-gpt-6-luna`) called directly. Every run's `models.jsonl` rows carry the tokens and `wall_s` of each call, which Task 14 and Task 26 read. `result.json` also carries `timings.panel_s` (M02): the seconds from `intake_start` to the time `quick-run --prepare` reserves the first seat call, which `--prepare` writes as `first_call_reserved` in `run-clock.json` (F1, M2); a direct run has no resolve, frozen-value or panel asserts, so its value is that of its own seat-file and environment checks; with no `run-clock.json`, `panel_s` is `null` and `timings.panel_s_reason` is "no run clock", never 0 (N1). Add `tests/review/decide/test_quick_pipeline.py` with canned seat outputs.

Covers: REQ-917002

Acceptance criteria:
- One call per decision (a five-decision request makes five calls on a one-seat panel), no batching; a duo or trio request makes one call per seat per decision plus at most one reconciliation per decision; a test counts the calls `--prepare` builds and reserves (F2).
- A row with an unknown option id becomes `failed` with its cause and no invented pick; `pick_option_id` is `null` and `pick_text` is empty for it; the run state is PARTIAL exit 20.
- `result.json` validates against the Task 1 contract rules, `pack_path` is non-null and the pack header is present; a request carrying `answer`, `owner_answer` or `human_answer` is refused at intake.
- The write-set test passes for READY, PARTIAL and EMPTY runs; `refs/roles/decider.md` names the tools `Read`, `Grep`, `Glob` and no owner-authority wording.
- A `direct-t3` request runs with no resolve and no panel file, makes the same smoke call and uses the same decider brief, and its briefs name its seat file directly (a test) (M01).
- A test runs `quick-run --prepare` and `quick-run --finish` through `click.testing.CliRunner` with canned seat outputs (no dispatcher) and finds the `models.jsonl` rows and `result.json` they write (M03, F2).
- A duo request with disagreeing canned picks exits 3 on the first `--finish` with `reconcile-needed.json` and no `result.json`; with canned reconciliation output the second `--finish --reconciled <folder>` writes `result.json`; a duo request with agreeing picks needs no second run; one test for each (M1).
- A test runs intake and then `quick-run --prepare` on the real intake output (no hand-built `run-clock.json`), finds `first_call_reserved` written by `--prepare`, and finds `timings.panel_s` equal to its difference from `intake_start`; a `direct-t3` run gets its own measured value (M02, F1, M2).
- A quick run with no `run-clock.json` writes `timings.panel_s` null with `timings.panel_s_reason` "no run clock", never 0 (a test, N1).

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

Builds from: `./source.md` sections 6.3 and 7 (A-2 default). This is live run LR-6 and sits outside scoring: it runs from the repository copies of the skill, panels and agent files, uses invented text only, and its results are never scored or compared. Run `quick-t3` and one `standard` request on an invented decision through the `decide` arm launch profile of Task 9 (M07: the `standard` request ends at preflight and the smoke calls, as the full pipeline of Tasks 15 to 19 is not built yet; a stage that prints "not built" is not a failed probe and is written in `./artifacts/lr6-launch-probe.md`), run the canary of Task 10, smoke-call every picker id of the seven panel files, the two direct seat files and the orchestrating model (M15: one serial call each, `effort: high`, invented text; the picker ids that are not served are listed), and write `./artifacts/lr6-launch-probe.md` with: whether each seat file was found in the private HOME, whether the permission rule denied a read of the private root, the served model per picker id, and the smoke result of the orchestrating model.

Acceptance criteria:
- `./artifacts/lr6-launch-probe.md` records a pass or a fail for each of the two UNVERIFIED mechanisms, the canary result, and the served model of every picker id used.
- A failed canary, a seat file not found, or a permission rule that does not deny the read ends the task with one `DECISION NEEDED:` line and no later live call; a picker id that is not served is listed so Tasks 12 and 28 can leave its arms out (M15).

## Phase 5: Study 2 (the quick comparison)

## Task 12: Create and freeze study 2

Depends on: Task 9, Task 11

Builds from: `./source.md` sections 4.4 (the two thresholds) and 7 (B6 and B7 answered); `.dev/issues/917/owner-direction-20261217-addendum-2.md` rows 7 and 8 and its section "The two thresholds"; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.5, 18.7 and 18.9; `.dev/issues/917/design-spec.md` sections 4.2 and 5.6. Create the committed folder `.dev/decide-eval/studies/owner30-s2/` with `study.json` (the same repeat count and limits as study 1), `arms.json` and `analysis-plan.md`, and its private data root. The arms are `v0` (kind `v0`, Tier 1b), `quick-worker-tier2` (kind `v0`, Tier 2 worker), and `quick-t3`, `quick-t4`, `quick-duo`, `quick-trio`, `direct-t3`, `direct-t4` (kind `decide`); an arm whose picker id Task 11 found not served is left out and the reason is written in `analysis-plan.md`. Copy study 1's case bundles, keys and `leak-audit.json` into the new private root and check that every case file hash equals the entry in study 1's `freeze.json`; a mismatch stops the task. `analysis-plan.md` repeats study 1's frozen scorers and formula and the paired and alternating timing design, and freezes the owner's reversal rule as the named fields `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (the one-model panel arm `quick-t3` against the direct arm `direct-t3`, median time or median tokens per decision on the 30 cases, where time per decision is the call time (the sum of `wall_s` of its `models.jsonl` rows) plus `timings.panel_s` of the run (for a direct run, its own measured value) and tokens come from the call rows (M02; the call rows alone cannot detect the panel overhead); the owner's 40 percent, replacing the 2 seconds and 10 percent of Track B), and the fields `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"`, defined in this `analysis-plan.md` and copied from study 1's (M01). Reuse study 1's `calibration.json` when the judge prompt, judge model and probe hashes are unchanged (M08: a copied calibration file counts for this study only on that condition, whatever its scorers hash); else run `eval calibrate` after `eval freeze`, never before it (M08). Run `uv run pytest tests/review -v`, then `eval freeze` (then `eval calibrate` on the else branch), stage the study folder and run `eval leak-guard`. An executor never commits: the task then ends with one `DECISION NEEDED:` line asking the coordinator to commit the study folder, and finishes when `eval verify --require-committed` exits 0 after that commit.

Acceptance criteria:
- The thirty case hashes equal study 1's; `eval freeze` exits 0 with `leak-audit.json` present; `eval verify --require-committed` exits 0 after the commit and before any scored call exists.
- `arms.json` holds only arms whose picker ids were served, `analysis-plan.md` names every arm left out, `v0` is present, and the four frozen fields hold 1.40, 1.40, 0.75 and "no lower" (M01); a test changes each value and shows the scorers-group hash changes.
- `eval leak-guard` exits 0 on the staged folder and `uv run pytest tests/review -v` passes before the freeze.

## Task 13: Run LR-5, the study 2 live run

Depends on: Task 11, Task 12

Builds from: `.dev/issues/917/design-spec.md` sections 5.1 to 5.3 and 5.6; `./source.md` sections 5 (S2) and 6.3. Run `eval verify` and then `eval run` for every arm of study 2, with the repeat count of `study.json`, calls to one picker id one at a time, and one preflight record per arm and repeat passed as `preflight_ref`. An arm stopped by a stop rule is reported INVALID and not repaired; an attempt whose served model differs from the requested one is INVALID and is rerun only after the proxy cooldown, never rescored.

Acceptance criteria:
- `eval verify` exits 0 before the first call and before each repeat; the run files record `freeze_root`.
- Each arm's call count lies inside its planned count (a range for an arm with data-dependent calls, M04) less the calls its stop rules prevented, written in the run notes; every attempt has a `models.jsonl` row with a served model or `unknown`.
- No scorer, arm or case file changed after the freeze (a re-hash is attached to `./artifacts/lr5-verify.log`).

## Task 14: Judge, score and report study 2

Depends on: Task 13

Builds from: `.dev/issues/917/design-spec.md` sections 5.4, 5.5 and 4.2; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.5 and 18.9; `./source.md` section 4.4 (the 40 percent threshold). Run `eval judge`, `eval score` and `eval report` for study 2 with the frozen scorers. Write `report.md`, `summary-<arm>.md` and `report-public.md` and the measurement rows of the Track B plan that study 2 can fill (time and tokens per quick route; panel overhead `quick-*` against `direct-*`; whether each named model is served; effort acceptance). Apply the reversal rule of `analysis-plan.md`: compute, for `quick-t3` against `direct-t3`, the ratio of the median time and the ratio of the median tokens per decision over the 30 cases, where time is the sum of `wall_s` of that decision's `models.jsonl` rows plus `timings.panel_s` of the run (for a direct run, its own measured value), the definition frozen in Task 12 (a decision whose `timings.panel_s` is null is `unknown` for time and is left out of the time median, with the count printed, N1), and tokens are the sum of the four token counters of those rows (M02); write them with both frozen ratios to `./artifacts/b7-reversal.md`, which states that the token ratio comes from the call rows.

Acceptance criteria:
- The report holds, per arm, Q with its intervals, agreement, the better, worse, equal and unknown counts, and the failed, INVALID and timeout counts; every output file records `freeze_root`.
- `./artifacts/b7-reversal.md` states both measured ratios, both frozen ratios and whether the rule fired (either ratio above 1.40); if it fired the task ends with one `DECISION NEEDED:` line naming B7 and does not change quick's path.
- `report-public.md` holds aggregates and opaque case ids only and `eval leak-guard` exits 0 on the staged files.

## Phase 6: The full pipeline

## Task 15: Build evidence, legend and classification

Depends on: Task 4, Task 5

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 3, 4 and 5 and section 11 ("Module subcommands"); `./source.md` sections 4.1 (A10) and 7 (Q3 answered "Loose"). Create `src/superclaude/cli/review/decide/pipeline/legend.py`, `evidence.py` and `deps.py`, replace the `legend`, `evidence` and `deps` stubs, and add the classification stage text to `src/superclaude/skills/sc-decide-protocol/refs/stages.md` (created here; Task 19 adds the remaining rows). Implement the seven authority labels, the per-record legend parser (a quoted legend line verbatim, an unknown state to Unverified), owner-origin evidence from `owner_origin[]` (a record row or a login alone never counts), the loose verbatim quotation re-fetch with the searched-sources rule (a quote counts when it has the same words in the same order, whatever the spacing; reuse the engine's existing whitespace-normalising check where `Grep` finds it under `src/superclaude/cli/review/`, else compare after `" ".join(text.split())`; there is no `strict` option), and edge validation with cycle detection. Edit the "Script check" paragraph of `.dev/issues/917/spec/decide-spec.md` (section 5; the sentence that says the script "requires it verbatim inside the cited lines", line 231 at `fb5cf075a`, called line 201 in the owner's note) to say "same words, any spacing", with a revision line. Add `tests/skills/test_decide_protocol.py` (this task creates it with the evidence tests) and tracked fixtures in `tests/skills/decide/fixtures/` with a hash manifest, holding invented or already public text only.

Covers: REQ-917003, REQ-917004

Acceptance criteria:
- A forged owner label (an agent default relabelled as an owner answer, an agent comment under the owner's login with no comment id) is rejected by a named test each; an invented legend line is rejected; a deleted supporting quote makes `evidence` fail.
- A cycle in `edges.json` terminates with a named error; a quote that differs from its source only in spacing passes and one that differs in a word fails (a test each); the "Script check" sentence of `decide-spec.md` says "same words, any spacing".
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

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 9 and 11 ("Contract", "Version guard", "Long runs"); `./source.md` sections 5 (S9) and 7 (B1 answered, option a); `.dev/issues/917/spec/contract.md` sections 4 and 5; `.dev/issues/917/owner-direction-20261217-addendum-2.md` row 6. Create `src/superclaude/cli/review/decide/pipeline/record.py`, `run.py` and `collision.py`, finish `src/superclaude/skills/sc-decide-protocol/refs/stages.md` (one row per stage with inputs, outputs, gate id and agent), and replace the `contract`, `answer` and `record-plan` stubs. `run.py` holds the stage order, the call cap, `max_parallel`, the stage timeout with a background state file for a stage over 120 seconds, the digests of the rubric, the stage table, the card template, the legend parser and the agent files, resume that refuses a run whose digests differ, and the states READY, PARTIAL, EMPTY and AWAITING_OWNER. `contract` prints the schema strings, the module version and the minimum CLI version. `collision.py` reports "independence unknown" when `models.jsonl` shows two roles served by one model or an unknown served model, and records every overlap in `models.jsonl`; as the owner answered B1 option (a) "for now", the grader, the reader and the collector (the gate instruments) are exempt from the collision warning while their overlap is still written to `models.jsonl`, and every other overlap is reported. Edit the section 6 note of `.dev/issues/917/spec/decide-spec.md` with a revision line that records the exemption and names issue 1438 as the follow-up that may replace it.

Covers: REQ-917004, REQ-917005, REQ-917006

Acceptance criteria:
- A changed rubric file, stage table or agent file makes resume refuse the run; a schema mismatch exits 22 with a named error; the `contract` output carries the schema strings and the minimum CLI version (a test), and the version-guard text of Task 7 is the one the skill prints for an older CLI.
- A `models.jsonl` with one served model for two seats gives "independence unknown" and no independence pass; a deep run whose grader and judge are on the same model is exempt from the warning but the overlap is present in `models.jsonl` (a test for each); a seat that collides with another seat is reported.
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

## Phase 7: Invocation without owner decisions pending

## Task 21: Change the sweep and the ask store (S1, S5, S6)

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` section 7 rows S1, S5 and S6, section 3 and section 9 case 14; `./source.md` section 5 (S4). First step (M06): record the two measurements of source section 5 row S10 (ask delivery time, transcript size) in `./artifacts/track-c-measurements.md`; when the sweep engine is not running, write there that each is not measurable now, why, and which tasks it blocks. The file carries one line that reads exactly `sweep engine: running` or `sweep engine: not running`, followed by the measurements or the reasons (F4). Edit the tuple `_INJECTED_PREFIXES` (injected user records that are not a person's reply) in `src/superclaude/cli/sweep/asks.py` so text that starts with `[coordinator` does not close an ask (S1); edit `src/superclaude/cli/asks/store.py` so `observe`, when it reopens a row that is no longer pending, sets its delivery back to `open` and marks it `re_relay` (S5); edit `src/superclaude/cli/asks/relay.py` and the ledger row so the ask row and the relay carry `multi_select` and the question count (S6). Add tests in `tests/asks/` and `tests/sweep/` in new files named for each row. The dependents are `relay._scan` (the caller of `observe`), `src/superclaude/cli/asks/commands.py`, `src/superclaude/cli/asks/module.py`, `probes._tail_from_bytes` (the caller of `detect_asks`) and `tests/paid/test_harness.py`.

Acceptance criteria:
- A unit test shows each of the seven coordinator texts listed in Track C section 3 leaves a marker ask pending; a reopened row is relayed again and carries `re_relay`; a multi-line selection ask is flagged with its question count.
- `uv run pytest tests/asks tests/sweep -v` passes, including every existing test of `observe`, `needs_relay` and `detect_asks`, and `tests/paid/test_harness.py::test_c3_positive_control_one_marker_ask_and_none_for_a_suggestion_or_a_quote` passes.
- A ledger written before this change still loads (a test with a version 1 ledger file).
- `./artifacts/track-c-measurements.md` holds the line `sweep engine: running` or `sweep engine: not running` (F4) and both measurements, or for each one not measurable now the reason and the tasks it blocks (M06).

## Task 22: Build `from-relay` and `reply-text`

Depends on: Task 1, Task 2

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` sections 4, 6 and 7 (rows M1, D1, D2); `./source.md` sections 4.2, 4.3 and 4.6. Create `src/superclaude/cli/review/decide/invoke/from_relay.py` and `reply_text.py` (standard library only), and replace the `from-relay` and `reply-text` stubs. `from-relay` builds `request.json` from an `[ASK-RELAY]` body with the question word for word, no recommendation field, `origin.kind` `decision-session` and a stable folder name `<run_id>` from the hash of the ask id (a second handling of the same ask gets a handling counter, `<run_id>-<n>`, so the folders do not collide, M09), and refuses a multi-line selection; fields an ask does not carry stay missing and are listed in the request's `unknowns` (source section 4.6: the ask template belongs to issue 1298). `reply-text` builds the three reply bodies of section 6 (a cited fact labelled "Not an owner decision", the owner's quoted words with channel, date and scope, and a flag answer for a gate ask) from the coordinator's recorded answer only, never from a Decide field, and fails when the quote is not verbatim in the record.

Acceptance criteria:
- A request built by `from-relay` passes `superclaude review decide intake`; a relay whose question begins with `DECISION NEEDED:` is kept only inside a code fence; a multi-line selection exits 2; the same ask built twice gives `<run_id>` and `<run_id>-2`, two different folders (M09).
- `reply-text` output never contains `pick_text` or `rationale`, always ends with the acknowledgement instruction, a cited-fact reply carries the label "Not an owner decision", and a quote that is not verbatim in the record fails with exit 1; a test per template.
- The two modules import no module of the eval or pipeline packages.

## Phase 8: Invocation answered by the owner

## Task 23: Add the coordinator relay branch and the Contract text (OD-1, OD-3)

Depends on: Task 7, Task 21, Task 22

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` sections 1, 2, 4, 7 (rows C1, K1) and the Owner decisions block; `./source.md` sections 4.3 and 5 (S4, S7); `.dev/issues/917/owner-direction-20261217-addendum-1.md` section 1 (OD-1 answered "Yes") and `.dev/issues/917/owner-direction-20261217-addendum-2.md` row 3 (OD-3 answered "Not yet"). Edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`, create `src/superclaude/skills/sc-coordinator-protocol/refs/relay-handling.md` (the class table F, P, D, H and N with the depth rule of source section 4.3: class P is handled as class D, so it runs at `standard` and never at `quick`, and the earlier owner words are shown beside the new question; row C4 is not built; the per-ask states, the S4 rule (M09: an ask id the coordinator has already seen is dropped, except one whose run notes say `ledger-closed-unknown-reply`, which is handled again from step 2), the file question read for a finished worker, the loop guard for asks from a decision Task, the placement entry, and the decision Task launch brief that states the S7 constraints and `On a blocked gate: report blocked`), and edit `src/superclaude/core/WORKER-CONTRACT.md` (section 1 relay handling after the line that shows an ask to the person; the `[coordinator]` prefix in the four texts of Track C section 7 row S1). Three items need the coordinator, not the executor, and are written to `./artifacts/placement-checks.md` as requests: running `worker-start` into an occupied worktree, running a command whose result is `result.json`, and reading another worktree by absolute path from a child worktree. `refs/relay-handling.md` holds the launch of decision Tasks until the three placement answers are recorded in the coordinator's own run notes (the file `placement-answers.md` in the coordinator's notes folder for the run, the same folder as its other run notes, N2); `./artifacts/placement-checks.md` stays in the plan package as the executor's list of requests only and is not named in any installed file; until then the coordinator forwards relays untouched (M10, F3).

Acceptance criteria:
- The class table maps P to `standard` and never to `quick`, shows the earlier owner words beside the question and never reuses the answer by itself, a result with `verified: false` is never relayed as an owner label, and the launch brief forbids setting `CLAUDE_CODE_SUBAGENT_MODEL`; `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_startup_contract.py` and `tests/skills/test_worker_contract.py` pass; `tests/skills/test_coordinator_protocol.py` is edited in place by this task for the new `refs/relay-handling.md` path (its exact-14 path count) (M04).
- `./artifacts/placement-checks.md` lists the three coordinator requests with the fallback Track C names for each, and `refs/relay-handling.md` says that no decision Task is launched before the three answers are recorded in `placement-answers.md` in the coordinator's notes folder for the run (the installed file names it, N2), and names no file of this plan's package (M10, F3).
- An assertion added to `tests/skills/test_coordinator_protocol.py` fails when the S4 rule (a seen ask id is dropped, except `ledger-closed-unknown-reply`, which is handled again from step 2) is removed from `refs/relay-handling.md` (M09).

## Task 24: Add the OD-2 and OD-5 amendments to the Contract

Depends on: Task 22, Task 23

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` section 7 rows C2 and C7 and the Owner decisions block; `.dev/issues/917/owner-direction-20261217-addendum-2.md` rows 2 and 5 (OD-2 answered "Yes" with a condition, OD-5 answered "yes"). Edit `src/superclaude/core/WORKER-CONTRACT.md`: OD-2 adds near the "never answers by assumption" rule the sentence that a cited fact sent by `reply --id` is not "by assumption" (C2), labelled "Not an owner decision", and adds the owner's condition for the receiving worker: it validates that the cited evidence exists and says what is claimed, by deterministic tool calls where possible (file reads, grep, `git show`, citation checks), before it acts; OD-5 adds the exception for one typed copy of a sent reply into an idle Dispatch worker at step A1b or A3 (Contract lines 190 and 192), for supervised Dispatch workers only, never for a marker-only ask and never for a Ruling (C7). Class P (C4) is not added (OD-3 "Not yet").

Acceptance criteria:
- Each part has a test in a new test file that fails when its sentence is removed; the worker-validation condition of OD-2 is one of them.
- `tests/skills/test_worker_contract.py` passes.

## Task 25: Build the file-question detector (OD-4)

Depends on: Task 21

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` section 2 and section 7 rows S2, S3, S4; `.dev/issues/917/owner-direction-20261217-addendum-2.md` row 4 (OD-4 answered "Yes", coordinate the file format with issues 1298 and 989); `./source.md` section 4.6. First step (M11): read `./artifacts/track-c-measurements.md` (written by Task 21); when it does not hold the line `sweep engine: running` (F4), make no edit, write the default to `./artifacts/gate-state.md` and print one `DECISION NEEDED:` line saying that rows S2 to S4 wait for issue 1399; the file format below is the provisional one, built only when the engine does run. Edit `src/superclaude/cli/sweep/report.py` (the source-prefix entry for a `file` source), `src/superclaude/cli/sweep/asks.py` (`detect_file_asks`), `src/superclaude/cli/asks/store.py` (rows of kind `file` skipped by the absence rule of `observe`, and two new inputs `answered` and `withdrawn`) and `src/superclaude/cli/sweep/probes.py` (a bounded read of `.dev/decide/open/*.json` in the worktree, project key from the folder name), with the id scheme and the settle rule of that section. Write `./artifacts/ask-format-dependencies.md`: where the file format of rows S2 to S4 must be the ask template of issue 1298 and the decisions and answers file of issue 989, so that there is one format, and what is built here in the meantime. The code is tested with fixtures; the behaviour of the live sweep engine is not tested here (issue 1399).

Acceptance criteria:
- When `./artifacts/track-c-measurements.md` does not hold the line `sweep engine: running` (F4), the task makes no edit, `./artifacts/gate-state.md` holds the default and one `DECISION NEEDED:` line names issue 1399 (M11); otherwise the following hold.
- A file ask closes only on an explicit `answered` or `withdrawn` input, never on absence; a deleted file is re-reported "file gone" every 15 minutes; an edited question is a new id; tests in new files cover each.
- All tests of Task 21 and `tests/asks`, `tests/sweep` keep passing; `./artifacts/ask-format-dependencies.md` exists and names issues 1298 and 989.

## Phase 9: The deployment and testing phase (shadow runs)

## Task 26: Build the shadow recorder

Depends on: Task 1, Task 2, Task 8

Builds from: `./source.md` section 4.5 (the design table and the investigation of issue 531); `.dev/issues/917/owner-direction-20261217-addendum-1.md` section 2. Create `src/superclaude/cli/review/decide/invoke/shadow.py` (standard library only; imports no module of the eval or pipeline packages) and replace the `shadow-pair`, `shadow-record` and `shadow-table` stubs. `shadow-pair --class <P|D|H|F|N>` prints JSON with the complexity word and the pair: P gives `routine` with `standard` and `quick`, D gives `open` with `standard` and `quick`, H gives `high-stakes` with `deep` and `quick`, F and N give an empty pair. `shadow-record` joins, for one ask, the `result.json` of each pipeline run in the pair (optional paths), the `models.jsonl` file each names, the person's answer (an option id or `other`) and the times asked and answered, and writes `<folder>/<ask-id hash>.json` with the ask id, class, complexity, pair, per source the answer (the `pick_option_id` of the first decision row, or `failed`), a `state` field (M12: READY, PARTIAL, EMPTY, BLOCKED, timeout or failed), the tokens (the sum of the four token counters of that run's rows) and the time (the sum of `wall_s`), and the human time in seconds from asked to answered. `shadow-table --records <folder> --out <file>` writes the CSV with exactly the columns `ask_id`, `complexity`, `answer_quick`, `answer_default`, `answer_deep`, `answer_human`, `tokens_quick`, `time_quick_s`, `tokens_default`, `time_default_s`, `tokens_deep`, `time_deep_s`, `time_human_s` (a column of a depth not in the pair is empty) and prints a summary: counts per complexity, agreement of each source with the human answer, medians of tokens and time per source, the number of days the records span and the number of asks with a human answer (the two numbers of the exit rule SH-3). A run with no `models.jsonl` row counts as `failed` and is left out of the medians, with the count printed. A summary line gives the count of each `state` per source; the CSV keeps its thirteen columns (M12). Add `tests/review/decide/test_shadow.py` with canned `result.json` and `models.jsonl` fixtures made of invented text.

Acceptance criteria:
- `shadow-pair` returns the pair of each of the five classes as listed; the CSV has exactly the thirteen columns in that order; a depth not in the pair leaves its three cells empty; a failed run is written `failed` and is not counted in the medians (a test for each); a PARTIAL, an EMPTY, a BLOCKED and a timed-out run each keep their own `state` in the record and in the state summary line (M12).
- The recorder writes only inside the folder it is given (a test lists the tree before and after) and imports no module of the eval or pipeline packages.
- `shadow-table` prints the day span and the human-answered count; for 29 asks over 8 days it reports the count rule as not met (a test).

## Task 27: Add the shadow step to the coordinator and write the dependency notes

Depends on: Task 23, Task 26

Builds from: `./source.md` sections 4.5, 4.6 and 7 (SH-1 to SH-3, G-769); `.dev/issues/917/owner-direction-20261217-addendum-1.md` sections 2 and 3. Edit `src/superclaude/skills/sc-coordinator-protocol/refs/relay-handling.md` (created by Task 23) to add the deployment and testing phase: for each ask of class P, D or H the coordinator starts the two decision Tasks of the pair printed by `shadow-pair` after the relay has been shown to the person; for an ask of class F or N it starts no Task and writes the row with empty pipeline columns, so the table counts it (M14); the person's answer goes to the worker at once and is never delayed; the results are held until the person has answered and are never relayed to the worker or shown to the person as an answer during the phase; the coordinator writes the records with `shadow-record` into `.dev/decide/shadow/` of the Coordinator checkout, commits them there (the coordinator's own action) and renders the scoring table with `shadow-table`. The file also gives the coordinator's rule for mapping the person's chat words to an option id or `other` (`other` when the words name no option or are unclear), so the `answer_human` column is filled one way (M13). Add `tests/skills/test_coordinator_shadow_step.py`, which asserts that the three rules (never delayed, held until answered, never relayed during the phase) and the mapping rule appear in the file (M13), and the same for the F and N row rule (M14). Write `./artifacts/shadow-phase-notes.md` with: the investigation result for issue 531 (do not wait for it; the recorder's record fields are importable later), the three draft comments for issues 989, 1298 and 531 that already exist in `.dev/issues/917/issue-comments-989-1298.md` (posting them is the coordinator's outward action, not done here), the host steps that start the one-week run (the sweep engine running, issue 1399; the coordinator running; this plan builds the recorder and not the week), and the held defaults of SH-1, SH-2 and SH-3 and of G-769, A-1 and A-2 written to `./artifacts/gate-state.md`. End the task with one `DECISION NEEDED:` line that lists the open items G-769, A-1, A-2 and SH-1 to SH-3 with their defaults. The task also runs `uv run pytest tests/review tests/skills tests/agents tests/asks tests/sweep -v`.

Acceptance criteria:
- `relay-handling.md` carries the shadow step with the three rules, the mapping rule and the F and N row rule, and the new test passes and fails when the F and N row rule is removed (M14); `tests/skills/test_coordinator_protocol.py` and `tests/skills/test_coordinator_guide_load.py` keep passing.
- `./artifacts/shadow-phase-notes.md` exists with the four parts named above and `./artifacts/gate-state.md` lists the six held defaults.
- The combined pytest run passes; while G-769 is open the only failure is `test_every_agent_file_has_a_body_pin_and_every_pin_a_file`, named as the expected failure in `./artifacts/gate-state.md`.

## Phase 10: Study 3 and the closing report

## Task 28: Create and freeze study 3

Depends on: Task 14, Task 19, Task 20

Builds from: `./source.md` section 4.4 (study 3 row and the wide-margin threshold); `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.7 and 18.9. Create `.dev/decide-eval/studies/owner30-s3/` as Task 12 creates study 2: the same cases copied by hash check, the same scorers, and arms `v0`, the quick arm with the highest Q in study 2's `report.md` (ties go to the lower median wall time), `standard`, `deep`, and `deep-opus` (eval-only, as the owner answered B6). Its `analysis-plan.md` repeats the frozen fields `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` from study 2 (M01). An arm whose picker id Task 11 found not served is left out with the reason in `analysis-plan.md`. If an owner decision changed the constants, study 3 records that and the earlier measurements are marked not comparable. Reuse or rerun the judge calibration by the study 2 rule, run `uv run pytest tests/review tests/skills/test_decide_pipeline_suite.py -v` (M02; the suite file exists by Task 20), then `eval freeze`, stage the folder and run `eval leak-guard`; the commit is the coordinator's, requested by one `DECISION NEEDED:` line as in Task 12, and the task finishes when `eval verify --require-committed` exits 0.

Acceptance criteria:
- The thirty case hashes equal study 1's, `v0` is present, the two `wide_margin_*` fields hold 0.75 and "no lower" and the scorers-group hash changes when either changes (M01), and `eval verify --require-committed` exits 0 before any scored call exists.
- `analysis-plan.md` names the quick arm chosen and the rule that chose it.

## Task 29: Run LR-7, the study 3 live run

Depends on: Task 11, Task 28

Builds from: `.dev/issues/917/design-spec.md` sections 5.1 to 5.3 and 5.6; `./source.md` sections 5 (S2) and 6.3. Run `eval verify` and `eval run` for every arm of study 3 as Task 13 does, with the canary of Task 10 run again before the first call of a `decide` arm.

Acceptance criteria:
- `eval verify` exits 0 before the first call and before each repeat; the canary passes before the first `decide` call and a failure stops the study.
- Each arm's call count lies inside its planned count (a range for an arm with data-dependent calls, M04) less the calls its stop rules prevented, written in the run notes; every output file records `freeze_root`.

## Task 30: Judge, score and report study 3 and close the measurement table

Depends on: Task 29

Builds from: `.dev/issues/917/design-spec.md` sections 5.4 and 5.5; `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.9; `./source.md` section 4.4. Run `eval judge`, `eval score` and `eval report` for study 3, write the report files, and write the closing table of Track B section 18.9 under `./artifacts/measurement-table.md` with each row filled from study 2 or study 3 or marked not measured with the reason (decision quality per arm; standard against deep, time and tokens; the Sonnet seat proof level; the weaker-grader arm only if the owner asked for it). Write `./artifacts/b6-margin.md`: the bad-decision count of `deep-opus` and of the best non-Opus configuration, the consistency share of each (the share of cases where all repeats agree) and the verdict (the bad count at most 0.75 times the other's and the consistency no lower, as frozen) (M01); when the verdict is yes, end the task with one `DECISION NEEDED:` line proposing the production move of the Opus seat file (a separate change that also needs G-769), and make no edit.

Acceptance criteria:
- The report holds Q with its intervals, agreement, the better, worse, equal and unknown counts and the failed and INVALID counts for each arm; `eval leak-guard` exits 0 on the staged files.
- `./artifacts/measurement-table.md` has one row per number marked unmeasured in Track B section 18.9, none left blank, and `./artifacts/b6-margin.md` states both bad counts, both consistency shares and the verdict (M01).
