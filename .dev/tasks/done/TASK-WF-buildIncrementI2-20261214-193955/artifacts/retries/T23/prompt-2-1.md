94453ef09358fba39a674be04e335e96c3972267
Review one task for spec compliance.

Task brief: ## Task 23: Register the built wave in the skill text, the command, the docs and the mirrors

Update, each within its line cap: `<skill>/SKILL.md` (wave table row 11 loses "not built in this version"; line 26, line 52 and line 91 ("Write to GitHub ... in this version") drop wave 11; `apply` and `ready-check` are described), `<skill>/refs/apply.md` (rewritten as the built ref, at most 60 lines: preconditions and the departure from REQ 7.8 stated in the Constraints, the order approve, `live`, `plan-writes`, `apply`, the journal states, `left-alone`, the count rule and exit codes, `restricted-writes.md`, `ready-check`, what stays unbuilt), `<skill>/refs/files.md` (`apply.md` no longer scaffolding; list `apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md` with their one writer verb), `<skill>/refs/errors.md` and `<skill>/data/error-codes.json` (the codes already exist; make the wave and when texts match the built behaviour and keep the 37 in the three places equal), `<skill>/refs/return-contract.md` (line 7: wave 11 now ends by its end check), `src/superclaude/commands/iteration-plan.md` (line 16: waves 8 and 12 and the refresh are not built; the board write is), `CHANGELOG.md`, `docs/user-guide/commands.md` and `docs/designs/sc-iteration-plan.md` (the mechanical copy of `<design>`, unchanged except where I-2 changed a statement of what is built; no absolute worktree path and no personal names). In `tests/skills/test_iteration_plan_protocol.py` move `apply` from `UNBUILT_REFS` (line 32) to the built refs, so the Scaffolding rule and the 25-line cap (lines 146 to 154) no longer apply to it and the built-ref cap of 60 does, and fix the `apply.md` edit at lines 609 to 612. Do not change `src/superclaude/core/HOW-WE-WORK.md`. Then run `make sync-dev` and `make verify-sync`.

Acceptance criteria:
- `<nolive> uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py <tests> -q` passes (the whole `<tests>` folder, with the one skipped live smoke test).
- `make verify-sync` reports everything in sync, `git status --short` shows no path under `.claude/` staged, and `grep -rn 'src/superclaude' <skill> src/superclaude/commands/iteration-plan.md` has no new hit.
- `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/` pass.

Depends on: Task 17, Task 19, Task 20, Task 21, Task 22

AC ids (source order):
T23.AC1: `<nolive> uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py <tests> -q` passes (the whole `<tests>` folder, with the one skipped live smoke test).
T23.AC2: `make verify-sync` reports everything in sync, `git status --short` shows no path under `.claude/` staged, and `grep -rn 'src/superclaude' <skill> src/superclaude/commands/iteration-plan.md` has no new hit.
T23.AC3: `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/` pass.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: 94453ef09358fba39a674be04e335e96c3972267
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index 3e6cfea54..0b0248822 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,14 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### `/sc:iteration-plan` increment I-2: the board write with read-back (wave 11)
+
+- New verbs `apply` and `ready-check`. `apply` with no flag is a dry run (`apply-dry.md`); `apply --approved <id>` writes the approved rows of the write plan in the order of the design (board row, Iteration, ruled assignee removals, the owner, the trigger label, Pipeline, Status, and `approved` last for each story the watcher may start), journals every action with an intent row and a result row in `apply-journal.tsv`, reads each value back, applies the count rule and ends with exit 0, or exit 1 with `E-ITER-WRITE-FAILED` or `E-ITER-WRITE-DRIFT`. `ready-check` only reads: it lists each approved story the watcher would skip (`E-ITER-WATCH-NOT-READY`) and the stories left to a person.
+- A value that is already set is never written over (the Iteration a `move` ruling names and a login an `assignee-remove` ruling names are the two exceptions). A closed issue is skipped, a repository the writer cannot write to is `restricted` and listed in `restricted-writes.md`, an interrupted write is settled by reading the value, never written twice. `approved` is written only by a guarded function (account, approval for the current plan hash, kind not dropped, conditions a to g), from the writer's account.
+- The approval brief now says what a yes does: it lets `apply --approved` write the rows listed in the brief.
+- Follow-ups of I-1 fixed: the selection rebuild reads `live/plan-facts.tsv`, `ruling approve` refuses a stale write plan, the map iteration check honours an explicit `include` ruling, the blocker check resolves a blocker by its repository URL, the apply wave checks that the plan is unchanged since the last live read, `status --final` takes the lock before it writes `result.md`, the board counts reach the escalations, and a later round no longer deletes the earlier round's live files.
+- Tests: `test_apply.py`, `test_approved_guard.py`, `test_ready_check.py`, `test_wave_11_end.py`, the write cases of `test_release_order.py` and `test_never_overwrite.py`, the replay through waves 10 and 11 with its five negative cases, and the write path in `test_untrusted_sites.py`. The live write smoke test is opt-in and skipped by default; it needs the owner's yes and a throwaway item.
+
 ### New command: `/sc:iteration-plan` and the `sc-iteration-plan-protocol` skill (increment I-1, plan to the approval brief)
 
 - `/sc:iteration-plan` plans the next iteration of a team from its GitHub issues. A driver script (`iterplan.py`) does every mechanical step, fixed-prompt workers (the new `iterplan-worker` agent) write one judgment card per issue and group the issues into themes, and a fresh reviewer checks the links and the plan against live GitHub on the shared review engine (`superclaude review`). The run ends with an approval brief for the team's approver. It is for a person or a coordinator, never a worker, and has no `--unattended` mode.
