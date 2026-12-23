---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-plan2Source-20261223-004010
version: "1"
priority: Medium
created_date: "2026-12-23"
---

# Decide plan 2 (refreshed on the issue 1623 base): the review-panel pipeline, the depths, invocation, the eval's decide arm and the shadow phase

Source: ./source.md
Goal: Decide runs at quick, standard and deep depth through review panels and the shared result format; the coordinator's existing Decide step (issue 1623) runs it at the depth of the ask's category, as drafts only; the eval from plan 1 measures the quick, standard and deep configurations against the `v0` baseline; and the deployment and testing phase (shadow runs on the ask ledger, results files that reach GitHub, a weekly tally) has its recorders built and tested.

## Constraints

- Authority: the head section of `./source.md` (the refresh of 2026-12-23) binds over every later section of it and over the track files; `./source.md` sections 4 and 5 bind where they differ from the track files named in section 2 of the source; `.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source. Task 1 applies those amendments to `contract.md`. Each task names the source section and the track file section it builds from; the track files are `.dev/issues/917/tracks/track-b/merged-requirements.md` (section 18) and `.dev/issues/917/tracks/track-c/merged-requirements.md` (section 19). The owner's answers are in `.dev/issues/917/owner-direction-20261217-addendum-1.md`, `.dev/issues/917/owner-direction-20261217-addendum-2.md` and `.dev/issues/917/owner-direction-20261217-addendum-3.md` (G-769, SH-1, SH-4, A-1, A-2) (the owner's words are quoted verbatim in their appendices); where an addendum disagrees with a track file or an earlier text, the addendum wins.
- Preconditions from plan 1 (merged by pull requests 1577 and 1621 and test fix 1655): the package `src/superclaude/cli/review/decide/` with `commands.py`, `contract.py`, `eval/runner.py`, `eval/freeze.py` and `eval/cli.py`; `src/superclaude/commands/decide.md`; `src/superclaude/skills/sc-decide-protocol/SKILL.md` with `refs/v0-prompt.md`; the `v0` command; the study 1 baseline results and its frozen `analysis-plan.md`. A task that needs one of them and finds it missing ends with one `DECISION NEEDED:` line naming the missing file and makes no edit.
- Built by issue 1623 (pull request 1644) and not rebuilt by this plan: `superclaude asks decide build`, `route`, `reply-text`, `delivered` and `sent` (`src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/cli/asks/decision_decide.py`, reference `docs/reference/decision-ledger.md`); the coordinator's Decide step in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`; the worker contract paragraph "Decide on a relayed Dispatch question (issue 1623)" in `src/superclaude/core/WORKER-CONTRACT.md`; the `[coordinator` prefix, the `re_relay` reopen and the `multi_select` flag of the ask store. The five ask categories `fact`, `prior-answer`, `open-decision`, `high-stakes` and `owner-only` of the ledger are the classes F, P, D, H and N of the design; there is no second class table. Where this plan changes that code it changes it in place.
- Single writer: each file has one owner among the tasks below. `commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only; `SKILL.md` and `commands/decide.md` by Task 7 only; `WORKER-CONTRACT.md` by Task 24 only; `src/superclaude/cli/asks/decision_decide.py`, `src/superclaude/cli/asks/decide_commands.py` and `docs/reference/decision-ledger.md` by Tasks 22 and 25 in that order; `refs/watch.md` of the coordinator protocol by Tasks 23 and 28 in that order; the existing tests `tests/skills/test_decide_v0_primitive.py` by Task 7 only, and the existing tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py`, `tests/asks/test_decision_decide_commands.py` and `tests/asks/test_decision_decide_docs.py` by Tasks 22 and 25 in that order, each edited in place. Other tasks create their own new files.
- Parallel work: Tasks 1, 3 and 21 depend on no other task and may run at the same time; Task 5 may start once Task 2 is done; every other ordering is in the `Depends on:` lines.
- Owner answers: the owner has answered Q3 (loose), OD-1 to OD-5, B1 (option a), B6 (eval-only unless the 25 percent margin is met), B7 (kept with the 40 percent reversal test) and SH-1 to SH-4. Each task that builds one of them quotes the addendum row that authorizes it and is not gated. Every owner answer (G-769, A-1, A-2 and SH-1 to SH-4 of source section 7 included) is built and cited by its addendum file, and SH-3 stands as written; no gated edit remains. A-1 answered: the repository is treated as public, so real cases and the owner's answers (keys) stay out of every checkout and scores are committed.
- Drafts only, never live (owner, 2026-12-23, chat: "no for now, with a timeline to proceed to straight to workers after a trial period"): no task turns live answering on, and none removes, renames or changes the default of the `--live` switch of `asks decide route`. Every Decide result stays a draft that the coordinator shows to the person. The timeline the owner mentions has not been given and no task invents one.
- Model names are read, not written in: pull request 1654 (open, another person) replaces Claude Opus 5.5 and Claude Sonnet 5.5 with 5.6 in `src/superclaude/cli/review/data/review-tiers.default.json`. A task or a freeze reads that file as it is on the day it runs and records its hash; no task hard-codes a model version as an expected value.
- Live (paid) runs are three and each is named: LR-6 (Task 11, a launch-profile and holdback probe, outside scoring), LR-5 (Task 13, the study 2 run, the run plan 1 named "LR-5 Phase 3"), and LR-7 (Task 30, the study 3 run). They are the owner's to start (owner, 2026-12-23): a task that names one prepares everything, makes no live model call, ends with one `DECISION NEEDED:` line that names the run and its ready command, and finishes when the run notes record the owner's start. No other task makes a live model call. The 40-card live dry run of spec section 12 item 14 needs the owner's approval and is not one of them. The one-week shadow run of source section 4.5 is a host step run by the coordinator, not a task of this plan.
- Frozen numbers: the owner's numbers are named fields of the frozen analysis plans and are hashed with the scorers group: `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (the owner's rule "count 25% fewer bad decisions"; a bad decision is an arm's call that the Track A judges rate worse than the owner's answer, a failed call counting as bad, so bad is 1 minus the not-worse rate Q; `deep-opus` enters the production deep panel only if its bad count is at most 0.75 times that of the best non-Opus configuration on the same cases and its consistency, the share of cases where all repeats agree, is no lower; both fields are defined in the analysis plans of studies 2 and 3 and copied from plan 1's analysis plan), `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (study 2). A change means a rerun, never a rescore. The launcher (the code that builds a `decide` arm's launch profile) is outside the freeze "for now" (owner, 2026-12-22); each analysis plan says so in one line.
- Private material: real case text, keys, runs and judgments stay in the private data root of a study (the folder `eval freeze` prints) and never in a tracked file; a tracked file names no path under the user's home as a value. Fixtures in `tests/` hold invented or already public text only, with a hash manifest. The shadow results files (SH-4) hold hashes and option ids only, never question or option text.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; the project `.claude/` copy is never staged. Picker ids (`claude-gw-...`) appear only in the agent files of `src/superclaude/agents/`.
- Stop rules (each ends the task with one `DECISION NEEDED:` line and starts no later live call): a plan 1 precondition is missing; the canary or a launch-profile check of Task 11 fails; `eval verify` finds a hash mismatch; the baseline `v0` arm or every quick arm of a study loses its smoke call; the judge calibration of a study fails.
- A call count in an acceptance check is the planned count less the calls a stop rule prevented, stated in the run notes. For an arm whose number of calls depends on the data the planned count is a range from the fewest possible calls to its call cap, and the check is that the count lies inside it.

## Phase 1: Contract amendments and registration

## Task 1: Apply the merge amendments A1 to A9 to the contract and its code

