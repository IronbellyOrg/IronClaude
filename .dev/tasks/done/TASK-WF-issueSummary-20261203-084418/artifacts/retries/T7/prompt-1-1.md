7fcf65bb9fd7caec7efa70b190854ec827ff8f1d
Review one task for spec compliance.

Task brief: 
T7 (source plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-084418/TASK-WF-issueSummary-20261203-084418.md)
Task 7: Put /sc:coordinator on the never-as-worker list

Depends on: Task 4

Edit the never-as-worker sentence in `src/superclaude/core/WORKER-CONTRACT.md` (the line that begins `- **Never-as-worker list**`) to add `/sc:coordinator` in alphabetical position after `/sc:closeout`, and edit `tests/skills/test_worker_contract.py`: add `"/sc:coordinator"` to the `NEVER_AS_WORKER` tuple and to the quoted list in the text-check string near the `"never-as-worker"` entry, so `test_never_as_worker_list_names_every_listed_command` and `test_never_as_worker_check_fails_when_command_removed` cover it. Callers to keep working: `_check_never_as_worker` and the parametrized removal test.

Acceptance criteria:
T7.AC1: `uv run pytest tests/skills/test_worker_contract.py -v` passes with the new command in the tuple.
T7.AC2: Removing `/sc:coordinator` from the real contract sentence makes `test_never_as_worker_list_names_every_listed_command` fail; the parametrized removal test passes for it by catching the rejection (M2).
Global constraints: 
- Edit only under `src/superclaude/` and `tests/`, then run `make sync-dev`; never stage anything under `.claude/` (the project rule in CLAUDE.md). Skill and command text uses installed paths only (`~/.claude/skills/sc-coordinator-protocol/...`, with the project `.claude/skills/...` copy named second); no `src/superclaude/` path appears in them.
- This item is the skeleton. Wave bodies belong to later items: wave 0 (load Orca's orchestration guide) to issue 785, the per-step verb column to issue 787, the blocks inside `SKILL.md` to issues 783 and 784, ref text to issues 786, 788 to 795 and 799 to 801. Each ref therefore holds only its heading, a one-line purpose, its commands, its template, its ending check and a line naming the owning issue, and is declared as scaffolding in its own text. No ref may carry a rule copied from the removed design text.
- Wave rules the skeleton must not contradict (SPEC FR-01, SEC-01, FR-35, OD-7, SEC-11): an assignment is not the trigger, no standing merge or close, a hand-back needs re-approval, no interrupt, no tag or publish. Wave names are labels taken from the plan flow in SPEC lines 140 to 158 and the S04 rows; later items may rename them with the table test still passing.
- Activation lives in the command file, not in `SKILL.md` (the issue's premise was wrong: no `SKILL.md` has an Activation heading, 25 command files do). The "Activation section" requirement is met by `commands/coordinator.md`, and the glossary line of decision D08 stays with that command.
- The command takes no flags in this item. The flags of SPEC FR-24 (`--wake`, `--hourly`, `--resume`, `--take`, `--sub`) arrive with their own items.
- The runtime kill-and-restart test of stub-first files (S04-F10 done-when, SPEC S15a) needs a running coordinator and is out of scope; this item makes the templates stub-first and tests that statically.
Start sha: 7fcf65bb9fd7caec7efa70b190854ec827ff8f1d
Diff against the start snapshot: 
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index a1446d991..8d2b27bfc 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -21,7 +21,7 @@ The dispatch preamble that Orca gives each worker is the authority for Orca verb
 
   A command invoked by another command, through the Skill tool or the Agent tool, is never checked; the nested propagation rule governs it. The guard checks once, before the first run: a WC-3 re-invocation keeps every token of the brief's `Command:` line, `--unattended` included, and only adds the answer. A refusal is report-only: the worker never installs or refreshes a command copy and never rewrites its own brief; the coordinator repairs the cause and creates a new Task (WC-6).
 - **Governed work agent**: an agent the coordinator started with `worker-start` in an issue worktree, with a launch-level nonce from `pending` and a `launch` brief row, as the Handoff duty (section 4) describes. It runs the chain of its rendered launch prompt. The brief has no `Command:` lines, so the brief guard has nothing to check. The commands inside the launch prompt are not forced to carry `--unattended`; this contract states that openly and does not claim otherwise. It asks only through the preamble's `ask`, ends with `worker_done` carrying `--report-path .dev/issues/<N>/result.md`, and keeps every outward action off (WC-9). Other mentions of a governed work agent in this contract refer to this definition.
-- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard.
+- **Never-as-worker list**: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers. These are never dispatched as workers and get no `--unattended` mode. The list changes only when the coordinator-only command set or D3 changes, never per phase. If D3 adds a worker route for pr-submit, D3 also states how that route passes the brief guard.
 - **Nested propagation rule**: under `--unattended`, a command that invokes another `/sc:` command or protocol skill, through the Skill tool or the Agent tool, passes `--unattended` when the invoked command accepts it at this phase, together with its own report directory `<caller report-dir>/nested/<command>-<n>/` (WC-4, WC-11). The caller lists the nested contract in its `artifacts`; only the top-level contract drives WC-5. When the invoked command does not accept the flag yet, that step must be gate-free, or the caller skips it under `--unattended` and records the skip in its contract. Each command's `## Unattended mode` section names its nested invocations.
   Reading a nested result: when the nested worker contract says `blocked`, the caller stops at that step and writes its own contract with `worker_status: blocked`, `blocked_question` set to the nested question prefixed with the nested command's name, and the nested contract in `artifacts`; when it says `failed`, or no nested contract exists, the caller takes its own documented failure path for that step (fallback, skip and record, or stop), and if that ends the run it writes `worker_status: failed` with the nested command and its reason in `reason`; `succeeded` and `partial` count as the step completing.
 
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index b8b60ddf9..befc896e3 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -86,7 +86,7 @@ RULE_PHRASES = {
     "never-as-worker": (
         "**Never-as-worker list**",
         [
-            "`/sc:agent`, `/sc:closeout`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, "
+            "`/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:sweep`, "
             "`/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers"
         ],
     ),
@@ -895,6 +895,7 @@ GUARD_LINE = (
 NEVER_AS_WORKER = (
     "/sc:agent",
     "/sc:closeout",
+    "/sc:coordinator",
     "/sc:git",
     "/sc:help",
     "/sc:issue",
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
