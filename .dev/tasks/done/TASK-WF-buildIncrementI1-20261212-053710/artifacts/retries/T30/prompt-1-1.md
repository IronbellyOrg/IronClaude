408193d62c0a55ebebd0864705515c664f3bb264
Review one task for spec compliance.

Task brief: ## Task 30: Register the command and finish the increment

Depends on: Task 11, Task 28, Task 29

Do registration items 5 to 9 of design section 14 and the repository test edits that go with them. Add one "Other commands" row for `/sc:iteration-plan` to `src/superclaude/core/HOW-WE-WORK.md` after the `/sc:issue` row, ending like the `/sc:closeout` row with "For a person or a coordinator, never a worker.", then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`; update `_OTHER_COMMANDS` in `tests/core/test_how_we_work_routing_table.py` and `_POST_REFRESH_ADDITIONS` in `tests/recommend/test_routing_refresh.py`. Add `/sc:iteration-plan` to the never-as-worker bullet of `src/superclaude/core/WORKER-CONTRACT.md` and to `NEVER_AS_WORKER` and the expected bullet text in `tests/skills/test_worker_contract.py` (the bullet text is compared at the "never-as-worker" entry near the top of the file). Add a `CHANGELOG.md` entry, a row or section in `docs/user-guide/commands.md`, and `docs/designs/sc-iteration-plan.md` beside `docs/designs/sc-closeout.md` as a copy of the design that leaves out the grounding line (it holds an absolute worktree path) and the personal names. Create no plugin copy of the skill or command (D19) and no `.gitignore` entry. Run `make sync-dev`, `make verify-sync`, the scan `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}` and justify each hit as an allowed form, then the new tests, `make test` and `make lint`.

Acceptance criteria:
- `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/skills/test_worker_contract.py` passes, and the routing-guide copy under `plugins/superclaude/skills/sc-recommend/refs/` is byte-identical to `src/superclaude/core/HOW-WE-WORK.md` (`cmp` exits 0).
- `make verify-sync` passes, `git status` shows nothing staged under the project's `.claude/` mirror folders, and the path scan has no hit in the new primitives that tells an agent to read another primitive by a `src/superclaude/` path.
- `make test` and `make lint` pass, or each remaining failure is shown to exist unchanged on a clean checkout of the base branch; the output is saved to `./artifacts/t30-test.log` and `./artifacts/t30-lint.log`.

AC ids (source order):
T30.AC1: `uv run pytest tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/skills/test_worker_contract.py` passes, and the routing-guide copy under `plugins/superclaude/skills/sc-recommend/refs/` is byte-identical to `src/superclaude/core/HOW-WE-WORK.md` (`cmp` exits 0).
T30.AC2: `make verify-sync` passes, `git status` shows nothing staged under the project's `.claude/` mirror folders, and the path scan has no hit in the new primitives that tells an agent to read another primitive by a `src/superclaude/` path.
T30.AC3: `make test` and `make lint` pass, or each remaining failure is shown to exist unchanged on a clean checkout of the base branch; the output is saved to `./artifacts/t30-test.log` and `./artifacts/t30-lint.log`.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: 408193d62c0a55ebebd0864705515c664f3bb264
Diff against the start snapshot: diff --git a/CHANGELOG.md b/CHANGELOG.md
index ed542eac8..3e6cfea54 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,13 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### New command: `/sc:iteration-plan` and the `sc-iteration-plan-protocol` skill (increment I-1, plan to the approval brief)
+
+- `/sc:iteration-plan` plans the next iteration of a team from its GitHub issues. A driver script (`iterplan.py`) does every mechanical step, fixed-prompt workers (the new `iterplan-worker` agent) write one judgment card per issue and group the issues into themes, and a fresh reviewer checks the links and the plan against live GitHub on the shared review engine (`superclaude review`). The run ends with an approval brief for the team's approver. It is for a person or a coordinator, never a worker, and has no `--unattended` mode.
+- This first increment builds waves 0 to 7 (intake, snapshot, cards, themes and dependencies, cross-issue analysis, selection, assignment, work map), the plan review, the live check, the write plan, the approval brief, `ruling approve` and the close with the `status` report and the nine-key result block. It writes nothing to GitHub: an approval records the go and changes no board. Waves 8 (handoff files), 11 (board write), 12 (publication) and the refresh are declared and report "wave <n> not built in this version", so a run ends `partial`.
+- The worker agent can only `Read`, `Grep`, `Glob` and `Edit`, and a new `PreToolUse` guard (`iterplan-worker-guard.sh`) confines its `Edit` to the one stub file the driver wrote for it. The driver refuses to start a wave when the guard cannot run.
+- The command is added to the never-as-worker list of the worker contract and to the "Other commands" table of the routing guide. Tests: `tests/commands/test_iteration_plan_command.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/iteration_plan/` (including an offline replay of an Iteration-4-shaped run and an opt-in live smoke test) and the guard tests in `tests/hooks/`.
+
 ### ccsession: Muse Ember 1.1 joins Tier 4 (issue 523)
 
 - The ccsession model data (`ccsession-models.json`) is now version `2026-12-10.1`. Tier 4 resolves as GPT-6 Luna, Muse Ember 1.1, Claude Haiku 5.5, Grok 4.7, in that order, and `muse-ember-1.1` is added to the picker list (after `glm-5.4`), the 1M context list and the display names ("Muse Ember 1.1"). The review tier data (`review-tiers.default.json`) is version 1.4.0 with the same Tier 4 list and a name and class for the new id. Its `review-seat-5c` seat, the default review panel's third reviewer, still names `muse-ember-1.0` and is not changed. The tests, the packaged golden fixture and the docs that name Tier 4 follow.
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 002a50bbc..6c232bc31 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -8,7 +8,7 @@
 
 **Last Updated**: 2026-12-08, checked against `master` commit `51f0c9a1` (untagged; the version metadata still reads 6.1.0).
 
-**Command count**: `master` ships 38 commands. The `v6.1.0` tag shipped 34 (`/sc:tdd` was removed in 6.1.0), and `v6.0.0` shipped 35. The four commands that `master` added after the `v6.1.0` tag are `/sc:closeout`, `/sc:coordinator`, `/sc:spec-panel-stoprule` and `/sc:worktrees`; a machine installed from the `v6.1.0` tag does not have them.
+**Command count**: `master` ships 39 commands. The `v6.1.0` tag shipped 34 (`/sc:tdd` was removed in 6.1.0), and `v6.0.0` shipped 35. The five commands that `master` added after the `v6.1.0` tag are `/sc:closeout`, `/sc:coordinator`, `/sc:iteration-plan`, `/sc:spec-panel-stoprule` and `/sc:worktrees`; a machine installed from the `v6.1.0` tag does not have them.
 
 ---
 
@@ -43,6 +43,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 | `/sc:agent` | Session controller for investigate, build, review | `agent.md` | Yes |
 | `/sc:release-split` | Two-phase release split analysis | `release-split.md` | Report only |
 | [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton) | Operator only: open the coordinator session of one project. A skeleton: only Wave 0 is built (new on `master` after the `v6.1.0` tag) | `coordinator.md` | Wave 0 writes nothing; the later waves are not built yet |
+| [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) | Person or coordinator only: plan the next iteration of a team from its GitHub issues, up to an approval brief (new on `master` after the `v6.1.0` tag) | `iteration-plan.md` | Writes only its run folder; nothing is written to GitHub in this version |
 
 ### 2. DISCOVERY
 
@@ -459,6 +460,32 @@ It takes no flags. Any argument prints the usage block and stops with nothing wr
 
 ---
 
+### `/sc:iteration-plan` - Plan the Next Iteration
+
+**Status:** For a person, or a coordinator session on the person's recorded authorization; never a worker, and it has no `--unattended` mode. It is on `master` after the `v6.1.0` tag, so a machine installed from the `v6.1.0` tag does not have it. This is the first increment: it plans up to an approval brief and writes nothing to GitHub.
+
+**When to use:** You run the planning of one iteration for a team whose people, repositories and board are named in a team file (`~/.config/superclaude/iteration-plan.json` by default; `templates/team.example.json` in the skill shows the shape and is refused as it stands).
+
+**What it does:** a driver script reads the team file and live GitHub and does every counting and checking step. Fixed-prompt workers (the `iterplan-worker` agent, which can only read and fill one stub file) write one judgment card per issue and group the issues into themes and features. The session then selects and assigns the stories, builds a work map with one task per person and feature, has a fresh reviewer check the links and the plan against live GitHub (up to three rounds), re-reads GitHub, plans the board writes and builds `approval-brief.md`. The approver answers with one exact line, `approved ap-<run id>-plan-<plan code>`. Waves 8 (handoff files), 11 (board write) and 12 (publication) and the refresh are not built yet: the run records "wave <n> not built in this version" and ends `partial`.
+
+**Syntax:**
+
+```
+/sc:iteration-plan [--config <path>] [--iteration "<title>"]
+/sc:iteration-plan --resume <run-id> [--take-over] [--amend-config] [--refresh]
+/sc:iteration-plan --status <run-id>
+```
+
+Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--config`, or `--take-over` or `--amend-config` without `--resume` prints the usage block and stops with nothing written. `--refresh` is not built in this version.
+
+**Output:** a run folder (under the config's `run_root`) with the run record, the plan files, the review ledgers and `approval-brief.md`, and one result block with nine keys printed last. A wait ends with one `DECISION NEEDED:` line.
+
+**Related:** [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton), [`/sc:issue`](#scissue---github-issue-claim-and-create), [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (its not-done note is read as carry-over).
+
+**MCP servers:** none
+
+---
+
 ### `/sc:pm` - Project Manager Agent
 
 **Status:** A command. It runs only when you invoke it; nothing activates it automatically.
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index b38acb2d0..a67914ea4 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -300,6 +300,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:graph` | Check whether this worktree's code-graph index is ready (`/sc:graph status`, the default); `/sc:graph init` is the manual indexing path for a worktree the session-start hook did not index, since the hook indexes new checkouts by default. |
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
 | `/sc:issue` | Claim an existing GitHub issue on the origin repo (`--claim <number or url>`): it first stops, naming each open blocker, while a GitHub "blocked by" issue is still open (a blocked-by list it cannot read does not stop the claim); otherwise it assigns the issue to you, checks its accuracy against today's code, writes a summary and a next-step prompt, then creates an Orca worktree and launches an agent in it at the `--pipeline` level (with no `--pipeline` the level is picked from the issue: `full` for a bug or a simple or medium feature of 16 hours or less, `worktree` for a complex feature, one over 16 hours or one it cannot classify; `full`: implement, with no commit or push; `worktree`: plan, then wait for approval; `--submit` with `full`: also commit, push and open a PR; `none`: no worktree and no agent, you run the steps yourself) and never merges. Create (`--create "<description>"`) files a templated GitHub issue on the origin repo with an issue type, the Complexity field and a mode label. Both post directly to GitHub and write `.dev/issues/`. |
+| `/sc:iteration-plan` | Plan the next iteration of a team from its GitHub issues (`/sc:iteration-plan [--config <path>] [--iteration "<title>"]`, then `--resume <run-id>` or `--status <run-id>`): it reads the team file and live GitHub, has workers write a card per issue, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan against live GitHub, and stops with an approval brief for the approver. This version writes nothing to GitHub; the board write, the handoff files, the publication and the refresh are not built yet. For a person or a coordinator, never a worker. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index b38acb2d0..a67914ea4 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -300,6 +300,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:graph` | Check whether this worktree's code-graph index is ready (`/sc:graph status`, the default); `/sc:graph init` is the manual indexing path for a worktree the session-start hook did not index, since the hook indexes new checkouts by default. |
 | `/sc:impact` | Report what depends on named symbols or on a diff (`--diff <base>`), production and test dependents with call-site checks, plus an advisory test list with `--tests`; it writes `impact.md` and `return-contract.yaml` and changes no code. |
 | `/sc:issue` | Claim an existing GitHub issue on the origin repo (`--claim <number or url>`): it first stops, naming each open blocker, while a GitHub "blocked by" issue is still open (a blocked-by list it cannot read does not stop the claim); otherwise it assigns the issue to you, checks its accuracy against today's code, writes a summary and a next-step prompt, then creates an Orca worktree and launches an agent in it at the `--pipeline` level (with no `--pipeline` the level is picked from the issue: `full` for a bug or a simple or medium feature of 16 hours or less, `worktree` for a complex feature, one over 16 hours or one it cannot classify; `full`: implement, with no commit or push; `worktree`: plan, then wait for approval; `--submit` with `full`: also commit, push and open a PR; `none`: no worktree and no agent, you run the steps yourself) and never merges. Create (`--create "<description>"`) files a templated GitHub issue on the origin repo with an issue type, the Complexity field and a mode label. Both post directly to GitHub and write `.dev/issues/`. |
+| `/sc:iteration-plan` | Plan the next iteration of a team from its GitHub issues (`/sc:iteration-plan [--config <path>] [--iteration "<title>"]`, then `--resume <run-id>` or `--status <run-id>`): it reads the team file and live GitHub, has workers write a card per issue, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan against live GitHub, and stops with an approval brief for the approver. This version writes nothing to GitHub; the board write, the handoff files, the publication and the refresh are not built yet. For a person or a coordinator, never a worker. |
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 638cddd57..caf867778 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -21,7 +21,7 @@ The dispatch preamble that Orca gives each worker is the authority for Orca verb
 
   A command invoked by another command, through the Skill tool or the Agent tool, is never checked; the nested propagation rule governs it. The guard checks once, before the first run: a WC-3 re-invocation keeps every token of the brief's `Command:` line, `--unattended` included, and only adds the answer. A refusal is report-only: the worker never installs or refreshes a command copy and never rewrites its own brief; the coordinator repairs the cause and creates a new Task (WC-6).
 - **Governed work agent**: an agent the coordinator started with `worker-start` in an issue worktree, with a launch-level nonce from `pending` and a `launch` brief row, as the Handoff duty (section 4) describes. It runs the chain of its rendered launch prompt. The brief has no `Command:` lines, so the brief guard has nothing to check. The commands inside the launch prompt are not forced to carry `--unattended`; this contract states that openly and does not claim otherwise. It asks only through the preamble's `ask`, ends with `worker_done` carrying `--report-path .dev/issues/<N>/result.md`, and keeps every outward action off (WC-9). At level `full-submit` only, it also commits, pushes its own feature branch and opens its pull request through `/sc:pr-submit --monitor 3`, under the Full Submit go of the Git and GitHub ownership rules (amendment A5, approved 2026-12-03). That go does not cover a plan package whose review failed: the agent runs the plan gate (the `gate` subcommand of the workflow skill's remediation script, given the issue number) after its commit and before its push, and pushes only when the gate passes (Git and GitHub ownership rules). Other mentions of a governed work agent in this contract refer to this definition. After /sc:implement and the scope check, the coordinator's instruction under standing order O2 lets it run `/sc:pr-submit --monitor 3` in its own top-level session at any level; this adds no other outward action.
-- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard. The one exception is a governed work agent at level `full-submit`, which runs `/sc:pr-submit --monitor 3` in its own session under the Full Submit go; every other worker still never runs it, and the coordinator runs it only under standing order O3. A governed work agent that finished /sc:implement and that the coordinator told to run it under standing order O2 is the same kind of exception; the coordinator never runs it as a worker.
+- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:iteration-plan`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard. The one exception is a governed work agent at level `full-submit`, which runs `/sc:pr-submit --monitor 3` in its own session under the Full Submit go; every other worker still never runs it, and the coordinator runs it only under standing order O3. A governed work agent that finished /sc:implement and that the coordinator told to run it under standing order O2 is the same kind of exception; the coordinator never runs it as a worker.
 - **Nested propagation rule**: under `--unattended`, a command that invokes another `/sc:` command or protocol skill, through the Skill tool or the Agent tool, passes `--unattended` when the invoked command accepts it at this phase, together with its own report directory `<caller report-dir>/nested/<command>-<n>/` (WC-4, WC-11). The caller lists the nested contract in its `artifacts`; only the top-level contract drives WC-5. When the invoked command does not accept the flag yet, that step must be gate-free, or the caller skips it under `--unattended` and records the skip in its contract. Each command's `## Unattended mode` section names its nested invocations.
   Reading a nested result: when the nested worker contract says `blocked`, the caller stops at that step and writes its own contract with `worker_status: blocked`, `blocked_question` set to the nested question prefixed with the nested command's name, and the nested contract in `artifacts`; when it says `failed`, or no nested contract exists, the caller takes its own documented failure path for that step (fallback, skip and record, or stop), and if that ends the run it writes `worker_status: failed` with the nested command and its reason in `reason`; `succeeded` and `partial` count as the step completing.
 
diff --git a/tests/core/test_how_we_work_routing_table.py b/tests/core/test_how_we_work_routing_table.py
index b80dac2e8..120ba8a68 100644
--- a/tests/core/test_how_we_work_routing_table.py
+++ b/tests/core/test_how_we_work_routing_table.py
@@ -31,6 +31,7 @@ _OTHER_COMMANDS = {
     "sc:graph",
     "sc:impact",
     "sc:issue",
+    "sc:iteration-plan",
     "sc:sweep",
     "sc:worktrees",
     "sc:agent",
diff --git a/tests/recommend/test_routing_refresh.py b/tests/recommend/test_routing_refresh.py
index f7dfab337..6cd801bbf 100644
--- a/tests/recommend/test_routing_refresh.py
+++ b/tests/recommend/test_routing_refresh.py
@@ -32,9 +32,10 @@ _PACKAGE = "TASK-RESEARCH-recommend-refresh-20261024-044336"
 # Commands shipped after the frozen routing-refresh research package was written:
 # issue #323 (codegraph adoption, Phase 3) adds /sc:graph and /sc:impact, and
 # issue #302 adds /sc:issue, issue #668 adds /sc:closeout and issue #687 adds
-# /sc:worktrees, and issue #785 adds /sc:coordinator. The package is frozen, so the
-# shipped set is compared minus these additions.
-_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "impact", "issue", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
+# /sc:worktrees, and issue #785 adds /sc:coordinator, and the iteration planning skill
+# adds /sc:iteration-plan. The package is frozen, so the shipped set is compared minus
+# these additions.
+_POST_REFRESH_ADDITIONS = {"closeout", "coordinator", "graph", "impact", "issue", "iteration-plan", "spec-panel-stoprule", "sweep", "worktrees"}  # fmt: skip
 # Commands removed after the frozen package was written: /sc:spawn (replaced by
 # Orca), build, save, load, improve, cli-portify, index, index-repo and
 # review-translation (moved to the snapshot fork) went in 6.0.0, as did the roadmap,
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 771fcd1c6..4fbd87d50 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -86,7 +86,7 @@ RULE_PHRASES = {
     "never-as-worker": (
         "**Never-as-worker list**",
         [
-            "`/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, "
+            "`/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:iteration-plan`, `/sc:pm`, `/sc:sweep`, "
             "`/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers"
         ],
     ),
@@ -985,6 +985,7 @@ NEVER_AS_WORKER = (
     "/sc:git",
     "/sc:help",
     "/sc:issue",
+    "/sc:iteration-plan",
     "/sc:pm",
     "/sc:swarm-wizard",
     "/sc:pr-submit",
@@ -2922,6 +2923,11 @@ _GIT_REFS_REASON = (
     "visible add, commit and update-ref calls that only a person-typed line authorizes"
 )
 
+_ITERPLAN_REASON = (
+    "/sc:iteration-plan is on the never-as-worker list; the line is error text or a source label of its "
+    "read-only gh wrapper, which refuses every write call"
+)
+
 # (repo-relative path, verb(s), stripped line) -> (category, one-line reason)
 WRITE_VERB_CLASSIFICATION = {
     (
@@ -4323,6 +4329,42 @@ WRITE_VERB_CLASSIFICATION = {
         "gh pr",
         'pj=$(gh pr view "$PR" --repo "$GH_REPO" --json mergedAt </dev/null 2>/dev/null) || term_out kept why=lookup_failed',
     ): ("never-worker", _CLOSEOUT_REASON),
+    # /sc:iteration-plan (increment I-1): the read-only wrapper lib/gh.py and the source labels of lib/intake.py.
+    (
+        "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py",
+        "gh api",
+        'raise GhError("E-ITER-REPO-REFUSED", "a gh api call has no path", 4)',
+    ): ("never-worker", _ITERPLAN_REASON),
+    (
+        "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py",
+        "gh api",
+        'raise GhError("E-ITER-REPO-REFUSED", f"gh api {flag} is refused: this skill reads only", 4)',
+    ): ("never-worker", _ITERPLAN_REASON),
+    (
+        "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py",
+        "gh api",
+        'raise GhError("E-ITER-REPO-REFUSED", "field flags turn a gh api call into a write; only graphql reads use them", 4)',
+    ): ("never-worker", _ITERPLAN_REASON),
+    (
+        "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py",
+        "gh api",
+        'raise GhError("E-ITER-REPO-REFUSED", f"gh api {bare} is not a path this skill reads", 4)',
+    ): ("never-worker", _ITERPLAN_REASON),
+    (
+        "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py",
+        "gh api",
+        'return {"person": writer["id"], "login": login, "id": user.get("id"), "type": user.get("type", ""), "source": "gh api user"}',
+    ): ("never-worker", _ITERPLAN_REASON),
+    (
+        "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py",
+        "gh api",
+        '"push": bool((body.get("permissions") or {}).get("push")), "source": f"gh api repos/{r[\'repo\']}",',
+    ): ("never-worker", _ITERPLAN_REASON),
+    (
+        "src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py",
+        "gh api",
+        '"iterations": sorted(iterations, key=lambda i: i["start"]), "source": "gh api graphql projectV2"}',
+    ): ("never-worker", _ITERPLAN_REASON),
 }
 
 


NOTE: docs/designs/sc-iteration-plan.md (1251 lines, new) is left out of this diff because it is a mechanical copy of .dev/brainstorms/20261209-iteration-planning-skill/design-spec.md. Task text: a copy that leaves out the grounding line (absolute worktree path) and the personal names. Check it with Read and Grep: no line starting "Grounding:", no word Clay, Ryan, William, no /home/ path; one added sentence on line 7 explains the replacements.


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
