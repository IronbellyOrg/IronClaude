61b56a606454725a7e95f7de2ef08fcdf9249613
Review one task for spec compliance.

Task brief: ## Task 1: Put /sc:post-release on the never-as-worker list

Edit `src/superclaude/core/WORKER-CONTRACT.md` (the `**Never-as-worker list**` line, line 24) to add `/sc:post-release` between `/sc:pm` and `/sc:release`. Make the matching edits in the same change: the `RULE_PHRASES["never-as-worker"]` sentence and the `NEVER_AS_WORKER` tuple in `tests/skills/test_worker_contract.py`; the mirror list in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (the never-as-worker bullet near line 991); the list in `docs/user-guide/orchestrator-mode.md` (line 29); and any other file the Grep for the list of `/sc:release-testing` names finds (for example `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md`). Do not add an `## Unattended mode` section to the command and do not change `P4_COMMANDS`.

Order the work test first: add the tuple entry and the phrase, run `uv run pytest tests/skills/test_worker_contract.py -k "never_as_worker"` and see the new parametrized case fail, then edit the contract and the docs.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -k never_as_worker` fails before the contract edit (the new `test_never_as_worker_check_fails_when_command_removed[/sc:post-release]` case and the list check) and passes after it.
- `WORKER-CONTRACT.md`, the developer guide bullet and `orchestrator-mode.md` each name `/sc:post-release` in the never-as-worker list, in the same order as the contract line.
- The contract still says the list does not guard a governed work agent's brief (it has no `Command:` lines) or a command called by another command; Task 9 repeats this in the skill's Boundaries.

AC ids: T1.AC1, T1.AC2, T1.AC3
T1.AC1 = `uv run pytest tests/skills/test_worker_contract.py -k never_as_worker` fails before the contract edit (the new `test_never_as_worker_check_fails_when_command_removed[/sc:post-release]` case and the list check) and passes after it.
T1.AC2 = `WORKER-CONTRACT.md`, the developer guide bullet and `orchestrator-mode.md` each name `/sc:post-release` in the never-as-worker list, in the same order as the contract line.
T1.AC3 = The contract still says the list does not guard a governed work agent's brief (it has no `Command:` lines) or a command called by another command; Task 9 repeats this in the skill's Boundaries.
Global constraints: ## Constraints

- Add no size, line-count or file-count limit to the command, the skill, its references or their tests. Pull request 1381 (issue 1379) removes the invented caps; do not touch or re-add those assertions.
- The Blocking worker-stance finding takes the review's recommendation: `/sc:post-release` is person-run and joins the never-as-worker list, with no `--unattended` section. The list cannot guard a governed work agent's brief or a command called by another command, and the skill says so; the supported caller is a person's own session, directly or through a command that person ran (F-02).
- Do not build the issue 1374 nesting (an `--anchor` flag, or `/sc:release-prep` calling post-release). Keep every edit compatible with it: no new flag, and no wording that forbids a caller from passing a version.
- Installed primitives (the command, the skill, its refs and its script) never name a `src/superclaude/...` path. They name the skill folder as `<skill base>` (installed `~/.claude/skills/sc-post-release-protocol/` first, then the project `.claude/skills/sc-post-release-protocol/`).
- Never stage or commit anything under `.claude/`. Edit `src/superclaude/` and the tests, then run `make sync-dev` and `make verify-sync` only to check.
- Python tests run with `uv run pytest`; the script is called in skill text as `uv run --no-project python "<skill base>/scripts/resolve.py" ...`. No `rm` command is used anywhere; scratch folders come from `mktemp -d` or pytest's `tmp_path`.
- Shared files (the never-as-worker list, `CHANGELOG.md`, `docs/user-guide/commands.md`, `tests/skills/test_worker_contract.py`) are edited by other workers: keep every addition and merge `origin/integration` before each push.
- Plain English, no em dashes or en dashes, times in US Central.
Start sha: 61b56a606454725a7e95f7de2ef08fcdf9249613
Diff against the start snapshot: 
diff --git a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
index 07433edbc..d3db4485e 100644
--- a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
+++ b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
@@ -988,7 +988,7 @@ Orca can run IronClaude commands as workers under an Orca coordinator (the `/orc
 
 #### Deciding whether a new command can be a worker
 
-- The never-as-worker list (`~/.claude/WORKER-CONTRACT.md`, section 1): `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. These commands are never dispatched as workers and get no `--unattended` mode.
+- The never-as-worker list (`~/.claude/WORKER-CONTRACT.md`, section 1): `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. These commands are never dispatched as workers and get no `--unattended` mode.
 - Per the rollout plan, these are commands whose purpose is orchestration, a conversation with a human, or an outward action that must be authorized, so making them workers would remove their purpose.
 - Adding a command to the list is a maintainer edit of `src/superclaude/core/WORKER-CONTRACT.md` and of `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py`.
 - Any other command gets `--unattended` only after each of its gates has an unattended resolution (WC-2).
diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index a739888dc..fb0eaebd0 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -26,7 +26,7 @@ This guide covers what each piece does and how to use it. The rules the coordina
 - **Orca creates the worktrees** at its default location. Do not create them with raw `git worktree add`.
 - **Workers that edit project files need their own worktree.** Report-only workers may share the feature worktree, because they write only under `.dev/`. A worker that runs `/sc:implement` while anything else may write outside `.dev/` in the same worktree, or whose brief grants a local commit, or that is a parallel experiment to compare or discard, gets its own child worktree (rule WC-11 in the worker contract). The coordinator decides this when it writes the brief.
 - **PRs go through `/sc:pr-submit --monitor 3`**, on `IronbellyOrg/IronClaude` only.