diff --git a/docs/designs/sc-iteration-plan.md b/docs/designs/sc-iteration-plan.md
index ed1373326..518907f47 100644
--- a/docs/designs/sc-iteration-plan.md
+++ b/docs/designs/sc-iteration-plan.md
@@ -928,7 +928,7 @@ Why this order. I-1 holds the part that decided the quality of both runs (rules,
 
 Between increments the plan hash covers an empty `handoff/` folder in I-1 and I-2, so nothing in the approval grammar changes when I-3 arrives. Until I-3, G10 requires `plan.txt` only (the plan hash covering that empty `handoff/`), and a config that switches a blocked-by kind on is `E-ITER-CONFIG-INVALID`.
 
-**What an unbuilt wave reports.** In an increment that does not build a wave, its `ends_<wave>()` holds when `record.md` carries one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built`. In I-1 the approval brief's "what yes writes" part (section 11; its first line still names the plan code, the models and the reviewer-model choice, D12 and D25) opens with "Approval records your go; nothing is written to GitHub until increment I-2". Planned restricted rows are listed in the brief until I-3 builds `handoff/` (section 11 puts them in `handoff/restricted-writes.md`). Likewise, until I-3 builds story files, the brief names each story's launch route, and for a `manual` story says "claim it by hand". Until I-3 builds the ClickUp call, the config loader accepts `clickup_skill` and wave 13 writes "ClickUp: not called (not built in this version)", the skip path of section 12, which changes no outcome.
+**What an unbuilt wave reports.** In an increment that does not build a wave, its `ends_<wave>()` holds when `record.md` carries one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built`. In I-1 the approval brief's "what yes writes" part (section 11; its first line still names the plan code, the models and the reviewer-model choice, D12 and D25) opens with "Approval records your go; nothing is written to GitHub until increment I-2". In I-2 that first sentence says instead what a yes lets `apply --approved` write: the rows listed below, in the order shown, with `approved` last for each story the watcher may start and only from the writer account. Planned restricted rows are listed in the brief until I-3 builds `handoff/` (section 11 puts them in `handoff/restricted-writes.md`). Likewise, until I-3 builds story files, the brief names each story's launch route, and for a `manual` story says "claim it by hand". Until I-3 builds the ClickUp call, the config loader accepts `clickup_skill` and wave 13 writes "ClickUp: not called (not built in this version)", the skip path of section 12, which changes no outcome.
 
 **Registration in I-1.** The command exists from I-1, so I-1's pull request also carries registration items 5 to 9 of section 14: the `HOW-WE-WORK.md` row and its byte copy, the never-as-worker entry, the changelog, the user guide and the design copy.
 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index ec914304f..3ecd7637b 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -43,7 +43,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 | `/sc:agent` | Session controller for investigate, build, review | `agent.md` | Yes |
 | `/sc:release-split` | Two-phase release split analysis | `release-split.md` | Report only |
 | [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton) | Operator only: open the coordinator session of one project. A skeleton: only Wave 0 is built (new on `master` after the `v6.1.0` tag) | `coordinator.md` | Wave 0 writes nothing; the later waves are not built yet |
-| [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) | Person or coordinator only: plan the next iteration of a team from its GitHub issues, up to an approval brief (new on `master` after the `v6.1.0` tag) | `iteration-plan.md` | Writes only its run folder; nothing is written to GitHub in this version |
+| [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) | Person or coordinator only: plan the next iteration of a team from its GitHub issues, up to an approval brief (new on `master` after the `v6.1.0` tag) | `iteration-plan.md` | Writes its run folder; after the approver's exact line is recorded, `apply --approved` writes the approved rows to GitHub |
 
 ### 2. DISCOVERY
 
@@ -462,11 +462,11 @@ It takes no flags. Any argument prints the usage block and stops with nothing wr
 
 ### `/sc:iteration-plan` - Plan the Next Iteration
 
-**Status:** For a person, or a coordinator session on the person's recorded authorization; never a worker, and it has no `--unattended` mode. It is on `master` after the `v6.1.0` tag, so a machine installed from the `v6.1.0` tag does not have it. This is the first increment: it plans up to an approval brief and writes nothing to GitHub.
+**Status:** For a person, or a coordinator session on the person's recorded authorization; never a worker, and it has no `--unattended` mode. It is on `master` after the `v6.1.0` tag, so a machine installed from the `v6.1.0` tag does not have it. This is the second increment: it plans up to an approval brief and, after the approver's exact line, writes the approved board and issue rows with read-back (`apply --approved`, then `ready-check`).
 
 **When to use:** You run the planning of one iteration for a team whose people, repositories and board are named in a team file (`~/.config/superclaude/iteration-plan.json` by default; `templates/team.example.json` in the skill shows the shape and is refused as it stands).
 
-**What it does:** a driver script reads the team file and live GitHub and does every counting and checking step. Fixed-prompt workers (the `iterplan-worker` agent, which can only read and fill one stub file) write one judgment card per issue and group the issues into themes and features. The session then selects and assigns the stories, builds a work map with one task per person and feature, has a fresh reviewer check the links and the plan against live GitHub (up to three rounds), re-reads GitHub, plans the board writes and builds `approval-brief.md`. The approver answers with one exact line, `approved ap-<run id>-plan-<plan code>`. Waves 8 (handoff files), 11 (board write) and 12 (publication) and the refresh are not built yet: the run records "wave <n> not built in this version" and ends `partial`.
+**What it does:** a driver script reads the team file and live GitHub and does every counting and checking step. Fixed-prompt workers (the `iterplan-worker` agent, which can only read and fill one stub file) write one judgment card per issue and group the issues into themes and features. The session then selects and assigns the stories, builds a work map with one task per person and feature, has a fresh reviewer check the links and the plan against live GitHub (up to three rounds), re-reads GitHub, plans the board writes and builds `approval-brief.md`. The approver answers with one exact line, `approved ap-<run id>-plan-<plan code>`. After the approval, `apply --approved` writes the rows in order and reads each back, and `ready-check` says whether the issue watcher would start each approved story. Waves 8 (handoff files) and 12 (publication) and the refresh are not built yet: the run records "wave <n> not built in this version" and ends `partial`.
 
 **Syntax:**
 
diff --git a/src/superclaude/commands/iteration-plan.md b/src/superclaude/commands/iteration-plan.md
index a87bbb612..fef9d75d8 100644
--- a/src/superclaude/commands/iteration-plan.md
+++ b/src/superclaude/commands/iteration-plan.md
@@ -1,7 +1,7 @@
 ---
 name: iteration-plan
 version: "1.0.0"
-description: "Plan the next iteration of a team from its GitHub issues: the driver script reads GitHub and the team file, fixed-prompt workers judge each issue, a fresh reviewer checks the plan against live GitHub, and the person approves one brief. This version stops at the approval brief and writes nothing to GitHub"
+description: "Plan the next iteration of a team from its GitHub issues: the driver script reads GitHub and the team file, fixed-prompt workers judge each issue, a fresh reviewer checks the plan against live GitHub, and the person approves one brief. This version also writes the approved rows to the board with read-back (`apply --approved`, then `ready-check`), only after the approver's exact line is recorded"
 category: workflow
 complexity: advanced
 mcp-servers: []
@@ -13,7 +13,7 @@ argument-hint: "[--config <path>] [--iteration \"<title>\"] | --resume <run-id>
 
 `/sc:iteration-plan` plans one iteration of a team. It reads the team file and live GitHub, has workers write one judgment card per issue, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan, and ends with an approval brief for the person. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.
 
-This version builds waves 0 to 7, the plan review, the live check, the approval brief and the close. Waves 8, 11 and 12 and the refresh are not built, and nothing is written to GitHub.
+This version builds waves 0 to 7, the plan review, the live check, the approval brief, the board write (`apply --approved`, then `ready-check`) and the close. Waves 8 and 12 and the refresh are not built. Nothing is written to GitHub until the approver's exact line is recorded.
 
 ## Triggers
 
@@ -41,11 +41,12 @@ A run folder with a record, the plan files, the review ledgers and `approval-bri
 - Let the checker verbs, not the session, decide whether a wave ended.
 - Record every person's ruling as an appended row with their own words.
 - Build the approval brief from run files and show it with the plan code.
+- After a yes, write the approved rows with `apply --approved`, read each back, and run `ready-check` to see that the watcher would start every approved story.
 - End each wait with one `DECISION NEEDED:` line.
 - Print the result block last on every stop.
 
 **Will Not:**
-- Write to GitHub, ClickUp or any board in this version.
+- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set, or write to ClickUp or any other board.
 - Run an Orca command, a git write or a pull request command.
 - Edit a worker's stub, a script, a hook or the team file.
 - Approve a plan, set `Approved` or answer a wait in the person's place.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
index f8b3b4325..aa886bcee 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:iteration-plan-protocol
-description: "Behavioral protocol for /sc:iteration-plan: plans the next iteration of a team from its GitHub issues. The driver script does every mechanical step, fixed-prompt workers write judgment cards, and a fresh reviewer checks the plan against live GitHub. This version runs waves 0 to 7, the plan review, the live check, the approval brief and the close; it writes nothing to GitHub."
+description: "Behavioral protocol for /sc:iteration-plan: plans the next iteration of a team from its GitHub issues. The driver script does every mechanical step, fixed-prompt workers write judgment cards, and a fresh reviewer checks the plan against live GitHub. This version runs waves 0 to 7, the plan review, the live check, the approval brief, the board write (`apply --approved`, then `ready-check`) and the close; it writes to GitHub only after the approver's exact line is recorded."
 allowed-tools: Read, Write, Edit, Bash, Task, Skill
 ---
 
@@ -83,12 +83,13 @@ Every stop, and `status --final`, prints one block last, once: the root key `ite
 - Let the checker verbs, not the session, decide whether a wave ended.
 - Record every person's ruling as an appended row with their own words.
 - Build the approval brief from run files and show it with the plan code.
+- After a yes, write the approved rows with `apply --approved`, read each back, and run `ready-check` to see that the watcher would start every approved story.
 - End each wait with one `DECISION NEEDED:` line.
 - Print the result block last on every stop.
 
 ## Will Not Do
 
-- Write to GitHub, ClickUp or any board in this version.
+- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set, or write to ClickUp or any other board.
 - Run an Orca command, a git write or a pull request command.
 - Edit a worker's stub, a script, a hook or the team file.
 - Approve a plan, set `Approved` or answer a wait in the person's place.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
index 737f69857..d01d99dcf 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
@@ -37,15 +37,15 @@
     },
     {
       "code": "E-ITER-WRITER",
-      "wave": "0",
+      "wave": "0, 11",
       "when": "the gh login is not the configured writer",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-REPO-REFUSED",
-      "wave": "0",
-      "when": "a repository is not one the config names",
+      "wave": "0, 11",
+      "when": "a repository is not one the config names, or at wave 11 the configured Project is not the one intake recorded",
       "effect": "stop",
       "exit": 4
     },
