---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-iterPlanStrip-20261218-233724
version: "1"
priority: Medium
created_date: "2026-12-18"
---

# Strip the iteration planning skill and finish it

Source: ./source.md
Goal: The `sc-iteration-plan-protocol` skill keeps its flow and the scripts that replace model work, loses the run machinery around them (locks, receipts, fingerprints, worker guard, review ledger rounds, seven-state journal, watcher-readiness check), and gains card reuse, owner/feature/story handoff files, refresh and the close call to the ClickUp skill, so a run can end `complete`.

## Constraints

- Work only in `src/superclaude/skills/sc-iteration-plan-protocol/`, `src/superclaude/commands/iteration-plan.md`, `src/superclaude/agents/iterplan-worker.md`, the iteration-plan tests, the worker guard hook and its tests, and the references the source lists. Do not touch the ClickUp skill or its tests.
- Tests: one per script behaviour that stays. No broken-copy tests, no test per error code, no tests for removed machinery. The owner ruled these out; if a reviewer asks for them, answer that.
- Kept-behaviour tests that pass today must still pass after the cut: fix the code, not the test.
- Edit under `src/superclaude/` and the repo paths only; never stage `.claude/` mirrors.

## Phase 1: Strip the run machinery

## Task 1: Replace the run state with a plain run

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py` to about 150 lines: keep `StateError`, `slug`, `safe_join`, `utc_now`, `iso`, `Run`, `open_run`, `create_run`, `append_record`; add a plain `state.json` of `{"waves": {...}, "approval": null}` with `end_wave(run, n)` (marks wave n ended and clears every later wave), `ended_waves(run)` and `next_wave(run)`. Delete the run lock, take-over, hashes, receipts, `rebuild_state`, `plan_hash` machinery, `config_slice`, `wave_input_hash`, install fingerprints, `check_overwrite`, backup logic, `quiet_status`, the `ends_*` functions and `UNBUILT_*`. Add a small `plan_code(run)` (first 12 hex of sha256 of `apply-plan.tsv` plus `plan/map.json`). Shrink `scripts/lib/workers.py` to `FILL`, `STUB_FIRST_LINE` and `matches_stub` only. Remove the `quiet`, `worker` verbs, receipts, the lock and `--rebuild` guard from `scripts/iterplan.py` (driver keeps verb registry, one `ITERPLAN` line, exit codes, record log), and make each checker verb call `state.end_wave`. Update `cards.py`, `themes.py`, `links.py`, `selection.py`, `writeplan.py`, `rulings.py` for the removed names (`state.load_state`, `state.save_state`, `state.quiet_status`, `state.links_repeat_safe`, `state.WAVE_INPUTS`): a stub is checked once, without quiet time; a ruling clears the waves it feeds through `state.end_wave`-style clearing.

Acceptance criteria:
- `state.py` is under 200 lines and `workers.py` under 60; `grep -rn "receipt\|take_over\|quiet_status\|check_install\|plan_hash" src/superclaude/skills/sc-iteration-plan-protocol/scripts` finds nothing.
- Callers `cards.py`, `themes.py`, `links.py`, `selection.py`, `assignment.py`, `workmap.py`, `writeplan.py`, `live.py`, `rulings.py` and `iterplan.py` import and run without error; `uv run pytest tests/skills/iteration_plan/test_select.py tests/skills/iteration_plan/test_assign.py tests/skills/iteration_plan/test_map.py tests/skills/iteration_plan/test_tables.py tests/skills/iteration_plan/test_keys.py -q` passes.
- A new test in `tests/skills/iteration_plan/test_state.py` (rewritten, short) shows ending wave 3 clears waves 4 and later and that `next_wave` names the first wave not ended.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1

## Task 2: Strip the team file, intake and branch roles

Depends on: Task 1

Cut `scripts/lib/config.py` to the keys later waves read (organization, project number, iteration field, time zone, repositories, people with access and capabilities, writer, areas, capability tags, features, light profile, writes switches, run root, `clickup_skill`) with refusals only for: file missing, not JSON, wrong schema, placeholder values, a token pattern, a bad login; drop `publish_skill`, `publish_monitor`, `handoff.folder/pr_role/read_role`, the pointer extras. Cut `scripts/lib/intake.py`: keep auth, writer check, repository reads, Project and Iteration resolution, iteration pick, org issue fields, people access; drop review-engine check, identity reads, approver-rule and watcher-ready reads, `config_diff`, `amend`, `ensure_unbuilt_lines`. Delete `scripts/lib/branches.py` and the branch-role wait unless a kept module reads it (then keep the smallest piece). Update `templates/team.example.json`, `data/vocabulary.json` and the intake verb in `iterplan.py` (drop `--amend`, `--session-model`).

Acceptance criteria:
- `config.py` and `intake.py` together are under 700 lines; `tests/skills/iteration_plan/test_config.py` and `test_intake.py` keep one test per kept behaviour (valid file loads, missing file, placeholder refused, intake records facts, writer mismatch stops) and pass.
- `facts.json` still holds `iteration.id`, `iteration.title`, `iteration.start`, `iteration.end` and the repository ids the later waves and the ClickUp skill read.
- `tests/skills/iteration_plan/test_branches.py` is deleted together with `branches.py`, or kept if a kept module still imports it.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:1

## Task 3: Strip map checks, remove the guard hook, error codes and dead data

Depends on: Task 2

In `scripts/lib/mapcheck.py` keep about six checks that catch a wrong plan (each selected story in exactly one task with one owner; the owner can write to the repository; no dependency cycle and lanes in dependency order; theme and feature membership agree with `plan/map.json`; `PLAN.md` counts equal map counts; no time figure or bare issue number in owner-facing text) and delete the other checks. Delete `src/superclaude/hooks/scripts/iterplan-worker-guard.sh`, `tests/hooks/test_iterplan_worker_guard.py`, `tests/hooks/test_iterplan_guard_lists.py`, the hook entry in `src/superclaude/cli/install_hooks.py` and `tests/cli/test_install_hooks.py`, and the `hooks:` block in `src/superclaude/agents/iterplan-worker.md` (keep the plain agent with tools Read, Grep, Glob, Edit; remove the "guard binds you" text); fix `tests/agents/test_agent_frontmatter_policy.py`, `tests/skills/test_worker_contract.py` and `src/superclaude/core/WORKER-CONTRACT.md` mentions. Shrink `data/error-codes.json` to the codes the session acts on and delete the removed ones from the driver and `SKILL.md`; drop `data/thresholds.json` keys for quiet time, deadlines and watcher caps that no kept code reads.

Acceptance criteria:
- `mapcheck.py` is under 250 lines; `tests/skills/iteration_plan/test_map.py` keeps one test per kept check plus the plan-building tests and passes.
- `git grep -n "iterplan-worker-guard\|iterplan_worker_guard"` finds no tracked file outside `.dev/tasks`, `.dev/archive` and `CHANGELOG.md` history lines; `uv run pytest tests/agents/test_agent_frontmatter_policy.py tests/cli/test_install_hooks.py tests/skills/test_worker_contract.py -q` passes.
- Start state: none, launch path unchanged: src/superclaude/cli/install_hooks.py:1

## Phase 2: Strip review, apply, live and close

## Task 4: Reduce the review to one fresh reviewer with one re-check

Depends on: Task 3

Delete `scripts/lib/review.py` and the ledger, fix-map, cap and `superclaude review` calls in `scripts/lib/qa.py`, `iterplan.py`, `brief.py`, `apply.py` and `closeout.py`. Keep `qa.run_reads` and `data/qa-reads.json` (live reads), the prompt and report stub (`templates/qa-report.md`, `templates/prompts/prompt-qa.md`, `templates/prompts/qa-checks/plan.txt`). Implement `prepare qa --target plan [--recheck]` and `check qa`: the report holds a verdict PASS or FAIL and findings, each with a quote that must exist in the candidate text, a blocking or minor grade and evidence; blocking findings are answered by rulings or a rebuild; one `--recheck` round is allowed; a blocking finding still open after the re-check makes `brief` and `ruling approve` refuse with a wait for the approver. Drop the links review target (links keep the worker report and `check links` only) and its check list.

Acceptance criteria:
- `qa.py` is under 300 lines and `review.py` is gone; `tests/skills/iteration_plan/test_review_loop.py` is rewritten to three short tests: a passing report ends the wave, a blocking finding holds the approval, a quote not in the candidate is rejected.
- `grep -rn "ledger\|fixmap\|E-ITER-REVIEW-CAP\|superclaude review" src/superclaude/skills/sc-iteration-plan-protocol` finds nothing.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/qa.py:1

## Task 5: Simplify live, the approval, the brief and apply

Depends on: Task 4

In `scripts/lib/live.py` keep one read that compares live values with the snapshot and reports drift as text; delete the carried projection files, `unanswered_drift`, `with_unanswered`, `stale_reason`. In `scripts/lib/brief.py` and the `brief`, `ruling approve` verbs keep the approval line `approved ap-<run id>-plan-<plan code>` with `without <kind>` and drop `accept-findings`; the plan code is `state.plan_code`. In `scripts/lib/apply.py` keep the dry run, `apply --approved`, one read-back after every write, never overwrite a set value, `Approved` last, restricted, failed and mismatch listed; replace `scripts/lib/journal.py` with a plain `apply-log.tsv` (row id, kind, issue, planned value, outcome of `written`, `already-correct`, `left-alone`, `skipped-closed`, `restricted`, `failed`, read-back value) and make a repeat of `apply --approved` skip rows already `written` or `already-correct`. Delete `scripts/lib/readycheck.py`, the `ready-check` verb and `tests/skills/iteration_plan/test_ready_check.py`; the brief still lists which stories carry the watcher trigger label.

Acceptance criteria:
- `apply.py` is under 600 lines and `journal.py` and `readycheck.py` are gone; `tests/skills/iteration_plan/test_apply.py`, `test_never_overwrite.py`, `test_release_order.py`, `test_approved_guard.py`, `test_rulings.py` and `test_gh.py` keep their kept-behaviour tests (no write before approval, wrong or changed-plan line refused, set value left alone, read-back after each write, `Approved` last, repeat is idempotent, only reads outside apply) and pass.
- Fix the code, not the tests, for every kept-behaviour test that failed because of the cut; tests of removed machinery (fingerprint, journal states, carried drift) are deleted.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py:1

## Task 6: Replace the closeout module with a short close

Depends on: Task 5

Rewrite `scripts/lib/closeout.py` and the `status` verb to under 200 lines: `status --run <dir>` prints the first wave not ended (resume) and the nine-key `iteration_plan_return` block; `status --final` closes the run (sets `record.md` first line to `Status: complete`). `outcome` is `complete` when the board write is read back and nothing waits on a person, `partial` otherwise, `stopped` on a stop; drop `published` or leave it null. Delete the `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT*`, `E-ITER-KIND-NOT-APPROVED` codes. Update `tests/skills/test_iteration_plan_return_contract.py` and `tests/skills/fixtures/iteration_plan_return/*.md` to the new block.

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_plan_return_contract.py tests/skills/iteration_plan/test_render_status.py -q` passes with one test for each of the three outcomes.
- The block keeps exactly its keys in order and `status --final` on a run with no unfinished wave and a verified board write prints `outcome: complete`.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:1

## Phase 3: Finish the missing parts

## Task 7: Add card reuse to prepare

Depends on: Task 6

In `scripts/lib/cards.py` and the `prepare` verb: compute a card key per issue as sha256 of the input file text, the areas list, the capability tags and the vocabulary text; look for finished cards (`Status: complete` batch files) with the same key in this run's `cards/` folder and the newest earlier run folder under `run_root`; copy those card blocks whole into `cards/reused.md` (status complete); clear stale `cards/batch-*.md` first; build batches and workers only for issues with no reusable card. `check cards`, `select` and every card reader read `cards/*.md`.

Acceptance criteria:
- A new test in `tests/skills/iteration_plan/test_checks_cards_buckets_links.py` (or a new `test_card_reuse.py`) builds a world, finishes cards, edits one issue, runs `prepare` again and shows exactly one batch with one issue and every other card present byte for byte in `cards/reused.md`.
- A leftover `cards/batch-*.md` from a larger earlier build cannot override a fresh card.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:1

## Task 8: Build the owner, feature and story handoff files (wave 8)

Depends on: Task 7

Add `scripts/lib/handoffs.py` and the verbs `build handoffs` and `check handoffs` (pure functions of the run files, like `build map`). Write `handoff/owners/<person id>.md` (the existing per-owner overview from `planrecord.overview_text` becomes the owner file: goal, stories in work order, lanes, what starts now, what needs another person first), `handoff/features/<feature id>.md`, `handoff/stories/<KEY>.md` (repository and number, title, owner, feature, theme, priority, size, start check, dependencies both ways, open questions with the recommended answer, route by type) and `handoff/stories.json` (key, repo, number, owner, feature, file). Each file carries a line `Repository` in backticks and a BUILT-START and BUILT-END comment pair around the built text. `check handoffs` fails when a selected issue has no story file or two, a story file names another owner, feature or repository than `plan/map.json`, an owner file lists a story the owner does not hold or misses one, a feature file lists another story set than the map, a file exists for an unselected issue, or the text breaks `render.check_text`. Add `templates/handoff/*.md` and a short `refs/handoffs.md`; register wave 8 in the driver.

Acceptance criteria:
- A new test file `tests/skills/iteration_plan/test_handoffs.py` builds the files from a small map and shows the three files agree, then one mutation per kind of disagreement (owner, missing story, extra file) is caught by `check handoffs` in one parametrized test.
- The files hold no em dash, no bare issue number and no time figure; `uv run pytest tests/skills/iteration_plan/test_handoffs.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/handoffs.py:1

## Task 9: Build refresh and the ClickUp close call

Depends on: Task 8

Make `pull --refresh` take a new snapshot stamp and write `refresh.md` (closed since, opened since, changed since by `updatedAt`, default branch re-read, state of every pull request a card names), then clear waves 2 and later; the session reruns from `prepare` with card reuse; implement `prepare place` (the `place` mode of `templates/prompts/prompt-merge.md`: new issues go to existing or new themes, existing members never change). Extend `status --final` and `refs/close.md` so the session, after the board write is verified, runs `/sc:iteration-clickup --plan-run <run dir> --iteration <iteration id>` (skill name from the config field `clickup_skill`, default `iteration-clickup`, iteration id from `facts.json`) and relays that skill's result block in `escalations` and `next`; this skill makes no ClickUp write. Remove the `pull --refresh` and wave 12 not-built stubs and the `NOT_BUILT_WAVE` table.

Acceptance criteria:
- A new test in `tests/skills/iteration_plan/test_pull_and_refresh.py` shows a refresh after one issue closed, one opened and one edited writes `refresh.md` with the three counts and clears waves 2 and later, and a `prepare` rerun starts workers only for the opened and edited issues.
- A test shows `status --final` names the ClickUp call with the run folder and iteration id as the `next` action when the board write is verified, and that no ClickUp call is made by the scripts.
- `grep -rn "not built in this version" src/superclaude/skills/sc-iteration-plan-protocol src/superclaude/commands/iteration-plan.md` finds nothing.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1

## Phase 4: Docs, references and gates

## Task 10: Rewrite SKILL.md, refs, the command and the replay

Depends on: Task 9

Rewrite `SKILL.md` to about 100 lines and one short ref per wave (`intake`, `snapshot`, `cards`, `themes`, `links`, `select`, `assign`, `map`, `handoffs`, `review`, `approve`, `apply`, `close`, `refresh`), listing the plan run files the ClickUp skill reads (`facts.json`, `config.lock.json`, `plan/map.json`, `keys.tsv`, `approvals.tsv`, `state.json`, `handoff/`) in `refs/return-contract.md`. Update `src/superclaude/commands/iteration-plan.md` flags to `--config`, `--iteration`, `--resume <run-id>`, `--refresh`, `--status <run-id>` and update `tests/commands/test_iteration_plan_command.py` and `tests/skills/test_iteration_plan_protocol.py`. Rewrite `tests/skills/iteration_plan/test_replay_fixture.py` so it plays the session offline over the recorded Iteration 4 shape (`fixtures/recorded/iteration4-shape.json`, `replay_data.py`, 129 stories, 5 features, 3 people) from `intake` through `build handoffs`, the review, the approval brief, apply against the fake Project and `status --final`, with the new flow. Delete test files of removed machinery (`test_worker_preflight.py`, `test_wave_11_end.py`, `test_ready_check.py`, lock and receipt parts of `test_state.py`) and any whole file that only tested removed code.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/commands/test_iteration_plan_command.py -q` passes and the replay test is among them.
- Script lines under `src/superclaude/skills/sc-iteration-plan-protocol/scripts` are under 6,000 and test lines under `tests/skills/iteration_plan` are under 7,000.
- Start state: none, reads no runtime id at start: src/superclaude/commands/iteration-plan.md:1

## Task 11: Remove the old design pages, update references and run the gates

Depends on: Task 10

Delete `.dev/brainstorms/20261209-iteration-planning-skill/` (tracked) and replace `docs/designs/sc-iteration-plan.md` with a page of at most 30 lines in the shape of `docs/designs/sc-closeout.md`. Update every reference to what was deleted (`git grep` for the deleted module names, `iterplan-worker-guard`, `ready-check`, wave 12): `.gitignore`, `CHANGELOG.md`, `docs/user-guide/agents.md`, `docs/user-guide/commands.md`, `src/superclaude/agents/README.md`, `docs/developer-guide/agent-dispositions.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/core/HOW-WE-WORK.md` with its mirror `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `tests/skills/test_worker_contract.py` source lists naming `lib/gh.py` and `lib/intake.py`, `tests/skills/test_release_testing_file_tests.py`, `src/superclaude/skills/sc-release-testing-protocol/`. Run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `make lint`, the skill tests, `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`.

Acceptance criteria:
- `git ls-files .dev/brainstorms/20261209-iteration-planning-skill | wc -l` prints 0 and no tracked file outside `.dev/tasks`, `.dev/archive` and the ClickUp brainstorm folder still names a deleted path.
- `make verify-sync`, `make lint-architecture`, `make lint`, and the pytest runs of the skill suite, `test_worker_contract.py` and `test_turn_end_marker.py` all exit 0.
- Start state: none, launch path unchanged: docs/designs/sc-iteration-plan.md:1
