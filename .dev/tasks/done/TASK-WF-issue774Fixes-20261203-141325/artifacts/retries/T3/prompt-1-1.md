14d8ee5dea02e3d087482080a4cdf0bccab3364b
Review one task for spec compliance.

Task brief:
## Task 3: Align HOW-WE-WORK.md, its plugin copy and the CLAUDE.md level table

Depends on: Task 2

Edit `src/superclaude/core/HOW-WE-WORK.md` lines 371, 374 and 377: keep the already correct origin wording at line 371, and qualify the outward-action and never-worker summaries (line 377 and any twin in the never-worker bullet) with the Full Submit exception and the person's go, using the same wording as Task 2. Copy the result byte-for-byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`. Update the level-table copy in `src/superclaude/core/CLAUDE.md` only if the shared table text changed; do not alter other tables there. Then run `make sync-dev`.

Acceptance criteria:
T3.AC1: `cmp src/superclaude/core/HOW-WE-WORK.md plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` reports no difference, and `uv run pytest tests/commands/test_routing_plugin_parity.py -q` passes.
T3.AC2: `make verify-sync` passes and `git status --short` shows no path under `.claude/` staged.
T3.AC3: The tests that pin HOW-WE-WORK.md and the CLAUDE.md level table (under `tests/`, found with `grep -rl HOW-WE-WORK tests`) pass.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 14d8ee5dea02e3d087482080a4cdf0bccab3364b
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 2fbe687b6..9d65aee33 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -371,10 +371,10 @@ Orca can run IronClaude commands as workers. The rules live in `~/.claude/WORKER
 - **The coordinator is an Orca session, whether a person opened it or a script started it.** It plans the work, creates one Orca Task per unit of work, starts one worker per Task and reads each worker's report. It is never a session that Orca itself started as a worker.
 - **Each worker runs one IronClaude command.** The coordinator writes each Task's brief from the brief template in `~/.claude/WORKER-CONTRACT.md`, with the guard line first and the command on its own `Command:` line. The command runs at the top level of the worker session, never inside a subagent, and commands themselves never call Orca.
 - **`--unattended` is the default on a worker's `Command:` line.** Put `--unattended` and exactly one report directory on every `Command:` line, for each step and never for the whole session, unless the two-copy test in `~/.claude/WORKER-CONTRACT.md` ("Before the first task-create for a command") fails for that command. The default set is the 15 phase 1 commands until a phase 2 live check passes. The flag changes what a command does: cleanup skips approval-required items, a failing test suite still ends `succeeded`, research is forced to planning, workflow skips `--handoff implement`, and nothing is pushed or opened as a PR. Start each command through its Skill call. A person-in-the-loop run is not a worker.
-- **Some commands are never workers.** `/sc:pr-submit` and the other commands on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md` stay with the coordinator or the person.
+- **Some commands are never workers.** `/sc:pr-submit` and the other commands on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md` stay with the coordinator or the person, except that the governed Full Submit agent (A5 in `~/.claude/WORKER-CONTRACT.md`) runs `/sc:pr-submit --monitor 3` for its own feature branch when its launch prompt names it.
 - **The coordinator runs `/sc:sweep` on every wake, at most once every 5 minutes, beside "The sweep."** WC-16 in `~/.claude/WORKER-CONTRACT.md` has the coordinator run `/sc:sweep` in that same pass and read its report before it acts. `/sc:sweep` adds to that sweep and does not replace it. It is read-only and is itself never a worker.
 - **Orca creates the worktrees.** Feature and child worktrees are created by Orca at its default paths, not with raw `git worktree add` and not under `.dev/worktrees/`.
-- **Outward actions stay with the coordinator.** Every push, PR, merge, comment, install and paid run is done by the coordinator, on `IronbellyOrg/IronClaude` only, never on the SuperClaude upstream. PRs go through `/sc:pr-submit --monitor 3` as section 4 says.
+- **Outward actions stay with the coordinator.** Every push, PR, merge, comment, install and paid run is done by the coordinator, on `IronbellyOrg/IronClaude` only, never on the SuperClaude upstream. The one exception is the governed Full Submit agent's own scoped commit, push and pull request (A5 in `~/.claude/WORKER-CONTRACT.md`; never a merge): the coordinator cannot reuse that go for its own push or merge, which still need the person's go. PRs go through `/sc:pr-submit --monitor 3` as section 4 says.
 - **A coordinator reads only its own project's sessions.** WC-19 in `~/.claude/WORKER-CONTRACT.md` has the full rule. Orca's inbox, terminal, worktree and prompt-wait listings cover every project on the host, so the coordinator filters first. In short:
   - Messages: a coordinator MUST keep only inbox messages whose `run_id` equals the Run it is bound to, and run `worker-list` with `--run <that Run>`.
   - Terminals, worktrees and prompt-wait rows: a coordinator MUST keep only rows under its project's own worktree folder; the repo id is a second check only, and a row whose project cannot be established MUST be treated as foreign.
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 2fbe687b6..9d65aee33 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -371,10 +371,10 @@ Orca can run IronClaude commands as workers. The rules live in `~/.claude/WORKER
 - **The coordinator is an Orca session, whether a person opened it or a script started it.** It plans the work, creates one Orca Task per unit of work, starts one worker per Task and reads each worker's report. It is never a session that Orca itself started as a worker.
 - **Each worker runs one IronClaude command.** The coordinator writes each Task's brief from the brief template in `~/.claude/WORKER-CONTRACT.md`, with the guard line first and the command on its own `Command:` line. The command runs at the top level of the worker session, never inside a subagent, and commands themselves never call Orca.
 - **`--unattended` is the default on a worker's `Command:` line.** Put `--unattended` and exactly one report directory on every `Command:` line, for each step and never for the whole session, unless the two-copy test in `~/.claude/WORKER-CONTRACT.md` ("Before the first task-create for a command") fails for that command. The default set is the 15 phase 1 commands until a phase 2 live check passes. The flag changes what a command does: cleanup skips approval-required items, a failing test suite still ends `succeeded`, research is forced to planning, workflow skips `--handoff implement`, and nothing is pushed or opened as a PR. Start each command through its Skill call. A person-in-the-loop run is not a worker.