@@ -186,13 +186,13 @@
       "code": "E-ITER-LIVE-DRIFT",
       "wave": "10, 11",
       "when": "a live value differs from the plan",
-      "effect": "not a stop at 10; a stop inside apply --approved",
+      "effect": "not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT)",
       "exit": 1
     },
     {
       "code": "E-ITER-LIVE-STALE",
-      "wave": "10",
-      "when": "the live read or apply-plan.tsv is older than the last build or ruling",
+      "wave": "10, 11",
+      "when": "the live read or apply-plan.tsv is older than the last build or ruling, or at wave 11 the newest live read is not later than the approval",
       "effect": "stop",
       "exit": 4
     },
@@ -226,36 +226,36 @@
     },
     {
       "code": "E-ITER-NOT-APPROVED",
-      "wave": "11, 12",
-      "when": "no approval is recorded",
+      "wave": "11",
+      "when": "no approval row is recorded under the id given to `apply --approved`",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-KIND-NOT-APPROVED",
-      "wave": "11, 12",
-      "when": "a write kind is outside the approval",
+      "wave": "11",
+      "when": "the plan holds a write kind this version does not run (a blocked-by kind)",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-WRITE-FAILED",
-      "wave": "11, 12",
-      "when": "a write failed",
+      "wave": "11",
+      "when": "a write, a read-back or the count rule failed, or the guard refused `approved`",
       "effect": "not a stop; outcome partial",
       "exit": 1
     },
     {
       "code": "E-ITER-WRITE-DRIFT",
-      "wave": "11, 12",
-      "when": "a value changed between write and read-back",
+      "wave": "11",
+      "when": "a value changed since planning, or the read-back shows another value",
       "effect": "not a stop; outcome partial",
       "exit": 1
     },
     {
       "code": "E-ITER-WATCH-NOT-READY",
       "wave": "11",
-      "when": "ready-check lists a story the watcher would skip",
+      "when": "ready-check lists a story this run approved that the watcher would skip",
       "effect": "not a stop; outcome partial",
       "exit": 1
     }
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
index ec7a152d8..95a2f4724 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
@@ -1,15 +1,34 @@
 # Wave 11: Apply to the board
 
