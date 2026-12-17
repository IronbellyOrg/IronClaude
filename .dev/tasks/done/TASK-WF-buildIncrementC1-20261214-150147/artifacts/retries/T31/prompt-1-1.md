0ae79bef731b7d75a58e166fb49b5605582fb4dd
Review one task for spec compliance.

Task brief: 
Depends on: Task 29, Task 30

Edit `CHANGELOG.md` (a new entry under `## [Unreleased]`, line 5, after the I-1 entry, saying plainly that this is increment C-1 together with the C-0 read half, read-only, that nothing is written to ClickUp, and that the write halves and pushes are later increments), `docs/user-guide/commands.md` (a table row beside the `/sc:iteration-plan` row, a section after the `/sc:iteration-plan` one with the three usage forms, and the command count in the line near line 11 raised by one, plus every other place I-1 raised a count: grep for the old count), create `docs/designs/sc-iteration-clickup.md` (a copy of `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` without its grounding line, with every personal name replaced by neutral words and every real ClickUp, list, field, workspace and user id replaced by the invented values the design itself uses for its sample; do the replacement with a temporary script outside the repository so no real value is written into any committed file, and follow how `docs/designs/sc-iteration-plan.md` was made), and add the skill to the developer guide `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (find where `sc-iteration-plan-protocol` or `sc-closeout-protocol` is listed there and add the same kind of entry; if neither is, say so in `./artifacts/deviations.md` and add the entry beside the nearest list of skills). Then run `make sync-dev` and `make verify-sync`, and confirm that nothing under `.claude/` is staged.

Acceptance criteria:
T31.AC1: `make verify-sync` exits 0 (it no longer prints `MISSING in .claude/skills/: sc-iteration-clickup-protocol`), `make lint-architecture` shows no error for this skill, and `git status --short` shows no path under `.claude/` (the copies are ignored).
T31.AC2: `E0 uv run pytest tests/cli/test_verify_sync_hooks.py -q` passes, so the second red check of pull request 1322 is cleared.
T31.AC3: The installer now sees the skill, as C0-RESULT ("What the installer's copy step does") said it would once `SKILL.md` exists: `E0 uv run python -c "from superclaude.cli.install_skill import list_available_skills; print([s for s in list_available_skills() if 'iteration-clickup' in s])"` prints a list holding `sc-iteration-clickup-protocol` (C-0 printed `[]`), and `E0 uv run pytest tests/unit/test_cli_install.py tests/skills/test_clickup_claim.py -q` still passes. Any file the installer would copy that the skill must not ship (for example `__pycache__`) is named in `./artifacts/deviations.md`.
T31.AC4: `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` shows no hit new in this build except data evidence strings in `SB/data/api-surface.json`, each named and justified in `./artifacts/deviations.md`.
T31.AC5: `docs/designs/sc-iteration-clickup.md` holds no personal name and no real id (a grep for the id shapes of the design's real values, run from a temporary script outside the repository, finds none).
T31.AC6: `E0 uv run pytest tests/skills/iteration_clickup tests/skills/iteration_plan tests/commands tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/skills/test_worker_contract.py tests/core tests/recommend tests/cli/test_verify_sync_hooks.py -q` passes apart from failures that also fail on the base commit (name each in `./artifacts/deviations.md`); the two skills' test folders run together in that one command.
T31.AC7: `make lint` passes, or its only failure is one that also fails on the base commit and is named.
Global constraints: 
- Scope. Only increment C-1 (design section 18, row C-1). Not built here: the C-0 write half (scratch task, `probe --cleanup`, probe journal and run folder, the `probe-delete` line, the `parse`, `record` and `current` parts of `lib/approvals.py`, `test_no_delete_no_time.py`, the write part of `test_live_smoke.py`), and C-2, C-3 and C-4 (`apply`, `ruling add`, `ruling approve`, any code that sends a ClickUp request other than a read, `recreate`, the push, rollover and hand-made writes, the nested call). The C-1 verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status`, `finish` (the C-0 verb `probe` stays and its tests must keep passing). Every C-1 verb passes no write allow-list entry to the ClickUp client; the fake transport must record no `POST`, `PUT` or `DELETE` in any test of a C-1 verb. Writing to the team's local state folder and to the run folder is not a ClickUp write and is in scope; so are the pieces of `writer.lock` and of the reconcile that S0 step 10 (import) and S2 (derive) need (the lock helper, and the reconcile's read side that adopts a task found by its recovery line); the send-side reconcile (`failed` with `not-sent` resend, `recreate`) and the push are C-2.
- Shorthand used by every task. SB is `src/superclaude/skills/sc-iteration-clickup-protocol`. TD is `tests/skills/iteration_clickup`. DESIGN is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (each task names the sections it needs). PLAN-DESIGN is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`. C0-RESULT is `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c0.md`. PLANSKILL is `src/superclaude/skills/sc-iteration-plan-protocol` (built by I-1, merged into this branch). IRONFLOW is `/home/coder/workspaces/IronFlow` (the IronFlow checkout; the real Iteration 3 and 4 files are under `IRONFLOW/.dev/onboarding-doc-20260831/clickup/`). E0 is the command prefix `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`; every command, test run and script run of every task uses E0 and `uv run`.
- Hard limits for every task. No live ClickUp call and no live GitHub write. The variable `CLICKUP_API_TOKEN` is never printed, written to a file, put in a fixture, a log, a prompt or an argv; its name appears in no skill file but `SB/scripts/lib/clickup_api.py`. Never touch `~/.claude`, other worktrees or any real ClickUp list: a test that needs an installed agent or planning driver builds a temporary home folder and sets `HOME` to it, and lookups take an explicit `home` and `project_root` argument so tests never read the real ones. Fixtures hold made-up ids, names and urls only (the C-0 helper `TD/idrules.py` is the rule; read it before writing fixtures). The real Iteration 3 and 4 files in IRONFLOW may be read, read only, to copy a layout or a fixed wording; no real id, name, login or url is copied into the repository.
- Decisions the request already made (stated here so no task treats them as open, and so the result file can repeat them). First, the request orders C-1 built now, says the planning skill's I-1 is merged into this branch and says C-1 calls its `worker` verb. The built `worker` verb (`PLANSKILL/scripts/iterplan.py`, `_worker`, lines 834 to 896) takes `--wave` (an integer, required), works only inside a planning run and has no step name, caller run folder, end mode for a caller or cleanup form, which design section 15 (its "change request") says C-1 needs and design section 18 lists as a condition for starting C-1. The planning-side change is not C-1's to make and is not made here. C-1 builds `lib/texts.py` `worker_step` to the design's contract, with the argument names below, and tests it against a fake planning driver that records its argv; whether the real driver accepts those arguments is UNVERIFIED and the result file says so as its first open question. The arguments (constants in one place, documented as the request to the planning side): `worker --step S3 --id <worker id> --prompt <file> --stub <file> --input <file> (repeatable) --root <dir> --caller-run <run dir> --caller-base <skill base> --caller-config <team file copy>`, the end mode `worker --step S3 --end-check --caller-run <run dir>` and the cleanup form `worker --cleanup --caller-run <run dir>`. Second, the live read probe (C-0 read half) was never run, so rows `get_list` and `get_task` of `SB/data/api-surface.json` stay UNVERIFIED and C-1 does not mark them verified; the request orders a fixtures-only C-1 ("C-1 runs on fixtures"), so task 24 keeps the raw guard of `test_api_facts.py` failing for any built verb and adds only an exact, shrinking table of the five pending read pairs, each printed by the preview as a finding.
- Where the design and the built code disagree, the built code and the facts here win, and the task records one line per deviation in `./artifacts/deviations.md` (package-relative file; append, never rewrite) with its reason, for the build's result file.
- Section 16 mixes cases that need a ClickUp write with cases that do not. C-1 builds the read-only cases of each test file and names the rest as not built: `test_reconcile_resume.py` (crash points of a push) and `test_inv001_fresh_state_root.py` (the refusal at S6) are C-2; the intent-before-send case of `test_mapping_journal.py`, the recording cases of `test_approvals.py` (`parse`, `record`, `current`, channels, the `probe-delete` line), the write cases of `test_drift.py` and the apply cases of `test_handmade.py` are C-2 or C-3. A C-1 `derive` that meets an unmapped match or an ambiguous recovery line reports it as a finding in part 4 of the preview and prints no push line, as design sections 7 and 12 say.
- Fixture folders. The folder `TD/fixtures/recorded/` and its `index.json` belong to the C-0 test `scan_fixtures` (`test_api_facts.py` lines 191 to 227: every file there must be listed once in `index.json` and pass the strict id rule); no C-1 task adds a file there. C-1 fixtures go in `TD/fixtures/planning/`, `TD/fixtures/receipts/`, `TD/fixtures/handoff/`, `TD/fixtures/preview/`, `TD/fixtures/golden/`, `TD/fixtures/result/` and `TD/fixtures/config/`. The strict id rule of `TD/idrules.py` refuses any token of four or more digits that is not a made-up form; keep provenance and prose text in fixtures free of such tokens (no calendar years), and where a fixture must hold a date or a millisecond value, scan that file in the non-strict mode as `scan_fixtures` does for `index.json` and say so in `./artifacts/deviations.md`.
- The read contract `iteration-plan-read/1` (design section 12.6) is not built on the planning side either: I-1 writes no `handoff/features/*.md` and no `schema` key in `plan/map.json`. `lib/inputs.py` reads the shapes the I-1 run really has (read the writers first: `PLANSKILL/scripts/lib/state.py`, `intake.py`, `workmap.py`, `data/tsv-schemas.json`), states the rest as the contract's keys, and the fixture planning runs follow the contract. Each key the real I-1 run lacks is named in `./artifacts/deviations.md` and as UNVERIFIED in the result.
- Notes carried from the review of the design (`.dev/brainstorms/20261210-iteration-clickup-skill/review/review-r1-4.md`, via C0-RESULT): the owner's "only the writer can open" statement is made once and not re-checked at cleanup; the approved sentence says "only you" where the yes says "only the writer"; "hold the sentence" does not say whether the match is an exact substring or which refusal wins. All three concern the C-0 write half, not C-1; no C-1 task acts on them, and the result file repeats them.
- Repository rules. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (byte copy only) and `.gitignore`; run `make sync-dev` after skill edits and never stage anything under `.claude/`. Skill text holds no `src/superclaude` path, no `orca ` command, no em dash or en dash, and avoids the words `gh api` and `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py` reads them; build the argv from separate words, as C-0 did). Data files that need a dash character hold it as a JSON escape. Caps: `SKILL.md` at most 127 lines, each ref at most 60, the command at most 100. Scripts import only the standard library and their own `lib/`, and every `lib` import sits at the top of its module (task 1 explains why). Lint with the CI version: `uv run --no-project --with ruff==0.15.20 ruff check <paths>` and `ruff format --check <paths>`.
- Every task's tests run without network: the folder guard `TD/conftest.py` already clears the three variables and refuses real sockets; new test modules keep that guard. Acceptance commands never use `-x`: C0-RESULT records three environment failures that exist on the base commit (`tests/cli/eval/test_claude_process_adapter.py` two ruff-module tests and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`); a task names any failure it meets that also fails on the base commit and does not fix it.
Start sha: 0ae79bef731b7d75a58e166fb49b5605582fb4dd
Diff against the start snapshot: # diff against the start snapshot 0ae79bef731b7d75a58e166fb49b5605582fb4dd (tracked changes)
diff --git a/CHANGELOG.md b/CHANGELOG.md
index 3e6cfea54..44be0615d 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -11,6 +11,13 @@ All notable changes to IronClaude are documented in this file.
 - The worker agent can only `Read`, `Grep`, `Glob` and `Edit`, and a new `PreToolUse` guard (`iterplan-worker-guard.sh`) confines its `Edit` to the one stub file the driver wrote for it. The driver refuses to start a wave when the guard cannot run.
 - The command is added to the never-as-worker list of the worker contract and to the "Other commands" table of the routing guide. Tests: `tests/commands/test_iteration_plan_command.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/iteration_plan/` (including an offline replay of an Iteration-4-shaped run and an opt-in live smoke test) and the guard tests in `tests/hooks/`.
 
+### New command: `/sc:iteration-clickup` and the `sc-iteration-clickup-protocol` skill (increment C-1 with the C-0 read half, read only)
+
+- `/sc:iteration-clickup` turns one approved iteration plan (made by `/sc:iteration-plan`) into a plain-English preview of the ClickUp items to create and the old items to settle. A driver script (`iterclick.py`) reads the team file, the planning run, the previous iteration's records, live ClickUp and live GitHub, works out the wanted items, the rollover review of the previous iteration and the hand-made tasks, has one guarded worker write two short text fields per item, checks that text, and ends with the preview, a return contract file for the planning run and a ten-key result block. It is for a person or a coordinator on the person's recorded authorization, never a worker, and has no `--unattended` mode.
+- This release is read only. It is increment C-1 together with the C-0 read half (the read side of the ClickUp client, the API facts file and the recorded fixtures). The verbs are `intake`, `import`, `resume`, `read`, `derive`, `texts`, `preview`, `status` and `finish`, and the three start forms are `--plan-run <dir> --iteration <id>`, `--resume <run id>` and `--status <run id>`. Nothing is written to ClickUp: the tests record every request the fake ClickUp makes and fail on any `POST`, `PUT` or `DELETE`. An approval line, or any ruling but the iteration key, is answered with "not built in this version" and nothing is recorded. The write halves and the pushes are later increments: the C-0 write half (the one scratch task and its delete), C-2 (the push), C-3 (the rollover and hand-made writes) and C-4 (the nested call from the planning skill).
+- Two things are stated, not proven. The live read probe of C-0 was never run, so the `get_list` and `get_task` rows of the API facts file stay unverified and the preview lists the five pending read pairs as findings. The planning skill's `worker` verb does not yet take the arguments that this skill asks of it (a step name, a caller run folder and an end mode), so the text step is tested only against a stand-in driver and a real run can stop there with `E-CLK-WORKER-STALLED`; the planning side has to add them.
+- The command is added to the never-as-worker list of the worker contract and to the "Other commands" table of the routing guide. The design is `docs/designs/sc-iteration-clickup.md` (with the personal names and the real ids left out). Tests: `tests/commands/test_iteration_clickup_command.py`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py` and `tests/skills/iteration_clickup/` (including the offline replays of Iteration 3 and 4, the no-write guard and the token guard). The two skills' test folders now run together in one pytest call, because the test loader keeps the two `lib` packages (both are called `lib`) apart.
+
 ### ccsession: Muse Ember 1.1 joins Tier 4 (issue 523)
 
 - The ccsession model data (`ccsession-models.json`) is now version `2026-12-10.1`. Tier 4 resolves as GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5, Grok 4.7, in that order, and `muse-ember-1.1` is added to the picker list (after `glm-5.4`), the 1M context list and the display names ("Muse Ember 1.1"). The review tier data (`review-tiers.default.json`) is version 1.4.0 with the same Tier 4 list and a name and class for the new id. Its `review-seat-5c` seat, the default review panel's third reviewer, still names `muse-ember-1.0` and is not changed. The tests, the packaged golden fixture and the docs that name Tier 4 follow.
diff --git a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
index a96a2818f..687776dcd 100644
--- a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
+++ b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
@@ -709,6 +709,7 @@ Skills prefixed with `sc-` have a special relationship with commands:
 - `sc-adversarial-protocol` skill backs the `/sc:adversarial` command
 - `sc-task-protocol` skill backs the `/sc:task` command
 - `sc-cleanup-audit-protocol` skill backs the `/sc:cleanup-audit` command
+- `sc-iteration-clickup-protocol` skill backs the `/sc:iteration-clickup` command. It is a router `SKILL.md` (at most 127 lines) with one ref per step, one driver script (`scripts/iterclick.py`) over its own `scripts/lib/` package, closed data files and class-A and class-B templates; the driver does every mechanical step and the session only runs its verbs. In this version it is read only (increment C-1 with the C-0 read half): the design is `docs/designs/sc-iteration-clickup.md`, and its tests are `tests/commands/test_iteration_clickup_command.py`, `tests/skills/test_iteration_clickup_protocol.py`, `tests/skills/test_iteration_clickup_return_contract.py` and `tests/skills/iteration_clickup/`. Its `lib` package and the planning skill's are both called `lib`, so `tests/skills/iteration_clickup/loader.py` keeps them apart (it swaps this skill's `lib` modules into `sys.modules` only while it loads one, then puts the others back) and the two test folders can run in one pytest call.
 
 These protocol skills are installed to `~/.claude/skills/` like any other skill; the command activates its skill by name (`Skill sc:<command>-protocol`). The installer skips only a bare `sc-<name>` skill whose `commands/<name>.md` exists; it does not strip the `-protocol` suffix, so protocol skills are never skipped (`src/superclaude/cli/install_skills.py`).
 
@@ -988,7 +989,7 @@ Orca can run IronClaude commands as workers under an Orca coordinator (the `/orc
 
 #### Deciding whether a new command can be a worker
 
-- The never-as-worker list (`~/.claude/WORKER-CONTRACT.md`, section 1): `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. These commands are never dispatched as workers and get no `--unattended` mode.
+- The never-as-worker list (`~/.claude/WORKER-CONTRACT.md`, section 1): `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:iteration-clickup`, `/sc:iteration-plan`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. These commands are never dispatched as workers and get no `--unattended` mode.
 - Per the rollout plan, these are commands whose purpose is orchestration, a conversation with a human, or an outward action that must be authorized, so making them workers would remove their purpose.
 - Adding a command to the list is a maintainer edit of `src/superclaude/core/WORKER-CONTRACT.md` and of `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py`.
 - Any other command gets `--unattended` only after each of its gates has an unattended resolution (WC-2).
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index ec914304f..130f4174e 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -8,7 +8,7 @@
 
 **Last Updated**: 2026-12-08, checked against `master` commit `51f0c9a1` (untagged; the version metadata still reads 6.1.0).
 
-**Command count**: `master` ships 39 commands. The `v6.1.0` tag shipped 34 (`/sc:tdd` was removed in 6.1.0), and `v6.0.0` shipped 35. The five commands that `master` added after the `v6.1.0` tag are `/sc:closeout`, `/sc:coordinator`, `/sc:iteration-plan`, `/sc:spec-panel-stoprule` and `/sc:worktrees`; a machine installed from the `v6.1.0` tag does not have them.
+**Command count**: `master` ships 40 commands. The `v6.1.0` tag shipped 34 (`/sc:tdd` was removed in 6.1.0), and `v6.0.0` shipped 35. The six commands that `master` added after the `v6.1.0` tag are `/sc:closeout`, `/sc:coordinator`, `/sc:iteration-clickup`, `/sc:iteration-plan`, `/sc:spec-panel-stoprule` and `/sc:worktrees`; a machine installed from the `v6.1.0` tag does not have them.
 
 ---
 
@@ -43,6 +43,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 | `/sc:agent` | Session controller for investigate, build, review | `agent.md` | Yes |
 | `/sc:release-split` | Two-phase release split analysis | `release-split.md` | Report only |
 | [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton) | Operator only: open the coordinator session of one project. A skeleton: only Wave 0 is built (new on `master` after the `v6.1.0` tag) | `coordinator.md` | Wave 0 writes nothing; the later waves are not built yet |
+| [`/sc:iteration-clickup`](#sciteration-clickup---preview-the-clickup-items-of-an-iteration) | Person or coordinator only: read an approved iteration plan, live ClickUp and live GitHub and write a preview of the ClickUp items to create and the old items to settle (new on `master` after the `v6.1.0` tag) | `iteration-clickup.md` | Writes only its run folder and one return contract file; nothing is written to ClickUp or GitHub in this version |
 | [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) | Person or coordinator only: plan the next iteration of a team from its GitHub issues, up to an approval brief (new on `master` after the `v6.1.0` tag) | `iteration-plan.md` | Writes only its run folder; nothing is written to GitHub in this version |
 
 ### 2. DISCOVERY
@@ -480,7 +481,33 @@ Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--c
 
 **Output:** a run folder (under the config's `run_root`) with the run record, the plan files, the review ledgers and `approval-brief.md`, and one result block with nine keys printed last. A wait ends with one `DECISION NEEDED:` line.
 
-**Related:** [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton), [`/sc:issue`](#scissue---github-issue-claim-and-create), [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (its not-done note is read as carry-over).
+**Related:** [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton), [`/sc:issue`](#scissue---github-issue-claim-and-create), [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (its not-done note is read as carry-over), [`/sc:iteration-clickup`](#sciteration-clickup---preview-the-clickup-items-of-an-iteration) (reads the plan this command makes).
+
+**MCP servers:** none
+
+---
+
+### `/sc:iteration-clickup` - Preview the ClickUp Items of an Iteration
+
+**Status:** For a person, or a coordinator session on the person's recorded authorization; never a worker, and it has no `--unattended` mode. It is on `master` after the `v6.1.0` tag, so a machine installed from the `v6.1.0` tag does not have it. This version is read only: it sends no write to ClickUp and none to GitHub, and it stops at a preview. The steps that create items, close old ones and change hand-made tasks are not built yet, and an approval line is answered with "not built in this version".
+
+**When to use:** You have an approved iteration plan made by `/sc:iteration-plan` and want to see, before anything is written, which ClickUp items would be created, what happens to each story of the previous iteration (done, cancelled, carried over, carried over to another person, or left alone) and which hand-made tasks in the list the skill can see. You need a team file (`~/.config/superclaude/iteration-clickup.json` by default, which may be a one-line pointer to the real file) that names the workspace, the folder, the list, the people and a `state_root` folder that every session writing for the team can reach, and a ClickUp personal token in the environment (the skill never asks for it in chat and never prints it).
+
+**What it does:** a driver script does every step that can be counted or checked. It checks the team file, the token, the planning run and the live list, and makes a run folder (`intake`, with `import` for an earlier iteration's push receipt); lists every task of the list and reads GitHub (`read`); works out the wanted items, the rollover review of the previous iteration and the hand-made tasks (`derive`); has one guarded worker write two short fields per item, which scripts then check (`texts`); and writes `preview.md`, `rollover.md` and `handmade.md` with the codes a later approval line would bind (`preview`). `finish` prints the result block and, on a `--plan-run` start, writes the return contract file in the planning run folder. The text step calls the planning skill's `worker` verb with arguments that verb does not take yet, so until the planning side adds them a real run can stop there with `E-CLK-WORKER-STALLED`.
+
+**Syntax:**
+
+```
+/sc:iteration-clickup --plan-run <absolute planning run dir> --iteration <iteration id> [--previous <absolute previous handoff dir>|--previous none] [--config <path>]
+/sc:iteration-clickup --resume <run id> [--config <path>] [--refresh] [--take-over]
+/sc:iteration-clickup --status <run id> [--config <path>]
+```
+
+Give exactly one of the three. Any other flag, no start form or two of them, `--plan-run` without `--iteration`, `--refresh` or `--take-over` without `--resume`, or a relative path prints the usage block and stops with nothing written. A run id with no run folder stops with `E-CLK-RUN-NOT-FOUND`.
+
+**Output:** a run folder under the team's `state_root` (the run record, the live reads, the wanted items, `preview.md`, `rollover.md`, `handmade.md` and the status files; the journal and the iteration keys sit beside it in the same state folder), one return contract file in the planning run folder on a `--plan-run` start, and one result block with ten keys printed last. A wait ends with one `DECISION NEEDED:` line.
+
+**Related:** [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) (makes the plan this command reads and calls it at its last wave), [`/sc:issue`](#scissue---github-issue-claim-and-create) (its `--claim` adds an assignee in ClickUp, which this command treats as drift). The design is `docs/designs/sc-iteration-clickup.md`.
 
 **MCP servers:** none
 

# untracked, non-ignored files created since the start (full contents)
## FILE docs/designs/sc-iteration-clickup.md
(new untracked file of 1439 lines: Read it at docs/designs/sc-iteration-clickup.md; its full text is not repeated here)
## CHANGED-SINCE-START src/superclaude/commands/iteration-clickup.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/jargon.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/data/vocabulary.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/approve.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/files.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/__init__.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/approvals.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/config.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/gh_read.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/inputs.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/journal.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/preview.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/rollover.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/state.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/texts.py
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/handmade.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-parent.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/item-subtask.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/parent-close-comment.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/preview.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/probe-results.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/receipt.json
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/result.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/rollover.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/build/status.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/prompts/prompt-clickup-text.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/record.md
## CHANGED-SINCE-START src/superclaude/skills/sc-iteration-clickup-protocol/templates/texts.md
## CHANGED-SINCE-START tests/commands/test_iteration_clickup_command.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/finish_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/config/team-full.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-feature.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-closed-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-many-issues.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/golden/item-task-one-issue.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/301.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/302.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/303.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/304.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/305.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/306.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/307.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/308.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/309.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/310.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/311.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/321.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/322.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/611.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/701.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/702.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-3.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/ops-5.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-3/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/1.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/129.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/17.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/35.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/docs-26.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/handoff/iteration-4/stories/tools-552.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-items-golden.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/preview/iteration4-preview-scrubbed.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration3-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/receipts/iteration4-shape.json
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/awaiting_approval.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/complete.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/partial.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/skipped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/fixtures/result/stopped.md
## CHANGED-SINCE-START tests/skills/iteration_clickup/journal_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/planrun_replay.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/preview_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/replay_kit.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/runs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_approvals.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_config.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_data_files.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_derive.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_drift.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_driver.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_finish.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_gh_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_handmade.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_receipt.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_import_verb.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_inputs_contract.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_intake.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_item_templates.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_lib_isolation.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_mapping_journal.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_no_write_calls.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_preview_iteration4.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_read.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_real_planning_run.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_reconcile_read_side.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_resume_status.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_rules.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_rollover_worked_example.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_state_root.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_texts_verbs.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/test_token_never_leaks.py
## CHANGED-SINCE-START tests/skills/iteration_clickup/verbs.py
## CHANGED-SINCE-START tests/skills/test_iteration_clickup_protocol.py
## CHANGED-SINCE-START tests/skills/test_iteration_clickup_return_contract.py

Codegraph context: index_state=fresh checked_at=2026-12-14T15:08:01Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: none found (the task adds new files or changes nothing that other files call).
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