-- **Some commands are never workers.** `/sc:pr-submit` and the other commands on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md` stay with the coordinator or the person.
+- **Some commands are never workers.** `/sc:pr-submit` and the other commands on the never-as-worker list in `~/.claude/WORKER-CONTRACT.md` stay with the coordinator or the person, except that the governed Full Submit agent (A5 in `~/.claude/WORKER-CONTRACT.md`) runs `/sc:pr-submit --monitor 3` for its own feature branch when its launch prompt names it.
 - **The coordinator runs `/sc:sweep` on every wake, at most once every 5 minutes, beside "The sweep."** WC-16 in `~/.claude/WORKER-CONTRACT.md` has the coordinator run `/sc:sweep` in that same pass and read its report before it acts. `/sc:sweep` adds to that sweep and does not replace it. It is read-only and is itself never a worker.
 - **Orca creates the worktrees.** Feature and child worktrees are created by Orca at its default paths, not with raw `git worktree add` and not under `.dev/worktrees/`.
-- **Outward actions stay with the coordinator.** Every push, PR, merge, comment, install and paid run is done by the coordinator, on `IronbellyOrg/IronClaude` only, never on the SuperClaude upstream. PRs go through `/sc:pr-submit --monitor 3` as section 4 says.
+- **Outward actions stay with the coordinator.** Every push, PR, merge, comment, install and paid run is done by the coordinator, on `IronbellyOrg/IronClaude` only, never on the SuperClaude upstream. The one exception is the governed Full Submit agent's own scoped commit, push and pull request (A5 in `~/.claude/WORKER-CONTRACT.md`; never a merge): the coordinator cannot reuse that go for its own push or merge, which still need the person's go. PRs go through `/sc:pr-submit --monitor 3` as section 4 says.
 - **A coordinator reads only its own project's sessions.** WC-19 in `~/.claude/WORKER-CONTRACT.md` has the full rule. Orca's inbox, terminal, worktree and prompt-wait listings cover every project on the host, so the coordinator filters first. In short:
   - Messages: a coordinator MUST keep only inbox messages whose `run_id` equals the Run it is bound to, and run `worker-list` with `--run <that Run>`.
   - Terminals, worktrees and prompt-wait rows: a coordinator MUST keep only rows under its project's own worktree folder; the repo id is a second check only, and a row whose project cannot be established MUST be treated as foreign.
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