-Scaffolding: this wave is not built in this version. It is declared here so that the wave table, the end check and the result block stay complete.
+Built. `apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads each one back; `ready-check` then asks whether the watcher would start every story this run approved.
 
-What happens instead:
+## Constraints
 
-- The verbs `apply` (without `links`) and `ready-check` print a not-built line and exit 2. They write nothing, and no GitHub call is made.
-- The wave ends when `record.md` holds the one line `wave 11 not built in this version`.
-- An approval line is still recorded by `ruling approve` and bound to the plan hash, but it has no effect: nothing is written to GitHub, and the approver is told so in the brief.
-- Planned writes stay in `apply-plan.tsv` (rows for writes, re-reads and left-alone pieces), where `plan-writes` put them. No row is a record of a write.
-- Wave 13 reports `outcome: partial` with the escalation `wave 11 is not built`.
+- Only `apply --approved <approval id>` writes to GitHub, only rows of `apply-plan.tsv`, and only the eight kinds this build runs: `board-add`, `iteration`, `assignee-remove`, `assignee-add`, `trigger-label`, `pipeline`, `status`, `approved`. A plan with a blocked-by kind is refused (`E-ITER-KIND-NOT-APPROVED`).
+- Departure from REQ 7.8, first: `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current. Each row is read again just before its write, so an issue that closed or changed since is `skipped-closed` or `drift`. A repeat of `apply --approved` needs no new `live`.
+- Departure from REQ 7.8, second: a row is never written over a value that is already set. The plan-time value is "not set". Two rulings are the only exceptions: a `move` ruling (its `iteration` row) and an `assignee-remove` ruling (one login).
+- `approved` is written only by the guarded function, only from the writer's account, last for its story, and only when every earlier row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing.
+- Text from GitHub reaches the apply log, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`. The machine columns of the journal (the observed and desired values) keep their real text and hold no tab or line break.
 
-`apply links` belongs to wave 4 and is built; it writes plan files in the run folder only.
+## Order
 
-Do not write any board field, label, assignee or blocked-by link from this skill in this version.
+1. `live`, then `plan-writes`: the newest live read must be later than the approval, and `apply-plan.tsv` unchanged since that read (`E-ITER-LIVE-STALE`, exit 4).
+2. `apply` with no flag is the dry run: it reads every row's value, writes `apply-dry.md` and writes nothing to GitHub or the journal.
+3. `apply --approved <id>` checks, in order: the approval row exists (`E-ITER-NOT-APPROVED`) and holds the current plan hash (`E-ITER-APPROVAL-STALE`), the live read, no blocking review row, the account is the writer (`E-ITER-WRITER`), and the Project is the one intake recorded (`E-ITER-REPO-REFUSED`). A refusal writes nothing.
+4. Rows the approval line dropped (`without <kind>`) or the config switched off are listed and not run. Each other row runs in plan order: read the value, journal `intent`, make one write, read it back, journal the result. A row whose required row did not end well is not run.
+5. `ready-check` reads only: it lists each approved story the watcher would skip and the stories left to a person, in `ready-check.md`.
+6. `status --final` ends wave 11 only after a clean `apply`, a clean `ready-check` newer than the journal and an unchanged plan.
+
+## Journal states
+
+`apply-journal.tsv` is append only and written by one module. Each row ends in one state: `verified` (read back as planned), `already-correct` (the re-read row found the planned value, no call), `left-alone` (set to another value; never written), `drift` (a third value, or a value that changed since planning), `restricted` (the writer lacks the permission; its dependent rows are `restricted` too), `skipped-closed` (the issue is closed; so are its later rows), `failed`. A last row of `intent` is an interrupted write: the next run reads the value and settles it, and never writes it twice.
+
+## Counts and exit codes
+
+- The read-back count rule runs per target iteration: the stories whose board Iteration equals their target must be the planned stories minus those with a `skipped-closed` row, a `restricted` or `left-alone` iteration row, or no iteration row. Each subtraction is listed in `apply-log.md`.
+- Exit 0: every row ended well and the counts add up (closed and restricted rows are escalations, not failures). Exit 1: `E-ITER-WRITE-FAILED` (a failed or unsettled row, or the count rule) or `E-ITER-WRITE-DRIFT`. `ready-check` exits 1 with `E-ITER-WATCH-NOT-READY` for a story this run approved that the watcher would skip.
+- `restricted-writes.md` lists each restricted row with the permission it needs, the refusal seen and who can make the write; `apply` writes it on every approved run.
+
+## Not built
+
+Wave 8 (handoffs), wave 12 (publication and messages), the refresh and the two blocked-by write kinds. An approval has no effect on them.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md
index 4a5b3ed79..c3e1ab33c 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md
@@ -9,8 +9,8 @@ The 37 codes of this skill, by wave. The same table is in `data/error-codes.json
 | `E-ITER-CONFIG-MISSING` | 0 | the team file or a pointer target does not exist | stop | 2 |
 | `E-ITER-CONFIG-INVALID` | 0 | the team file breaks a rule; the key path is named | stop | 2 |
 | `E-ITER-GH-AUTH` | 0 | gh is not signed in or lacks a scope | stop | 4 |
