ab1fb00dac63f79b2933de17f498f295c59025b3
Review one task for spec compliance.

Task brief: ## Task 10: Add /sc:release-prep to the never-as-worker list in the three places and the test pins

Depends on: Task 7

Add `/sc:release-prep` to the never-as-worker list in the places that must change together: the line starting `- **Never-as-worker list**:` in `src/superclaude/core/WORKER-CONTRACT.md` (keep the list on that one line; insert `` `/sc:release-prep` `` between `` `/sc:pm` `` and `` `/sc:sweep` ``, so the sentence reads `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release-prep`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` ...); the mirror sentence at the line starting `- The never-as-worker list (` in `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (near line 991); and in `tests/skills/test_worker_contract.py` the `NEVER_AS_WORKER` tuple (add `"/sc:release-prep"`) and the pinned sentence in `RULE_PHRASES["never-as-worker"]` (the two string lines near lines 89 and 90), which must change together with the contract line because `test_contract_states_rule` compares them. Leave the second row `full-submit-exception-never-as-worker` and the other tests that read the list line untouched.

Acceptance criteria (ids added by the orchestrator):
T10.AC1: `uv run pytest tests/skills/test_worker_contract.py -k "never_as_worker or contract_states_rule" -v` passes, including the parametrised removal test `test_never_as_worker_check_fails_when_command_removed`, which now also runs for `/sc:release-prep`.
T10.AC2: The list stays on one line (`_check_never_as_worker` asserts it) and the sentence in `WORKER-CONTRACT.md`, the developer guide line and `RULE_PHRASES` carry the same order of names.
T10.AC3: `make verify-sync` passes after `make sync-dev`.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: ab1fb00dac63f79b2933de17f498f295c59025b3
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index 638cddd57..e06ea8916 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -21,7 +21,7 @@ The dispatch preamble that Orca gives each worker is the authority for Orca verb
 
   A command invoked by another command, through the Skill tool or the Agent tool, is never checked; the nested propagation rule governs it. The guard checks once, before the first run: a WC-3 re-invocation keeps every token of the brief's `Command:` line, `--unattended` included, and only adds the answer. A refusal is report-only: the worker never installs or refreshes a command copy and never rewrites its own brief; the coordinator repairs the cause and creates a new Task (WC-6).
 - **Governed work agent**: an agent the coordinator started with `worker-start` in an issue worktree, with a launch-level nonce from `pending` and a `launch` brief row, as the Handoff duty (section 4) describes. It runs the chain of its rendered launch prompt. The brief has no `Command:` lines, so the brief guard has nothing to check. The commands inside the launch prompt are not forced to carry `--unattended`; this contract states that openly and does not claim otherwise. It asks only through the preamble's `ask`, ends with `worker_done` carrying `--report-path .dev/issues/<N>/result.md`, and keeps every outward action off (WC-9). At level `full-submit` only, it also commits, pushes its own feature branch and opens its pull request through `/sc:pr-submit --monitor 3`, under the Full Submit go of the Git and GitHub ownership rules (amendment A5, approved 2026-12-03). That go does not cover a plan package whose review failed: the agent runs the plan gate (the `gate` subcommand of the workflow skill's remediation script, given the issue number) after its commit and before its push, and pushes only when the gate passes (Git and GitHub ownership rules). Other mentions of a governed work agent in this contract refer to this definition. After /sc:implement and the scope check, the coordinator's instruction under standing order O2 lets it run `/sc:pr-submit --monitor 3` in its own top-level session at any level; this adds no other outward action.
-- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard. The one exception is a governed work agent at level `full-submit`, which runs `/sc:pr-submit --monitor 3` in its own session under the Full Submit go; every other worker still never runs it, and the coordinator runs it only under standing order O3. A governed work agent that finished /sc:implement and that the coordinator told to run it under standing order O2 is the same kind of exception; the coordinator never runs it as a worker.
+- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release-prep`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard. The one exception is a governed work agent at level `full-submit`, which runs `/sc:pr-submit --monitor 3` in its own session under the Full Submit go; every other worker still never runs it, and the coordinator runs it only under standing order O3. A governed work agent that finished /sc:implement and that the coordinator told to run it under standing order O2 is the same kind of exception; the coordinator never runs it as a worker.
 - **Nested propagation rule**: under `--unattended`, a command that invokes another `/sc:` command or protocol skill, through the Skill tool or the Agent tool, passes `--unattended` when the invoked command accepts it at this phase, together with its own report directory `<caller report-dir>/nested/<command>-<n>/` (WC-4, WC-11). The caller lists the nested contract in its `artifacts`; only the top-level contract drives WC-5. When the invoked command does not accept the flag yet, that step must be gate-free, or the caller skips it under `--unattended` and records the skip in its contract. Each command's `## Unattended mode` section names its nested invocations.
   Reading a nested result: when the nested worker contract says `blocked`, the caller stops at that step and writes its own contract with `worker_status: blocked`, `blocked_question` set to the nested question prefixed with the nested command's name, and the nested contract in `artifacts`; when it says `failed`, or no nested contract exists, the caller takes its own documented failure path for that step (fallback, skip and record, or stop), and if that ends the run it writes `worker_status: failed` with the nested command and its reason in `reason`; `succeeded` and `partial` count as the step completing.
 
diff --git a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
index a96a2818f..da1faa2aa 100644
--- a/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
+++ b/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
@@ -988,7 +988,7 @@ Orca can run IronClaude commands as workers under an Orca coordinator (the `/orc
 
 #### Deciding whether a new command can be a worker
 
-- The never-as-worker list (`~/.claude/WORKER-CONTRACT.md`, section 1): `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. These commands are never dispatched as workers and get no `--unattended` mode.
+- The never-as-worker list (`~/.claude/WORKER-CONTRACT.md`, section 1): `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release-prep`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. These commands are never dispatched as workers and get no `--unattended` mode.
 - Per the rollout plan, these are commands whose purpose is orchestration, a conversation with a human, or an outward action that must be authorized, so making them workers would remove their purpose.
 - Adding a command to the list is a maintainer edit of `src/superclaude/core/WORKER-CONTRACT.md` and of `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py`.
 - Any other command gets `--unattended` only after each of its gates has an unattended resolution (WC-2).
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index 771fcd1c6..b5c734dba 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -86,7 +86,7 @@ RULE_PHRASES = {
     "never-as-worker": (
         "**Never-as-worker list**",
         [
-            "`/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, "
+            "`/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:release-prep`, `/sc:sweep`, "
             "`/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers"
         ],
     ),
@@ -986,6 +986,7 @@ NEVER_AS_WORKER = (
     "/sc:help",
     "/sc:issue",
     "/sc:pm",
+    "/sc:release-prep",
     "/sc:swarm-wizard",
     "/sc:pr-submit",
     "/sc:sweep",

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