Builds from: `./source.md` section 4.1 (the amendment table) and section 5 rows S1 and S5. Edit `src/superclaude/cli/review/decide/contract.py` (created by plan 1) so intake and the result writer implement: the `depth` and `config` rule (only `config` gives that configuration's depth; both and they disagree exit 2; `v0` accepts any `depth` and echoes it; neither gives `standard` and `standard`); `pack_path` non-null for quick; `PARTIAL` exit 20 for a quick run with a `failed` row or a BLOCKED "cap reached" row; the optional result fields `verified`, `checks_run[]`, `preflight_calls`, `panel_resolution_path`, `invalid_calls[]`, `panel` and `timings` (shapes in `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.8) (`timings` carries `panel_s` and the optional `panel_s_reason`, a string that must be set when `panel_s` is null); the optional request field `preflight_ref`; the optional `origin.reply_route` values `dispatch-reply`, `person-only` and `none`; and the exit-code rule A7 (22 for resolver and frozen-value outcomes, 1 for a missing seat file, a failed smoke call or a set `CLAUDE_CODE_SUBAGENT_MODEL`, 2 for disagreeing `config` and `depth`). The free-text default of A9 is not changed here; Task 7 changes it. Edit `.dev/issues/917/spec/contract.md` sections 2, 4, 5 and 6 and add a revision line, keep every format at `/1`, and give each of the three seams in `.dev/issues/917/spec/decide-spec.md` (sections 18, 19, 20) a status line that names the track file and `./source.md` section 4 as superseding it; delete no section. Intake writes `intake_start` into `run-clock.json` in the run's output folder (F1). Intake keeps accepting the request that `superclaude asks decide build` writes (built by issue 1623 in `build_request`, `src/superclaude/cli/asks/decision_decide.py` line 202: `origin.kind` `ask-ledger`, `origin.ask_id`, `origin.labels`, `origin.worktree`, `config: "v0"`).

Covers: REQ-917005

Acceptance criteria:
- `contract.py` rejects a request with `config: "deep"` and `depth: "quick"` with exit 2, resolves `{config: "deep"}` to depth `deep`, resolves a request with neither to `standard`, and accepts `config: "v0"` with any `depth`; `uv run pytest tests/review/decide -v` has one named test for each of these.
- The result writer accepts the seven optional fields and `verified`, writes `pack_path: null` only for EMPTY and `v0`, and maps a quick run with a failed row to state `PARTIAL`, exit 20; a test per rule.
- Plan 1's contract tests in `tests/review/decide/` and the v0 tests keep passing (they are the dependents of `contract.py`), and the free-text path of `/sc:decide` still writes `config: "v0"`.
- `contract.md` carries the revision line, still names `decide-request/1`, `decide-card/1` and `decide-result/1`, and a request with `preflight_ref` and `origin.reply_route` validates against it.
- A test runs intake on a valid request and finds `intake_start` in `run-clock.json` in the output folder (M2).
- A test builds a request with `build_request` of `src/superclaude/cli/asks/decision_decide.py` and shows `intake` accepts it; a result with `timings.panel_s` null and no `panel_s_reason` is refused and one with a reason is accepted.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Task 2: Register every new Decide subcommand as a stub

Depends on: Task 1

Builds from: `./source.md` section 3.3 and `.dev/issues/917/spec/decide-spec.md` section 11 ("Module subcommands"). Edit `src/superclaude/cli/review/decide/commands.py` once to add the group entries `contract`, `legend`, `evidence`, `deps`, `claims`, `pack`, `render`, `blind-score`, `answer`, `record-plan`, `preflight`, `shadow-tally`, `models-ledger` and `quick-run` (M03: the entry of the call ledger writer, replaced by Task 5, and the entry that runs `quick.py`, replaced by Task 8); each body imports one named function from its own module, and every function exits 1 with the text "not built" until its task replaces it. Add `tests/review/decide/test_subcommand_registry.py`. Each stub has one replacing task, which replaces it in its own module and edits neither `commands.py` nor the registry test (M03). `shadow-tally` is replaced by Task 26. The older plan's `from-relay`, `reply-text`, `shadow-pair`, `shadow-record` and `shadow-table` are not registered: the first two are `asks decide build` and `asks decide reply-text` (issue 1623) and the shadow commands live beside them (Task 25).

Acceptance criteria:
- `uv run superclaude review decide --help` lists the fourteen new names and the plan 1 names (`intake`, `finalize`, `eval`); the registry test checks through `click.testing.CliRunner` that every one of the fourteen names, `models-ledger` and `quick-run` included, is registered and, for a name whose command still prints "not built", that the exit code is 1; it requires no name to still be a stub (M03).
- `tests/review/test_review_cli.py` and plan 1's registration tests keep passing; the review group still loads `decide_cmd` without error.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Phase 2: Panels, agent files and the run foundation

## Task 3: Install the seven panel files and the golden resolution test

Builds from: `./source.md` sections 3.3 and 4.4; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.3 and 18.8. Copy `decide-quick-t3.json`, `decide-quick-t4.json`, `decide-quick-duo.json`, `decide-quick-trio.json`, `decide-standard.json`, `decide-deep.json` and `decide-deep-opus.json` from `.dev/issues/917/tracks/track-b/panels/` into `src/superclaude/skills/sc-decide-protocol/panels/`, naming tiers only and no picker id. Do not copy `golden-resolution.json`: regenerate it from the engine (`superclaude review panel resolve --template <file> --run-id <id> --env gateway --strict-distinct --kind first`, with and without `--hard-exclude-class haiku`, for three run ids) and write it beside the panels. Add `tests/review/test_decide_panels.py`, which resolves every panel under all four flag combinations and asserts the models in slot order, the tier-file hash, `environment == "gateway"` and an empty `skipped_slots`, and fails if the regenerated file differs from the committed one. The engine files `src/superclaude/cli/review/panel.py` and `src/superclaude/cli/review/data/review-tiers.default.json` are read, not edited.

Acceptance criteria:
- Each of the seven files passes `uv run superclaude review panel validate` ("valid panel file") and the regenerated golden resolution is compared with the models named in `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.7 for `standard`, `deep` and `deep-opus`, with the hash of `src/superclaude/cli/review/data/review-tiers.default.json` recorded in `./artifacts/golden-diff.md`; a difference of model version only (for example 5.5 against 5.6 once pull request 1654 is merged) is recorded there and does not stop the task, and any other difference is written there and stops the task.
- `tests/skills/test_model_alias_policy.py` still passes (the panel files hold tier names only), and `tests/review/test_review_panel.py` and `tests/review/test_review_default_template.py` keep passing.
- The golden test fails when a seed in one panel file is changed (shown by a mutation test inside the test file).

## Task 4: Add the thirteen agent files and their pins

Depends on: Task 3

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.2 and 18.4; `./source.md` section 7 items G-769 and B6. Create in `src/superclaude/agents/` ten seat files named `decide-seat-<model id with every other character turned into a hyphen>.md` for the models of `golden-resolution.json` as the tier file resolves them on the day of the task (on 2026-12-23: Claude Sonnet 5.5 through `claude-gw-tier1b`, GPT-6.1 Sol, Muse Wonder Full 1.0, GPT-6.1 Terra, Muse Wonder 1.0, GLM 5.4, Qwen 4 Max, GPT-6 Luna, Muse Ember 1.1 and Grok 4.7; pull request 1654 changes the two Claude versions to 5.6, and the file names follow the resolved model id), each with `model:` set to the picker id, `tools: Read, Grep, Glob`, `effort: high` and one identical body of common rules (read-only, requested format, cite file and line, never claim owner authority). Create the constant agent files `decide-collector.md` (alias `haiku`, tools `Read, Grep` and read-only Bash), `decide-reader.md` (alias `haiku`, no tools) and `decide-grader.md` (model `claude-gw-tier1b`, tool `Read`, `effort: high`). The eleventh seat file (the Opus seat, today `decide-seat-claude-opus-5-5`, named by the same rule from the resolved model) is not shipped: B6 was answered "eval-only unless the margin is met", so it is generated into the eval's private HOME by Task 9. Add the thirteen body hashes to `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` unconditionally (G-769 answered by the owner: "add the agent files"). Add `tests/review/test_decide_seat_files.py`, which loads `golden-resolution.json` and asserts that every resolved model except the Opus model has a seat file under the naming rule.

Covers: REQ-917006

Acceptance criteria:
- `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/skills/test_model_alias_policy.py tests/review/test_decide_seat_files.py -v` passes, including `test_every_agent_file_has_a_body_pin_and_every_pin_a_file`; `tests/unit/test_cli_install.py` keeps passing (its agent list is a presence check).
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
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Task 6: Build resolve, preflight and the smoke-call record

Depends on: Task 2, Task 3, Task 4, Task 5

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("Flags", "Run order and preflight"); `./source.md` sections 4.1 (A7, A8) and 5 (S2, S7). Create `src/superclaude/cli/review/decide/pipeline/resolve.py` and `pipeline/preflight.py` and replace the `preflight` stub. The command runs the resolve with `--env gateway --strict-distinct --kind first`, writes `panel-resolution.json`, then asserts: environment `gateway`; `skipped_slots` empty and the reviewer count equal to the slot counts; every resolved model has a class and none is `haiku`; each needed seat file exists; `CLAUDE_CODE_SUBAGENT_MODEL` is unset and no installed spawn hook remaps the model. When the run is an eval arm's, it also compares the resolved panel with the arm's frozen values (template hash, tier-file hash, flags and resolved models) and exits 22 on any difference (M05). For a `direct-*` configuration (M01) it runs no resolve and only the seat-file and environment asserts (the `CLAUDE_CODE_SUBAGENT_MODEL` and spawn-hook checks); `direct-t3` names the seat file `decide-seat-glm-5-4` and `direct-t4` names `decide-seat-gpt-6-luna`, and the preflight record of a direct run holds the configuration name and the seat-file digest in place of panel hashes (N3). It prints the list of smoke calls the session must make (one serial call per distinct picker id, `effort: high`) and, given the session's smoke results file, writes `preflight-record.json` (format `preflight-record/1`, holding the panel hashes (or, for a direct run, the configuration name and seat-file digest) and the served model per picker id). A request with a valid `preflight_ref` (same panel hashes or, for a direct run, same configuration and digest, and the same session group) skips the smoke calls and writes `preflight_calls: 0`. Exit 22 for resolver and frozen-value outcomes, 1 for a missing seat file, a failed smoke call or a remapped model, 2 for disagreeing `config` and `depth`. Add `tests/review/decide/test_preflight.py` using fake resolver output.

Covers: REQ-917006

Acceptance criteria:
- Each assert has a test that makes it fail with the named exit code: `anthropic-only` environment, a skipped slot, a model with no class, a missing seat file, `CLAUDE_CODE_SUBAGENT_MODEL` set; and a test that a zero-decision request exits 21 before any resolve or smoke call; one test per mismatch (template hash, tier-file hash, flag, resolved model) shows exit 22 against the arm's frozen values (M05).
- A smoke result with served model `unknown` or different from the requested one fails the record with exit 1; a `preflight_ref` with different panel hashes, or a direct-run record used for the other direct configuration, is refused and the run smoke-calls itself.
- For `direct-t3` the command writes no `panel-resolution.json` and fails only the seat-file and environment asserts (M01).
- The `preflight` stub of Task 2 is gone and `uv run superclaude review decide preflight --help` documents both modes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Phase 3: Dispatch and the quick path

## Task 7: Change the `/sc:decide` command to dispatch by configuration

Depends on: Task 1, Task 2, Task 6

Builds from: `./source.md` sections 4.1 (A1, A9), 5 (S1, S5, S6) and 6.1. Edit `src/superclaude/commands/decide.md` and `src/superclaude/skills/sc-decide-protocol/SKILL.md` (both created by plan 1) once: add the flags `--depth`, `--config` and `--request <path>`; free text writes no `config`, so the default is `standard` and `v0` is reached only by `--config v0` or `config: "v0"` in a request; the dispatch table sends `v0` to the plan 1 baseline, a `quick-*` configuration to the quick path (Task 8: the skill makes the seat calls with the Agent tool between `quick-run --prepare` and `quick-run --finish`, M03, F2), a `direct-*` configuration to the direct route of Task 8 (the same two sub-steps) (M01; Task 6 runs the seat-file and environment asserts only), and `standard` and `deep` to the full pipeline (Tasks 15 to 19); in `--request` mode the command also writes `return-contract.yaml` in the run's output folder with `worker_contract_version`, `worker_status`, `command` and `report_path` (the path of `result.json`) so a launched Task maps to the worker contract (the fields `worker_contract_version`, `worker_status`, `command`, `report_path` and `artifacts`, rules in `src/superclaude/core/WORKER-CONTRACT.md`). The first step of the skill runs `superclaude review decide --help` and reports "installed CLI too old: run the install step" when the command `decide` is unknown (an older CLI exits 2 "No such command") or the listed names lack `contract` (M07, N4); the probe reads only the registered names, so it works while a later task's stub still prints "not built". `test_decide_dispatch.py` tests that text. The skill also handles the exit-3 outcome of `quick-run --finish`: on exit 3 it reads `reconcile-needed.json`, makes one reconciliation call with the `quick` seat for each decision whose picks differ (one call per differing decision, never one per seat, and never a call that counts seats), writes the outputs to a folder and runs `quick-run --finish --reconciled <folder>` once. It reads `origin.worktree` of a request, when present, as the checkout root for the sources a question names (the run's output stays in `output_dir`), which `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` already says of a Decide run built by `asks decide build` and the v0 skill does not yet do. Add `tests/skills/test_decide_dispatch.py`, and edit plan 1's `tests/skills/test_decide_v0_primitive.py` in place for the changed free-text default (M04).

Acceptance criteria:
- A free-text invocation resolves to configuration `standard`; `--config v0` and `config: "v0"` resolve to the baseline; a request whose `config` and `depth` disagree exits 2; a test per row.
- `SKILL.md` carries the `decide --help` probe and the text "installed CLI too old: run the install step" (a test with a fake help output that lacks `contract`) (M07).
- A `--request` run writes `return-contract.yaml` with `worker_status` `succeeded` for READY, `partial` for PARTIAL, `failed` for exit 1 or 22, `failed` with reason `empty` for EMPTY (exit 21), `failed` for a usage error (exit 2) and `blocked` for AWAITING_OWNER, the four statuses of the worker contract (M06; the mapping is tested row by row).
- Plan 1's v0 primitive test (`tests/skills/test_decide_v0_primitive.py`) is edited in place by this task (its exit-2 assertion for a request with no `config` goes) and passes (M04); `tests/unit/test_cli_install.py` command checks keep passing.
- `SKILL.md` carries the exit-3 loop (a test with a canned `reconcile-needed.json` pins the one-call-per-differing-decision rule) and the `origin.worktree` rule (a test shows a source named inside that folder is read and one outside it and outside `<repo>` is refused).
- Start state: none, reads no runtime id at start: src/superclaude/commands/decide.md:19

## Task 8: Build the quick pipeline and the decider brief

Depends on: Task 4, Task 5, Task 6, Task 7

Builds from: `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.1, 18.5 and 18.6; `./source.md` sections 4.2 and 5 (S1). Create `src/superclaude/cli/review/decide/pipeline/quick.py` (replace the `quick-run` stub with the entry that runs it, M03) and `src/superclaude/skills/sc-decide-protocol/refs/roles/decider.md`. The skill makes the seat calls with the Agent tool; `quick-run` dispatches none and has two sub-steps (F2). `quick-run --prepare` builds each call's brief (one decision, its question, options, `context`, `source_refs`, and the `v0` prompt word for word from `refs/v0-prompt.md`) and reserves the calls in the ledger; `quick-run --finish <seat outputs folder>` validates the returned rows through the plan 1 `finalize` rules, writes `models.jsonl` and applies the multi-seat rule (every seat answers sealed); `--finish` has three outcomes (M1): all rows valid and picks agree, so it writes `result.json` and the pack; picks differ for a decision, so it writes `reconcile-needed.json` (the decisions and the deciding-evidence brief for the `quick` seat, which may not count seats; one reconciliation call per decision whose picks differ, never one per seat) and exits 3, a code that means "re-run after the reconciliation call", is not a run state and is none of the contract's 0, 1, 2, 20, 21 and 22; or a second `--finish` is given `--reconciled <folder>` (the output of the one reconciliation call the skill makes in between) and then writes the result. The first `--finish` reserves that call in the ledger, it counts against the call cap, and it has a `models.jsonl` row (M1). When it writes the result it renders the quick pack headed "quick: unverified recommendation, no evidence checks run", and writes `result.json` with `verified: false`, `checks_run: []`, READY exit 0 when every row is `ok`, PARTIAL exit 20 when a row failed or the call cap stopped the run, and EMPTY exit 21 for no decisions. The task also adds the write-set test: list the repository tree before and after a stubbed quick run and fail on any new path outside the run's `output_dir`. The direct route (M01) serves the configurations `direct-t3` and `direct-t4`: no resolve, no frozen-value check and no panel asserts, the same smoke call and the same decider brief, and the seat file (`decide-seat-glm-5-4`, `decide-seat-gpt-6-luna`) called directly. Every run's `models.jsonl` rows carry the tokens and `wall_s` of each call, which Task 14 and `asks decide route` (Task 22) read. `result.json` also carries `timings.panel_s` (M02): the seconds from `intake_start` to the time `quick-run --prepare` reserves the first seat call, which `--prepare` writes as `first_call_reserved` in `run-clock.json` (F1, M2); a direct run has no resolve, frozen-value or panel asserts, so its value is that of its own seat-file and environment checks; with no `run-clock.json`, `panel_s` is `null` and `timings.panel_s_reason` is "no run clock", never 0 (N1). Add `tests/review/decide/test_quick_pipeline.py` with canned seat outputs.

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
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Phase 4: The decide arm in the eval

## Task 9: Add the `decide` arm kind and its launch profile to the eval runner

Depends on: Task 6, Task 8

Builds from: `./source.md` sections 4.4 and 6.3; `.dev/issues/917/design-spec.md` sections 3.3, 4.3, 5.1 and 5.6. Create `src/superclaude/cli/review/decide/eval/decide_arm.py` and add one entry for the kind `decide` to the arm-kind dispatch of `src/superclaude/cli/review/decide/eval/runner.py` (created by plan 1; this is the only edit to that file). The arm kind writes the case's `decide-request/1` with the arm's `config`, builds the launch profile (a private HOME and an empty working folder; the skill, the panel files and the seat files copied into that HOME from the frozen copies, and for `deep-opus` a generated seat file for the Opus model that the tier file resolves for `deep-opus` (named by the Task 4 rule) in that HOME only; tools `Agent`, `Read`, `Grep`, `Glob` and Bash limited by an allow-list to the `superclaude review decide` subcommands; a permission rule denying reads of the private data root; an orchestrating model that no seat of the study uses, default `muse-spark-1.3`), writes the per-arm-and-repeat `preflight-record.json` and passes it as `preflight_ref`, and reads only `result.json` and the file named by `models_path`. Environment values are set by override, never by removal (`ClaudeProcess` copies the parent environment and only updates it, `src/superclaude/cli/pipeline/process.py` lines 178 and 182). Extend `eval/freeze.py` only through its arm group entry: the template hash, tier-file hash, flags, effort, seat-file digests, Python version and the frozen tier-file copy go into each `decide` arm's hash. Add `tests/review/decide/test_decide_arm.py`. The code of this launch profile (the launcher) is outside the freeze for now (owner, 2026-12-22); the arm hash holds the frozen tier-file copy as it is at the freeze, and no model version is written into the task.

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

Builds from: `./source.md` sections 6.3 and 7 (A-2 answered: `glm-5.4` stands for a Tier 2 worker in v0). This is live run LR-6, which the owner starts (owner, 2026-12-23): this task prepares the run and its ready command, makes no live call itself, ends its first pass with one `DECISION NEEDED:` line that names LR-6 and that command, and goes on to the probe file when the owner has started the run and its outputs exist. It sits outside scoring: it runs from the repository copies of the skill, panels and agent files, uses invented text only, and its results are never scored or compared. Run `quick-t3` and one `standard` request on an invented decision through the `decide` arm launch profile of Task 9 (M07: the `standard` request ends at preflight and the smoke calls, as the full pipeline of Tasks 15 to 19 is not built yet; a stage that prints "not built" is not a failed probe and is written in `./artifacts/lr6-launch-probe.md`), run the canary of Task 10, smoke-call every picker id of the seven panel files, the two direct seat files and the orchestrating model (M15: one serial call each, `effort: high`, invented text; the picker ids that are not served are listed), and write `./artifacts/lr6-launch-probe.md` with: whether each seat file was found in the private HOME, whether the permission rule denied a read of the private root, the served model per picker id, and the smoke result of the orchestrating model.

Acceptance criteria:
- `./artifacts/lr6-launch-probe.md` records a pass or a fail for each of the two UNVERIFIED mechanisms, the canary result, and the served model of every picker id used.
- A failed canary, a seat file not found, or a permission rule that does not deny the read ends the task with one `DECISION NEEDED:` line and no later live call; a picker id that is not served is listed so Tasks 12 and 29 can leave its arms out (M15).

## Phase 5: Study 2 (the quick comparison)

## Task 12: Create and freeze study 2

Depends on: Task 9, Task 11

Builds from: `./source.md` sections 4.4 (the two thresholds) and 7 (B6 and B7 answered); `.dev/issues/917/owner-direction-20261217-addendum-2.md` rows 7 and 8 and its section "The two thresholds"; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.5, 18.7 and 18.9; `.dev/issues/917/design-spec.md` sections 4.2 and 5.6. Create the committed folder `.dev/decide-eval/studies/owner30-s2/` with `study.json` (the same repeat count and limits as study 1), `arms.json` and `analysis-plan.md`, and its private data root. The arms are `v0` (kind `v0`, Tier 1b), `quick-worker-tier2` (kind `v0`, Tier 2 worker), and `quick-t3`, `quick-t4`, `quick-duo`, `quick-trio`, `direct-t3`, `direct-t4` (kind `decide`); an arm whose picker id Task 11 found not served is left out and the reason is written in `analysis-plan.md`. Copy study 1's case bundles, keys and `leak-audit.json` into the new private root and check that every case file hash equals the entry in study 1's `freeze.json`; a mismatch stops the task. `analysis-plan.md` repeats study 1's frozen scorers and formula and the paired and alternating timing design, and freezes the owner's reversal rule as the named fields `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (the one-model panel arm `quick-t3` against the direct arm `direct-t3`, median time or median tokens per decision on the 30 cases, where time per decision is the call time (the sum of `wall_s` of its `models.jsonl` rows) plus `timings.panel_s` of the run (for a direct run, its own measured value) and tokens come from the call rows (M02; the call rows alone cannot detect the panel overhead); the owner's 40 percent, replacing the 2 seconds and 10 percent of Track B), and the fields `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"`, defined in this `analysis-plan.md` and copied from study 1's (M01). Reuse study 1's `calibration.json` when the judge prompt, judge model and probe hashes are unchanged (M08: a copied calibration file counts for this study only on that condition, whatever its scorers hash); else run `eval calibrate` after `eval freeze`, never before it (M08). Run `uv run pytest tests/review -v`, then `eval freeze` (then `eval calibrate` on the else branch), stage the study folder and run `eval leak-guard`. An executor never commits: the task then ends with one `DECISION NEEDED:` line asking the coordinator to commit the study folder, and finishes when `eval verify --require-committed` exits 0 after that commit. The analysis plan states in one line that the launcher is outside the freeze for now (owner, 2026-12-22) and records the hash of the tier file as it is at the freeze; no model version is written into it.

Acceptance criteria:
- The thirty case hashes equal study 1's; `eval freeze` exits 0 with `leak-audit.json` present; `eval verify --require-committed` exits 0 after the commit and before any scored call exists.
- `arms.json` holds only arms whose picker ids were served, `analysis-plan.md` names every arm left out, `v0` is present, and the four frozen fields hold 1.40, 1.40, 0.75 and "no lower" (M01); a test changes each value and shows the scorers-group hash changes.
- `eval leak-guard` exits 0 on the staged folder and `uv run pytest tests/review -v` passes before the freeze.

## Task 13: Run LR-5, the study 2 live run

Depends on: Task 11, Task 12

Builds from: `.dev/issues/917/design-spec.md` sections 5.1 to 5.3 and 5.6; `./source.md` sections 5 (S2) and 6.3. This is live run LR-5, which the owner starts (owner, 2026-12-23): this task makes no live call itself and ends its first pass with one `DECISION NEEDED:` line that names LR-5 and its ready command; once the owner has started it, the task goes on as follows. Run `eval verify` and then `eval run` for every arm of study 2, with the repeat count of `study.json`, calls to one picker id one at a time, and one preflight record per arm and repeat passed as `preflight_ref`. An arm stopped by a stop rule is reported INVALID and not repaired; an attempt whose served model differs from the requested one is INVALID and is rerun only after the proxy cooldown, never rescored.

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
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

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
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Task 18: Build cards, the script gate, rendering, the blind read and the grade

Depends on: Task 4, Task 15, Task 16, Task 17

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 1 and 2 and section 11; `.dev/issues/917/spec/contract.md` section 3. Create `src/superclaude/skills/sc-decide-protocol/templates/card.json`, `refs/rubric.md` (the frozen grader rubric and the nine-question blind-read grade), `src/superclaude/cli/review/decide/pipeline/cards.py`, `render.py` and `blindread.py`, and replace the `pack`, `render` and `blind-score` stubs: the `decide-card/1` schema and script gate, the JSON card and both renders (the pack and the one-decision-at-a-time chat view), the answer-line check, the delivery state, and the blind-read grade over canned reader output. The reader is tools-free: the parent runs the checks and passes the results in. A card passes only when the script gate and the blind-read grade both pass, and a pass is never written as owner approval.

Covers: REQ-917001, REQ-917002

Acceptance criteria:
- Removing each required card field in turn, or setting it empty, makes `pack` fail naming card and field; removing the do-nothing option fails coverage; a pass decided by word count alone is refused.
- A card with a passing script gate and a failing blind read is not delivered as passed; READY, PARTIAL, BLOCKED and EMPTY states are produced by tests for a ready pack, a card that exhausts two repairs, a blocked dependent, and zero decisions.
- The rendered pack and chat view contain no text that says or implies owner approval of a pick; `blind-score` rejects an invented legend line in canned reader output.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Task 19: Build recording, run assembly, the version guard and the collision report

Depends on: Task 5, Task 6, Task 15, Task 16, Task 17, Task 18

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 9 and 11 ("Contract", "Version guard", "Long runs"); `./source.md` sections 5 (S9) and 7 (B1 answered, option a); `.dev/issues/917/spec/contract.md` sections 4 and 5; `.dev/issues/917/owner-direction-20261217-addendum-2.md` row 6. Create `src/superclaude/cli/review/decide/pipeline/record.py`, `run.py` and `collision.py`, finish `src/superclaude/skills/sc-decide-protocol/refs/stages.md` (one row per stage with inputs, outputs, gate id and agent), and replace the `contract`, `answer` and `record-plan` stubs. `run.py` holds the stage order, the call cap, `max_parallel`, the stage timeout with a background state file for a stage over 120 seconds, the digests of the rubric, the stage table, the card template, the legend parser and the agent files, resume that refuses a run whose digests differ, and the states READY, PARTIAL, EMPTY and AWAITING_OWNER. `contract` prints the schema strings, the module version and the minimum CLI version. `collision.py` reports "independence unknown" when `models.jsonl` shows two roles served by one model or an unknown served model, and records every overlap in `models.jsonl`; as the owner answered B1 option (a) "for now", the grader, the reader and the collector (the gate instruments) are exempt from the collision warning while their overlap is still written to `models.jsonl`, and every other overlap is reported. Edit the section 6 note of `.dev/issues/917/spec/decide-spec.md` with a revision line that records the exemption and names issue 1438 as the follow-up that may replace it.

Covers: REQ-917004, REQ-917005, REQ-917006

Acceptance criteria:
- A changed rubric file, stage table or agent file makes resume refuse the run; a schema mismatch exits 22 with a named error; the `contract` output carries the schema strings and the minimum CLI version (a test), and the version-guard text of Task 7 is the one the skill prints for an older CLI.
- A `models.jsonl` with one served model for two seats gives "independence unknown" and no independence pass; a deep run whose grader and judge are on the same model is exempt from the warning but the overlap is present in `models.jsonl` (a test for each); a seat that collides with another seat is reported.
- `answer` re-enters only the cards the answer names in `edges.json`, `record-plan` rejects an edit for an unanswered card, and a card that used its two repairs gets exactly one more after an owner answer; each has a test.
- The write-set test of Task 8 is extended in this task's own test file to a stubbed standard run.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Task 20: Write the pipeline test suite of spec section 12

Depends on: Task 19

Builds from: `.dev/issues/917/spec/decide-spec.md` section 12 (items 1 to 13, 15 and 16) and section 11 ("Long runs"). Create `tests/skills/test_decide_pipeline_suite.py` and its fixtures in `tests/skills/decide/fixtures/` with the hash manifest: the converted exemplar replay and the counterexample as invented equivalents, field deletion, forged-authority mutations, reader and render mutations, owner-answer re-entry, the 40-card partial pack, served-model collision, boundaries (0, 1 and 40 decisions), recording and resume, contract and version guard, the exit-code collision test (20, 21 and 22 against the codes other tools use), owner answer through the CLI, the engine-edit guard, and the tools-free reader. The 40-card live dry run is not written here; the stage-timeout and call-cap stop are tested with a fake clock.

Covers: REQ-917007

Acceptance criteria:
- `uv run pytest tests/skills/test_decide_pipeline_suite.py -v` passes and each of the listed groups has at least one test that fails when its mutation is removed from the code under test (shown by a mutation case in the file).
- The fixture manifest hashes every fixture; no fixture holds text copied from a private session file.
- The exit-code collision test lists the codes it checks and fails when a new tool uses 20, 21 or 22 for a different meaning.

## Phase 7: Invocation on top of issue 1623 (drafts only)

## Task 21: Record the Track C measurements and the delivered state of the ask rows

Builds from: `./source.md` head sections R1 and R3 and section 5 row S10; `.dev/issues/917/tracks/track-c/merged-requirements.md` section 7 rows S1 to S6 and section 9 case 14. This task edits no source file. It writes two files in `./artifacts/`. `./artifacts/track-c-measurements.md` holds the two measurements of row S10 and one line that reads exactly `sweep engine: running` or `sweep engine: not running`: the ask delivery time (for the most recent asks, up to 20, in the ledger files `.dev/decisions/*.jsonl` of the Coordinator checkout, read with `superclaude asks outstanding` and plain file reads, the seconds from the `asked_at` of each `asked` line to its `at`, with their median) and the transcript size (the byte size, by `stat` only and with no content read, of the ten largest and the median of the session transcripts in the Claude project folder of this checkout); a value that cannot be measured now is written with the reason and the names of the tasks it blocks (none of this plan's tasks waits for either number). `./artifacts/ask-format-dependencies.md` states, for each of the old rows S1 to S6 and with a `file:line` citation read in this task, whether it is delivered: S1 by `MACHINE_PREFIXES` in `src/superclaude/cli/sweep/asks.py` (the `[coordinator` entry) and `tests/sweep/test_coordinator_prefix.py`; S2 to S4 (questions written in files) by `_file_asks` in `src/superclaude/cli/sweep/asks.py` and the `ask_format:` frontmatter of issue 1298, which is the one file format, with the remaining gap named (the ledger event table of `docs/reference/decision-ledger.md` lists `kind` `file` as reserved, so a file ask is detected by the sweep but not yet stored or closed in the ledger of issue 989) and listed as a follow-up candidate for the owner, never built here; S5 by the reopen branch of `observe` in `src/superclaude/cli/asks/store.py` and `tests/asks/test_reopen_relay.py`, with the note that it applies to a row whose resolution is `reply_observed`; S6 by the `multi_select` flag on the row (no code reads a question count, so none is added). The names of issues 989 and 1298 appear in the file.

Acceptance criteria:
- `./artifacts/track-c-measurements.md` holds the line `sweep engine: running` or `sweep engine: not running` and, for each of the two measurements, a value with its method or the reason it could not be measured.
- `./artifacts/ask-format-dependencies.md` has one row for each of S1 to S6, each marked delivered or not delivered with at least one citation that exists, and a follow-up-candidate line for the `file` kind gap.
- `uv run pytest tests/asks tests/sweep -v` passes and its result line is copied into `./artifacts/ask-format-dependencies.md`; no file under `src/` or `tests/` is changed by this task.

## Task 22: Run Decide at the depth of the ask's category in `asks decide build` and `route`

Depends on: Task 1, Task 7, Task 8, Task 19

Builds from: `./source.md` head sections R1, R2 and R4 and section 4.3; `src/superclaude/cli/asks/decision_decide.py` (`build_refusal` line 148, `build_request` line 202, `_rule` line 353 with the `unknown_config` check at line 382, `route` line 401), `src/superclaude/cli/asks/decide_commands.py` (`build_command` line 242, `route_command` line 339) and `docs/reference/decision-ledger.md` (sections "`superclaude asks decide`" and "Routing a Decide result"). This task changes that code in place and builds nothing beside it. Add the option `--depth quick|standard|deep` to `build`; without it the depth follows the ask's category as source section 4.3 says: `open-decision` and `prior-answer` give `standard`, `high-stakes` gives `deep`, and a `fact` ask with two or more options gives `standard`; the request's `config` is the depth word, or `quick-t3` for `quick`, so the depth rule of Task 1 applies and the request carries no model id. The refusal `already_decided` fires only when a `decided` line of the same pipeline already exists for the ask id, so a shadow pair (Task 25) and the single `deep` rerun after a READY `standard` result of low confidence do not collide; `build_refusal` takes the depth for that. `route` replaces the check `result.config != "v0"` with a check that the result's `config` equals the `config` of the request it was built for (token `unknown_config` stays for a mismatch, so a result of another configuration is never read as this one), and gains the token `not_verified`, placed right after `unknown_config`, for a result whose `verified` is false (a quick result); a result with no `verified` field (a `v0` result) is unchanged. `route` also writes the picked option id as `pick_option_id` on the `decided` line (a key the ledger accepts without a version bump) beside `pick`. `--live` is not touched: its name, its default (off) and its meaning stay as they are, `route` without it still gives `escalate` with `shadow_phase`, and no code path sets it. `docs/reference/decision-ledger.md` changes with the code (the `build` row, the `already_decided` row, the new token in the route table and the `decided` event row) and `tests/asks/test_decision_decide_docs.py` keeps the document and `ROUTE_TOKENS` and `BUILD_REFUSALS` equal. Edit the existing tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py` and `tests/asks/test_decision_decide_commands.py` in place where their expectations change (the `v0` default config, `already_decided` for any line, `unknown_config` for a non-`v0` config).

Acceptance criteria:
- A test per category shows the default depth (`open-decision` to `standard`, `prior-answer` to `standard`, `high-stakes` to `deep`, a two-option `fact` to `standard`) and that `--depth quick` writes `config: "quick-t3"`; the request passes `superclaude review decide intake` and carries no key of `FORBIDDEN_FIELDS` of `src/superclaude/cli/review/decide/contract.py`.
- A second `build` for an ask with a `decided` line of another pipeline is accepted; a second `build` of the same pipeline exits 2 `already_decided` (a test each).
- A READY, high-confidence `standard` result routes to `shadow_phase` without `--live` and to `answer` only with `--live`; a result whose `config` differs from the request's gives `unknown_config`; a quick result with `verified: false` gives `not_verified` and is still recorded with pipeline `quick`; a `v0` result with no `verified` field routes as before; the `decided` line carries `pick_option_id` (a test each).
- A test pins `--live` as a flag with default off on `route` and shows that no module under `src/superclaude/cli/asks/` passes it.
- `uv run pytest tests/asks -v` passes, including `tests/asks/test_decision_decide_docs.py` and `tests/asks/test_spec_examples.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decide_commands.py:242

## Task 23: Update the coordinator's Decide step for depth by category

Depends on: Task 22

Builds from: `./source.md` head section R1 and sections 4.3, 6.2 and 5 (S7); `.dev/issues/917/tracks/track-c/merged-requirements.md` section 7 (rows C1, K1) and the Owner decisions block; `.dev/issues/917/owner-direction-20261217-addendum-1.md` section 1 (OD-1 answered "Yes") and `.dev/issues/917/owner-direction-20261217-addendum-2.md` row 3 (OD-3 answered "Not yet"). Edit `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` once (Task 28 edits it again afterwards); create no new ref file. The step names the class of each ask by its ledger category and the depth by Task 22: class F (`fact`): no Decide run, the coordinator looks the answer up and replies with `asks decide reply-text --kind fact` and a cited source; class P (`prior-answer`): handled as class D at `standard`, the earlier owner words shown beside the new question, the coordinator never reusing the earlier answer by itself (OD-3 "Not yet"; the older row C4 is not built); class D (`open-decision`, and the default when unsure): `standard`; class H (`high-stakes`): `deep`, plus one `deep` rerun (`build --depth deep`) per ask id when a READY `standard` result had `low` confidence; class N (`owner-only`): no Decide run. The coordinator never selects `quick` outside the shadow phase, a result with `verified: false` is never relayed as an owner label or as class P evidence, and when a person asks for `quick` the line to the person says "unverified, no evidence checks run". The brief of the one-shot subagent states that it never sets `CLAUDE_CODE_SUBAGENT_MODEL` or a remapping spawn hook and that it starts only after the seat files are installed (source section 5, S7), and that a relay whose worktree is the Coordinator checkout is shown to the person and never run through Decide (the loop guard). The paragraph on live answering stays as it is: `--live` only when the owner's own chat words that allow it are recorded word for word in the run notes; until then every result is a draft shown as "a recommendation, not an owner decision". Add `tests/skills/test_coordinator_decide_depth.py`.

Acceptance criteria:
- `refs/watch.md` carries the five class rows with the depths above, the `deep` rerun rule, the never-`quick` rule, the `verified: false` rule, the S7 sentence and the loop guard; the new test fails when each of these is removed (a mutation case in the file).
- The new test also fails when the sentence that allows `--live` only on the owner's recorded words is removed, and shows that no example command line in `watch.md` passes `--live` by itself.
- `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_return_contract.py`, `tests/skills/test_coordinator_startup_contract.py` and `tests/skills/test_worker_contract_decide.py` keep passing (the dependents of the coordinator files).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:12

## Task 24: Check owner answer OD-5 against the Worker Contract and pin it

Builds from: `.dev/issues/917/tracks/track-c/merged-requirements.md` section 7 row C7 and the Owner decisions block; `.dev/issues/917/owner-direction-20261217-addendum-2.md` rows 2 and 5 (OD-2 answered "Yes" with a condition, OD-5 answered "yes"); `./source.md` head section R3 (row 24 of the disposition table). OD-2 is delivered by issue 1623 (the cited-fact reply labelled "Not an owner decision" and the receiving worker's own check of the cited evidence, in the paragraph "Decide on a relayed Dispatch question (issue 1623)" of `src/superclaude/core/WORKER-CONTRACT.md`, pinned by `tests/skills/test_worker_contract_decide.py`); this task does not touch it. For OD-5 read the steps A1b and A3 and the rows S14 of `src/superclaude/core/WORKER-CONTRACT.md` as they stand and decide, limit by limit, whether the text already says that the one typed copy of a sent reply into an idle Dispatch worker is allowed for supervised Dispatch workers only, never for a marker-only ask (an S14 terminal ask) and never for a Ruling. A limit that is missing is added as one sentence (the only edit of the file by this plan); a limit that is present is not repeated. Add `tests/skills/test_worker_contract_od5.py`, which pins the three limits by phrase and fails when any one is removed.

Acceptance criteria:
- The task's closing note in `./artifacts/od5-check.md` lists the three limits, the `file:line` where each holds (or the sentence added), and states that OD-2 needs no edit.
- The new test fails when each of the three limits is removed (a mutation case each); `tests/skills/test_worker_contract.py` and `tests/skills/test_worker_contract_decide.py` pass.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:199

## Phase 8: The deployment and testing phase (shadow runs), results to GitHub

## Task 25: Build the shadow commands on the ask ledger

Depends on: Task 22

Builds from: `./source.md` head sections R4 and R5 and section 4.5; `.dev/issues/917/owner-direction-20261217-addendum-3.md` decision 2 (SH-1 widened, SH-2 accepted, SH-4 items 1 and 2: "yes to proposal for getting reuslts on github"). Create `src/superclaude/cli/asks/decision_shadow.py` (pure functions, standard library only) and add three subcommands to the `asks decide` group in `src/superclaude/cli/asks/decide_commands.py`, with the ledger reference of `docs/reference/decision-ledger.md` (Task 22 edited both before). `shadow-pair <ask id>` prints JSON with the class and the pair from the ask's ledger category: `fact` is class F, complexity `fact`, pair `standard` and `quick`; `prior-answer` is P, `routine`, `standard` and `quick`; `open-decision` is D, `open`, `standard` and `quick`; `high-stakes` is H, `high-stakes`, `deep` and `quick`; only `owner-only` (class N) gives an empty pair; an ask with no category exits 2 `no_category`. `shadow-map <ask id> --option <option id|other>` records the coordinator's mapping of the person's chat words to an option id (`o1`, `o2`, ...) or `other` as one `human_option` annotation (an open-set event, no version bump) with the event id `human_option:<ask id>`; the same call again adds nothing and a different option under the same id is refused `event_conflict`. `shadow-record <ask id> --worktree <path> --login <login>` needs the ask answered (else exit 2 `not_answered`) and a `--worktree` that git lists as a registered checkout, and appends one JSON line to `<path>/.dev/decide/shadow/<login>/<issue>-<worktree>.jsonl` (`<issue>` is the number in the worktree folder name `issue-<N>...`, else `noissue`; the folder is made if absent; a symbolic link anywhere on the path is refused; the line is appended with `O_APPEND` and `O_NOFOLLOW`; a line for an ask hash already in the file is not written twice). The line holds `v`, `ask_hash`, `question_hash` and `options_hash` (the first 16 hexadecimal characters of the sha256 of the ask id, the stored question and the stored options), `class`, `complexity`, `pair`, `asked_at`, `answered_at`, `human_s` (seconds from asked to answered, null when unknown), `human` (the mapped option id or `other`, null when no `human_option` exists) and `runs`: for each `decided` line of the pair its `pipeline`, `config`, `pick_option_id`, `state` (READY, PARTIAL, EMPTY, BLOCKED, timeout or failed, from the line's status and route), `tokens` and `seconds` (null when unknown, never zero); an ask with no run (class N, or a fact ask that `build` refused for fewer than two options) gets `runs: []` and a `reason`. The line holds no question or option text. The coordinator, not the worker, writes into the worker's checkout: this is an outward write into another checkout and the command help says so. Add `tests/asks/test_decision_shadow.py` with an invented-text ledger fixture, and update `docs/reference/decision-ledger.md` (the `human_option` annotation and the results file format) so `tests/asks/test_spec_examples.py` still parses every example.

Acceptance criteria:
- `shadow-pair` returns the pair of each of the five categories as listed (class F gives `fact` with `standard` and `quick`; only N is empty; SH-1); a mutation case in the test fails when the class F pair is changed or the N pair is made non-empty.
- A results line contains none of the question or option words of the fixture (a test scans the line), carries the hashes and option ids only, and a second `shadow-record` of the same ask writes no second line; a path with a symbolic link and a `--worktree` that git does not list are refused (a test each).
- A PARTIAL, an EMPTY, a BLOCKED and a timed-out run each keep their own `state` in `runs`, a run with no `models.jsonl` rows has `tokens` and `seconds` null and `state` failed, and a class N ask and a one-option fact ask each write `runs: []` with a `reason` (a test each).
- `uv run pytest tests/asks -v` passes, including `tests/asks/test_decision_decide_docs.py` and `tests/asks/test_spec_examples.py`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decide_commands.py:339

## Task 26: Build the weekly tally from `integration`

Depends on: Task 2, Task 25

Builds from: `./source.md` head section R5 item 5 and section 4.5 (the scoring table columns and the exit rule SH-3); `.dev/issues/917/owner-direction-20261217-addendum-3.md` decision 2 item 5. Create `src/superclaude/cli/review/decide/invoke/shadow.py` (standard library only; imports no module of the eval or pipeline packages) and replace the `shadow-tally` stub of Task 2. `shadow-tally [--since <date>] [--ref <ref>] [--out <file>]` (default ref `origin/integration`) lists the files under `.dev/decide/shadow/` at that ref with `git ls-tree -r --name-only` and reads each with `git show <ref>:<path>`, reads the lines of Task 25 (a malformed or newer-version line is skipped and counted), keeps lines whose `asked_at` is on or after `--since`, and writes a CSV with a leading `login` column and then exactly the thirteen columns of source section 4.5 (`ask_id` holds the ask hash): `ask_id`, `complexity`, `answer_quick`, `answer_default`, `answer_deep`, `answer_human`, `tokens_quick`, `time_quick_s`, `tokens_default`, `time_default_s`, `tokens_deep`, `time_deep_s`, `time_human_s`; a column of a depth not in the pair is empty and a failed run is written `failed`. It prints a summary per login and for everyone: counts per complexity, agreement of each source with the human answer, medians of tokens and time per source (a failed run is left out of the medians and its count printed), the count of each `state` per source, the number of days the records span and the number of asks with a human answer (the two numbers of the exit rule SH-3: at least seven days and at least 30 answered asks). Add `tests/review/decide/test_shadow_tally.py` with a temporary git repository that holds the results files of two logins on a branch.

Acceptance criteria:
- The CSV has the fourteen columns in that order, a depth not in the pair leaves its three cells empty, and a failed run is written `failed` and is not counted in the medians (a test each).
- For 29 asks over 8 days the summary reports the count rule as not met; for 30 asks over 7 days it reports it met (a test each).
- The command reads only through `git ls-tree` and `git show` and writes only the file named by `--out`; the module imports no module of the eval or pipeline packages; the `shadow-tally` stub text "not built" is gone and `tests/review/decide/test_subcommand_registry.py` still passes unedited.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

## Task 27: Carry the shadow results to GitHub with each worktree's work

Depends on: Task 25

Builds from: `./source.md` head section R5 items 3 and 4; `.dev/issues/917/owner-direction-20261217-addendum-3.md` decision 2 items 3 and 4. Edit `CLAUDE.md` (the section "ABSOLUTE RULE: `.dev/tasks/` Is Always Staged", line 37) and `src/superclaude/core/CLAUDE.md` (rule 4, line 37) so `.dev/decide/shadow/` has the same always-staged rule as `.dev/tasks/` (staging is not committing; never gitignore it, never leave it untracked). Edit `scripts/worktree_cleanup.py` to add a ninth rule beside `_rule8` (line 2495): a worktree is kept, with the reason `shadow results not on GitHub`, when a file under its `.dev/decide/shadow/` has no identical blob in a commit reachable from a remote-tracking branch (read with git only; an unreadable state keeps the worktree), and edit `src/superclaude/commands/worktrees.md` (its rule count and the rule list in the description) to match; the existing tests in `tests/worktree_cleanup/` that count the eight rules are edited in place. Add a path to `/sc:closeout` for an issue closed without a pull request: edit `src/superclaude/commands/closeout.md` and `src/superclaude/skills/sc-closeout-protocol/SKILL.md` and add `src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md`, so that `/sc:closeout --no-pr --issue <N>` (only for a closed issue that has no pull request) commits only the results files of that issue's worktree on the issue branch and hands the push and the pull request to `/sc:pr-submit --monitor 3 --head <branch>` (never a bare `gh pr create`; the repository is named `IronbellyOrg/IronClaude`), changes no other file, and prints the pull request URL. Add `tests/skills/test_closeout_shadow_results.py` and `tests/unit/test_shadow_results_rules.py`.

Acceptance criteria:
- `git check-ignore -v .dev/decide/shadow/dev/issue-1-x.jsonl` prints nothing (a test), and both rule texts name `.dev/decide/shadow/` next to `.dev/tasks/`.
- A worktree whose results file is not on any remote-tracking branch is kept with the reason `shadow results not on GitHub`, one whose file is on a remote-tracking branch is not kept for this reason, and one whose git state cannot be read is kept (a test each in `tests/worktree_cleanup/`); the existing tests of the other rules pass.
- The closeout reference says that only the results files are committed, that the pull request goes through `/sc:pr-submit --monitor 3`, and that the repository is named explicitly; the new test fails when each of these is removed.
- Start state: none, reads no runtime id at start: src/superclaude/commands/closeout.md:9

## Task 28: Add the shadow on/off setting and the coordinator's shadow step, and write the notes

Depends on: Task 23, Task 25, Task 26, Task 27

Builds from: `./source.md` head sections R4 and R5 and sections 4.5, 4.6 and 7 (SH-1 to SH-4); `.dev/issues/917/owner-direction-20261217-addendum-1.md` sections 2 and 3 and `.dev/issues/917/owner-direction-20261217-addendum-3.md`. Add `SHADOW_ENABLED_DEFAULT = True` to `src/superclaude/cli/asks/decision_shadow.py` and the subcommand `asks decide shadow-status` in `src/superclaude/cli/asks/decide_commands.py`, which prints `on` or `off`: `off` when the environment variable `SUPERCLAUDE_DECIDE_SHADOW` is `off` or `0`, else the shipped default, so every developer's coordinator runs the phase with no setup (SH-4 item 6; a later release flips the constant when the exit rule SH-3 is met). Edit `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` (created by issue 1623 and edited by Task 23): when `shadow-status` prints `on`, for each ask of class F, P, D or H (SH-1 widened) the coordinator, after the relay has been shown to the person, starts the two decision runs of the pair printed by `shadow-pair` in parallel (one `build --depth <d>` and one one-shot subagent each, then `route` without `--live`); for an ask of class N, and for a fact ask that `build` refuses for fewer than two options, it starts no run and the row is written with empty runs; the person's answer goes to the worker at once and is never delayed; the results are held until the person has answered and are never relayed to the worker or shown to the person as an answer during the phase; once the person has answered it maps the person's chat words to an option id with `shadow-map` (`other` when the words name no option or are unclear, so the human column is filled one way), then runs `shadow-record --worktree <the worker's checkout> --login <its GitHub login>`; the worker's normal commit and pull request carry the file (Task 27). Add `tests/skills/test_coordinator_shadow_step.py`, which asserts the rules above (never delayed, held until answered, never relayed during the phase, the mapping rule, the N-only row rule, the class F pair rule, the `shadow-status` switch) appear in the file and fails when each is removed. Write `./artifacts/shadow-phase-notes.md` with: the investigation result for issue 531 from source section 4.5 (do not wait for it; the record fields are importable later), the three draft comments for issues 989, 1298 and 531 that already exist in `.dev/issues/917/issue-comments-989-1298.md` (posting them is the coordinator's outward action, not done here), the host steps that start the one-week run (the sweep engine running, issue 1399; the coordinator running; this plan builds the recorders and not the week), one line that SH-3 stands as written, one line that lists the six parts of SH-4 with the task that builds each (items 1 and 2: Task 25; item 3: Task 27; item 4: Task 27; item 5: Task 26; item 6: this task), and one line on the stated limit that a fact ask with fewer than two options gets no run. The task also runs `uv run pytest tests/review tests/skills tests/agents tests/asks tests/sweep tests/worktree_cleanup tests/unit -v`.

Acceptance criteria:
- `shadow-status` prints `on` with the variable unset and `off` with it set to `off` or `0` (a test each); `refs/watch.md` carries the shadow step with the three rules, the mapping rule, the N-only row rule and the class F pair rule, and the new test fails when each is removed; `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_coordinator_guide_load.py` and `tests/skills/test_coordinator_decide_depth.py` keep passing.
- `./artifacts/shadow-phase-notes.md` exists with the parts named above, the SH-4 line naming all six parts and their tasks.
- The combined pytest run passes entirely, with no expected failure (G-769).
- Start state: none, reads no runtime id at start: src/superclaude/cli/asks/decide_commands.py:339

## Phase 9: Study 3 and the closing report

## Task 29: Create and freeze study 3

Depends on: Task 14, Task 19, Task 20

Builds from: `./source.md` section 4.4 (study 3 row and the wide-margin threshold); `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.7 and 18.9. Create `.dev/decide-eval/studies/owner30-s3/` as Task 12 creates study 2: the same cases copied by hash check, the same scorers, and arms `v0`, the quick arm with the highest Q in study 2's `report.md` (ties go to the lower median wall time), `standard`, `deep`, and `deep-opus` (eval-only, as the owner answered B6). Its `analysis-plan.md` repeats the frozen fields `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` from study 2 (M01). An arm whose picker id Task 11 found not served is left out with the reason in `analysis-plan.md`. If an owner decision changed the constants, study 3 records that and the earlier measurements are marked not comparable. Reuse or rerun the judge calibration by the study 2 rule, run `uv run pytest tests/review tests/skills/test_decide_pipeline_suite.py -v` (M02; the suite file exists by Task 20), then `eval freeze`, stage the folder and run `eval leak-guard`; the commit is the coordinator's, requested by one `DECISION NEEDED:` line as in Task 12, and the task finishes when `eval verify --require-committed` exits 0.

Acceptance criteria:
- The thirty case hashes equal study 1's, `v0` is present, the two `wide_margin_*` fields hold 0.75 and "no lower" and the scorers-group hash changes when either changes (M01), and `eval verify --require-committed` exits 0 before any scored call exists.
- `analysis-plan.md` names the quick arm chosen and the rule that chose it.

## Task 30: Run LR-7, the study 3 live run

Depends on: Task 11, Task 29

Builds from: `.dev/issues/917/design-spec.md` sections 5.1 to 5.3 and 5.6; `./source.md` sections 5 (S2) and 6.3. This is live run LR-7, which the owner starts (owner, 2026-12-23): this task makes no live call itself and ends its first pass with one `DECISION NEEDED:` line that names LR-7 and its ready command; once the owner has started it, the task goes on as follows. Run `eval verify` and `eval run` for every arm of study 3 as Task 13 does, with the canary of Task 10 run again before the first call of a `decide` arm.

Acceptance criteria:
- `eval verify` exits 0 before the first call and before each repeat; the canary passes before the first `decide` call and a failure stops the study.
- Each arm's call count lies inside its planned count (a range for an arm with data-dependent calls, M04) less the calls its stop rules prevented, written in the run notes; every output file records `freeze_root`.

## Task 31: Judge, score and report study 3 and close the measurement table

Depends on: Task 30

Builds from: `.dev/issues/917/design-spec.md` sections 5.4 and 5.5; `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.9; `./source.md` section 4.4. Run `eval judge`, `eval score` and `eval report` for study 3, write the report files, and write the closing table of Track B section 18.9 under `./artifacts/measurement-table.md` with each row filled from study 2 or study 3 or marked not measured with the reason (decision quality per arm; standard against deep, time and tokens; the Sonnet seat proof level; the weaker-grader arm only if the owner asked for it). Write `./artifacts/b6-margin.md`: the bad-decision count of `deep-opus` and of the best non-Opus configuration, the consistency share of each (the share of cases where all repeats agree) and the verdict (the bad count at most 0.75 times the other's and the consistency no lower, as frozen) (M01); when the verdict is yes, end the task with one `DECISION NEEDED:` line proposing the production move of the Opus seat file (a separate change), and make no edit.

Acceptance criteria:
- The report holds Q with its intervals, agreement, the better, worse, equal and unknown counts and the failed and INVALID counts for each arm; `eval leak-guard` exits 0 on the staged files.
- `./artifacts/measurement-table.md` has one row per number marked unmeasured in Track B section 18.9, none left blank, and `./artifacts/b6-margin.md` states both bad counts, both consistency shares and the verdict (M01).