-| `E-ITER-WRITER` | 0 | the gh login is not the configured writer | stop | 4 |
-| `E-ITER-REPO-REFUSED` | 0 | a repository is not one the config names | stop | 4 |
+| `E-ITER-WRITER` | 0, 11 | the gh login is not the configured writer | stop | 4 |
+| `E-ITER-REPO-REFUSED` | 0, 11 | a repository is not one the config names, or at wave 11 the configured Project is not the one intake recorded | stop | 4 |
 | `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
 | `E-ITER-REPO-RENAMED` | 0, 10, 11 | a repository's node id no longer matches its name | stop | 4 |
 | `E-ITER-PROJECT-FIELD` | 0 | a Project field or option the config names is missing | stop | 2 |
@@ -30,16 +30,16 @@ The 37 codes of this skill, by wave. The same table is in `data/error-codes.json
 | `E-ITER-ROUTE-MISSING` | 7, 8 | a handoff needs a route and has none | not a stop; fix the input and rerun | 1 |
 | `E-ITER-HAND-EDIT` | 8 | a hand edit inside a fenced body | stop | 4 |
 | `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | a published copy could not be read to verify hand edits | stop | 3 |
-| `E-ITER-LIVE-DRIFT` | 10, 11 | a live value differs from the plan | not a stop at 10; a stop inside apply --approved | 1 |
-| `E-ITER-LIVE-STALE` | 10 | the live read or apply-plan.tsv is older than the last build or ruling | stop | 4 |
+| `E-ITER-LIVE-DRIFT` | 10, 11 | a live value differs from the plan | not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT) | 1 |
+| `E-ITER-LIVE-STALE` | 10, 11 | the live read or apply-plan.tsv is older than the last build or ruling, or at wave 11 the newest live read is not later than the approval | stop | 4 |
 | `E-ITER-REVIEW-STALE` | 10 | the review hashes differ from the current plan hash | stop | 4 |
 | `E-ITER-NOT-APPROVER` | 10 | the person recording the approval is not the approver | stop | 4 |
 | `E-ITER-APPROVAL-REFUSED` | 10 | the approval line is not the exact line | stop | 4 |
 | `E-ITER-APPROVAL-STALE` | 10-12 | the approval no longer matches the plan hash | stop | 4 |
-| `E-ITER-NOT-APPROVED` | 11, 12 | no approval is recorded | stop | 4 |
-| `E-ITER-KIND-NOT-APPROVED` | 11, 12 | a write kind is outside the approval | stop | 4 |
-| `E-ITER-WRITE-FAILED` | 11, 12 | a write failed | not a stop; outcome partial | 1 |
-| `E-ITER-WRITE-DRIFT` | 11, 12 | a value changed between write and read-back | not a stop; outcome partial | 1 |
-| `E-ITER-WATCH-NOT-READY` | 11 | ready-check lists a story the watcher would skip | not a stop; outcome partial | 1 |
+| `E-ITER-NOT-APPROVED` | 11 | no approval row is recorded under the id given to `apply --approved` | stop | 4 |
+| `E-ITER-KIND-NOT-APPROVED` | 11 | the plan holds a write kind this version does not run (a blocked-by kind) | stop | 4 |
+| `E-ITER-WRITE-FAILED` | 11 | a write, a read-back or the count rule failed, or the guard refused `approved` | not a stop; outcome partial | 1 |
+| `E-ITER-WRITE-DRIFT` | 11 | a value changed since planning, or the read-back shows another value | not a stop; outcome partial | 1 |
+| `E-ITER-WATCH-NOT-READY` | 11 | ready-check lists a story this run approved that the watcher would skip | not a stop; outcome partial | 1 |
 
 Every stop prints the result block of `refs/return-contract.md` last, except a wait (exit 5, one `DECISION NEEDED:` line) and the two cases marked "none" or "usage stop".
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
index a522a980e..20da07386 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/files.md
@@ -8,7 +8,8 @@ Every file of the first build, grouped, with what uses it. A test compares this
 | `refs/intake.md` `refs/snapshot.md` `refs/cards.md` `refs/themes.md` `refs/dependencies.md` `refs/links.md` `refs/select.md` `refs/assign.md` `refs/map.md` | waves 0 to 7, each read only when its wave starts |
 | `refs/review.md` `refs/approve.md` `refs/return-contract.md` | the review loop of waves 4 and 9, wave 10, wave 13 |
 | `refs/errors.md` `refs/files.md` | the error table (equal to `data/error-codes.json`) and this table |
-| `refs/handoffs.md` `refs/apply.md` `refs/publish.md` `refs/refresh.md` | waves 8, 11, 12 and R: scaffolding, not built in this version |
+| `refs/apply.md` | wave 11, built: the board write, the journal states, the count rule and the ready check |
+| `refs/handoffs.md` `refs/publish.md` `refs/refresh.md` | waves 8, 12 and R: scaffolding, not built in this version |
 | `scripts/iterplan.py` | the one driver, a verb per mechanical step |
 | `scripts/lib/__init__.py` `scripts/lib/config.py` `scripts/lib/keys.py` `scripts/lib/gh.py` `scripts/lib/state.py` `scripts/lib/tables.py` | config loader, keys, the read-only `gh` wrapper, the run folder and its state, TSV files |
 | `scripts/lib/rulings.py` `scripts/lib/branches.py` `scripts/lib/render.py` `scripts/lib/workers.py` | rulings, branch roles, owner-facing text, worker preflight and wave-end check |
@@ -25,3 +26,5 @@ Every file of the first build, grouped, with what uses it. A test compares this
 | `templates/build/plan-record.md` `templates/build/overview.md` `templates/build/fixmap.md` | class B, built whole: the plan record and overviews (wave 7), the fix map (waves 4 and 9) |
 | `templates/build/approval-brief.md` `templates/build/result.md` `templates/build/status.md` | class B: the brief (wave 10), the result block and the status report (wave 13) |
 | `templates/team.example.json` | the shipped example team file; refused as it stands |
+
+Run files of wave 11 (in the run folder, not in this skill), each with its one writer verb: `apply-dry.md` (`apply` without `--approved`), `apply-journal.tsv` (`apply --approved`, through `scripts/lib/journal.py` only), `apply-log.md` and `restricted-writes.md` (`apply --approved`), `ready-check.md` (`ready-check`).
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
index 452b1636b..ea9ecd77a 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
@@ -4,7 +4,7 @@
 
 ## Close
 
-1. Every wave up to 12 has ended, or has the one record line `wave <n> not built in this version`.
+1. Every wave up to 12 has ended by its end check (wave 11: a clean `apply --approved` and `ready-check`), or has the one record line `wave <n> not built in this version`.
 2. The ClickUp step: when the config field `clickup_skill` is not `none` and that skill is installed (the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second), a later version calls it with the `Skill` tool. This version does not: the record gets the one line `ClickUp: not called (not built in this version)`. That changes no outcome and fails no gate.
 3. `result.md` is written from `templates/build/result.md`, and `record.md` gets `Status: complete` as its first line, last of all. The run lock is released.
 
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 4695e6c1c..c971b4077 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -29,10 +29,10 @@ GUARD = (
 MAX_SKILL_LINES = 127
 MAX_REF_LINES = 60
 MAX_UNBUILT_REF_LINES = 25
-UNBUILT_REFS = {"handoffs", "apply", "publish", "refresh"}
+UNBUILT_REFS = {"handoffs", "publish", "refresh"}
 BUILT_REFS = {
     "intake", "snapshot", "cards", "themes", "dependencies", "links", "select", "assign", "map",
-    "review", "approve", "return-contract", "errors", "files",
+    "review", "approve", "apply", "return-contract", "errors", "files",
 }  # fmt: skip
 WAVE_NAMES = [str(n) for n in range(14)] + ["R"]
 WORKER_TOOLS = ["Read", "Grep", "Glob", "Edit"]
@@ -607,7 +607,7 @@ def test_a_router_over_127_lines_fails(copy: Path) -> None:
 
 
 def test_an_unbuilt_ref_that_is_not_declared_as_scaffolding_fails(copy: Path) -> None:
-    _edit(copy / "refs" / "apply.md", "Scaffolding", "Notes")
+    _edit(copy / "refs" / "handoffs.md", "Scaffolding", "Notes")
     with pytest.raises(AssertionError, match="scaffolding"):
         check_layout(copy)
 


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): registration only, no script changed. The fix pass of review 1 changed refs/apply.md (departure bullet for `live`, journal claim), refs/errors.md with data/error-codes.json (LIVE-STALE, REPO-REFUSED, LIVE-DRIFT cells; 37 codes in three places), the frontmatter descriptions of SKILL.md and the command file. Probes of the five families are in probe-1-1.md. Evidence for AC1: artifacts/t23-test.log is the whole command on the final tree (the four named files plus the whole tests/skills/iteration_plan folder): 2475 passed, 2 skipped, both skips in test_live_smoke.py (the read test, skipped before this build, and the new write test). make sync-dev and make verify-sync pass; no .claude/ path is staged; ruff check and format pass.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/commands/iteration-plan.md b/src/superclaude/commands/iteration-plan.md
index b6fd57fd1..fef9d75d8 100644
--- a/src/superclaude/commands/iteration-plan.md
+++ b/src/superclaude/commands/iteration-plan.md
@@ -1,7 +1,7 @@
 ---
 name: iteration-plan
 version: "1.0.0"
-description: "Plan the next iteration of a team from its GitHub issues: the driver script reads GitHub and the team file, fixed-prompt workers judge each issue, a fresh reviewer checks the plan against live GitHub, and the person approves one brief. This version stops at the approval brief and writes nothing to GitHub"
+description: "Plan the next iteration of a team from its GitHub issues: the driver script reads GitHub and the team file, fixed-prompt workers judge each issue, a fresh reviewer checks the plan against live GitHub, and the person approves one brief. This version also writes the approved rows to the board with read-back (`apply --approved`, then `ready-check`), only after the approver's exact line is recorded"
 category: workflow
 complexity: advanced
 mcp-servers: []
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
index aa989f94e..aa886bcee 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:iteration-plan-protocol
-description: "Behavioral protocol for /sc:iteration-plan: plans the next iteration of a team from its GitHub issues. The driver script does every mechanical step, fixed-prompt workers write judgment cards, and a fresh reviewer checks the plan against live GitHub. This version runs waves 0 to 7, the plan review, the live check, the approval brief and the close; it writes nothing to GitHub."
+description: "Behavioral protocol for /sc:iteration-plan: plans the next iteration of a team from its GitHub issues. The driver script does every mechanical step, fixed-prompt workers write judgment cards, and a fresh reviewer checks the plan against live GitHub. This version runs waves 0 to 7, the plan review, the live check, the approval brief, the board write (`apply --approved`, then `ready-check`) and the close; it writes to GitHub only after the approver's exact line is recorded."
 allowed-tools: Read, Write, Edit, Bash, Task, Skill
 ---
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
index 3d93af681..d01d99dcf 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
@@ -44,8 +44,8 @@
     },
     {
       "code": "E-ITER-REPO-REFUSED",
-      "wave": "0",
-      "when": "a repository is not one the config names",
+      "wave": "0, 11",
+      "when": "a repository is not one the config names, or at wave 11 the configured Project is not the one intake recorded",
       "effect": "stop",
       "exit": 4
     },
@@ -186,13 +186,13 @@
       "code": "E-ITER-LIVE-DRIFT",
       "wave": "10, 11",
       "when": "a live value differs from the plan",
-      "effect": "not a stop at 10; a stop inside apply --approved",
+      "effect": "not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT)",
       "exit": 1
     },
     {
       "code": "E-ITER-LIVE-STALE",
-      "wave": "10",
-      "when": "the live read or apply-plan.tsv is older than the last build or ruling",
+      "wave": "10, 11",
+      "when": "the live read or apply-plan.tsv is older than the last build or ruling, or at wave 11 the newest live read is not later than the approval",
       "effect": "stop",
       "exit": 4
     },
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
index 69f96b0a6..95a2f4724 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
@@ -5,9 +5,10 @@ Built. `apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads
 ## Constraints
 
 - Only `apply --approved <approval id>` writes to GitHub, only rows of `apply-plan.tsv`, and only the eight kinds this build runs: `board-add`, `iteration`, `assignee-remove`, `assignee-add`, `trigger-label`, `pipeline`, `status`, `approved`. A plan with a blocked-by kind is refused (`E-ITER-KIND-NOT-APPROVED`).