-- Some commands are never workers: `/sc:pr-submit`, `/sc:sweep`, `/sc:closeout`, `/sc:coordinator`, `/sc:worktrees`, `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release-testing` and `/sc:swarm-wizard` stay with the coordinator or the person, except that the governed Full Submit agent runs `/sc:pr-submit --monitor 3` for its own feature branch when its launch prompt names it.
+- Some commands are never workers: `/sc:pr-submit`, `/sc:sweep`, `/sc:closeout`, `/sc:coordinator`, `/sc:worktrees`, `/sc:agent`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release-testing` and `/sc:swarm-wizard` stay with the coordinator or the person, except that the governed Full Submit agent runs `/sc:pr-submit --monitor 3` for its own feature branch when its launch prompt names it.
 
 ## Watching a run
 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index eee3605c1..3984ccd70 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -21,7 +21,7 @@ The dispatch preamble that Orca gives each worker is the authority for Orca verb
 
   A command invoked by another command, through the Skill tool or the Agent tool, is never checked; the nested propagation rule governs it. The guard checks once, before the first run: a WC-3 re-invocation keeps every token of the brief's `Command:` line, `--unattended` included, and only adds the answer. A refusal is report-only: the worker never installs or refreshes a command copy and never rewrites its own brief; the coordinator repairs the cause and creates a new Task (WC-6).
 - **Governed work agent**: an agent the coordinator started with `worker-start` in an issue worktree, with a launch-level nonce from `pending` and a `launch` brief row, as the Handoff duty (section 4) describes. It runs the chain of its rendered launch prompt. The brief has no `Command:` lines, so the brief guard has nothing to check. The commands inside the launch prompt are not forced to carry `--unattended`; this contract states that openly and does not claim otherwise. It asks only through the preamble's `ask` (a relayed Ruling comes back as the reply to that ask; WC-3, Governed route), ends with `worker_done` carrying `--report-path .dev/issues/<N>/result.md`, and keeps every outward action off (WC-9). At level `full-submit` only, it also commits, pushes its own feature branch and opens its pull request through `/sc:pr-submit --monitor 3`, under the Full Submit go of the Git and GitHub ownership rules (amendment A5, approved 2026-12-03). That go does not cover a plan package whose review failed: the agent runs the plan gate (the `gate` subcommand of the workflow skill's remediation script, given the issue number) after its commit and before its push, and pushes only when the gate passes (Git and GitHub ownership rules). Other mentions of a governed work agent in this contract refer to this definition. After /sc:implement and the scope check, the coordinator's instruction under standing order O2 lets it run `/sc:pr-submit --monitor 3` in its own top-level session at any level; this adds no other outward action.
-- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard. The one exception is a governed work agent at level `full-submit`, which runs `/sc:pr-submit --monitor 3` in its own session under the Full Submit go; every other worker still never runs it, and the coordinator runs it only under standing order O3. A governed work agent that finished /sc:implement and that the coordinator told to run it under standing order O2 is the same kind of exception; the coordinator never runs it as a worker.
+- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard. The one exception is a governed work agent at level `full-submit`, which runs `/sc:pr-submit --monitor 3` in its own session under the Full Submit go; every other worker still never runs it, and the coordinator runs it only under standing order O3. A governed work agent that finished /sc:implement and that the coordinator told to run it under standing order O2 is the same kind of exception; the coordinator never runs it as a worker.
 - **Nested propagation rule**: under `--unattended`, a command that invokes another `/sc:` command or protocol skill, through the Skill tool or the Agent tool, passes `--unattended` when the invoked command accepts it at this phase, together with its own report directory `<caller report-dir>/nested/<command>-<n>/` (WC-4, WC-11). The caller lists the nested contract in its `artifacts`; only the top-level contract drives WC-5. When the invoked command does not accept the flag yet, that step must be gate-free, or the caller skips it under `--unattended` and records the skip in its contract. Each command's `## Unattended mode` section names its nested invocations.
   Reading a nested result: when the nested worker contract says `blocked`, the caller stops at that step and writes its own contract with `worker_status: blocked`, `blocked_question` set to the nested question prefixed with the nested command's name, and the nested contract in `artifacts`; when it says `failed`, or no nested contract exists, the caller takes its own documented failure path for that step (fallback, skip and record, or stop), and if that ends the run it writes `worker_status: failed` with the nested command and its reason in `reason`; `succeeded` and `partial` count as the step completing.
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index f04df534a..f359e4a4a 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -86,7 +86,7 @@ RULE_PHRASES = {
     "never-as-worker": (
         "**Never-as-worker list**",
         [
-            "`/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, "
+            "`/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:sweep`, "
             "`/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers"
         ],
     ),
@@ -1042,6 +1042,7 @@ NEVER_AS_WORKER = (
     "/sc:help",
     "/sc:issue",
     "/sc:pm",
+    "/sc:post-release",
     "/sc:release",
     "/sc:release-prep",
     "/sc:release-testing",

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