-- Departure from the shared write rule (REQ 7.8): a row is never written over a value that is already set. The plan-time value is "not set". Two rulings are the only exceptions: a `move` ruling (its `iteration` row) and an `assignee-remove` ruling (one login).
+- Departure from REQ 7.8, first: `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current. Each row is read again just before its write, so an issue that closed or changed since is `skipped-closed` or `drift`. A repeat of `apply --approved` needs no new `live`.
+- Departure from REQ 7.8, second: a row is never written over a value that is already set. The plan-time value is "not set". Two rulings are the only exceptions: a `move` ruling (its `iteration` row) and an `assignee-remove` ruling (one login).
 - `approved` is written only by the guarded function, only from the writer's account, last for its story, and only when every earlier row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing.
-- Text from GitHub reaches the apply log, the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`.
+- Text from GitHub reaches the apply log, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`. The machine columns of the journal (the observed and desired values) keep their real text and hold no tab or line break.
 
 ## Order
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md
index d1730085a..c3e1ab33c 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md
@@ -10,7 +10,7 @@ The 37 codes of this skill, by wave. The same table is in `data/error-codes.json
 | `E-ITER-CONFIG-INVALID` | 0 | the team file breaks a rule; the key path is named | stop | 2 |
 | `E-ITER-GH-AUTH` | 0 | gh is not signed in or lacks a scope | stop | 4 |
 | `E-ITER-WRITER` | 0, 11 | the gh login is not the configured writer | stop | 4 |
-| `E-ITER-REPO-REFUSED` | 0 | a repository is not one the config names | stop | 4 |
+| `E-ITER-REPO-REFUSED` | 0, 11 | a repository is not one the config names, or at wave 11 the configured Project is not the one intake recorded | stop | 4 |
 | `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
 | `E-ITER-REPO-RENAMED` | 0, 10, 11 | a repository's node id no longer matches its name | stop | 4 |
 | `E-ITER-PROJECT-FIELD` | 0 | a Project field or option the config names is missing | stop | 2 |
@@ -30,8 +30,8 @@ The 37 codes of this skill, by wave. The same table is in `data/error-codes.json
 | `E-ITER-ROUTE-MISSING` | 7, 8 | a handoff needs a route and has none | not a stop; fix the input and rerun | 1 |
 | `E-ITER-HAND-EDIT` | 8 | a hand edit inside a fenced body | stop | 4 |
 | `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | a published copy could not be read to verify hand edits | stop | 3 |
-| `E-ITER-LIVE-DRIFT` | 10, 11 | a live value differs from the plan | not a stop at 10; a stop inside apply --approved | 1 |
-| `E-ITER-LIVE-STALE` | 10 | the live read or apply-plan.tsv is older than the last build or ruling | stop | 4 |
+| `E-ITER-LIVE-DRIFT` | 10, 11 | a live value differs from the plan | not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT) | 1 |
+| `E-ITER-LIVE-STALE` | 10, 11 | the live read or apply-plan.tsv is older than the last build or ruling, or at wave 11 the newest live read is not later than the approval | stop | 4 |
 | `E-ITER-REVIEW-STALE` | 10 | the review hashes differ from the current plan hash | stop | 4 |
 | `E-ITER-NOT-APPROVER` | 10 | the person recording the approval is not the approver | stop | 4 |
 | `E-ITER-APPROVAL-REFUSED` | 10 | the approval line is not the exact line | stop | 4 |
Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md:8 anchor="Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does)." chk=n,n,n,y family=departure-record fix=add a Constraints bullet that apply does not run live
F1.2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md:34 anchor="make the wave and when texts match the built behaviour" chk=n,y,n,y family=error-table fix=LIVE-STALE wave 10, 11 and REPO-REFUSED wave 0, 11 with matching when texts, in errors.md and error-codes.json
F1.3 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/errors.md:33 anchor=lib/apply.py:1038 chk=n,y,n,n family=error-table fix=E-ITER-LIVE-DRIFT effect: not a stop inside apply
F1.4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:3 anchor=SKILL.md:26 chk=n,y,n,n family=stale-description fix=frontmatter descriptions of SKILL.md and the command say the board write
F1.5 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md:10 anchor=lib/journal.py:28 chk=n,y,n,n family=untrusted-claim fix=say the machine columns keep their real value
F1.6 ac=T23.AC1 at=artifacts/t23-test.log:7 anchor="the whole <tests> folder, with the one skipped live smoke test" chk=y,n,n,n family=evidence-gap fix=rerun the full AC1 command on the final tree
Saved-probe re-check hit locations (may be empty): 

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
