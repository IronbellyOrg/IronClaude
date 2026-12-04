82c1c622cb45e4f151f4773625b895100efe0ce7
Review one task for spec compliance.

Task brief:
## Task 4: Correct the roles and the outward-action row in the orchestrator-mode user guide

Depends on: Task 2

Edit `docs/user-guide/orchestrator-mode.md`: line 11 (table row "You open it" and "outward actions are the coordinator's alone") and line 19 ("a session you opened"). Say the coordinator is opened by a person or started by a script (as WORKER-CONTRACT.md line 77 does), is never a session Orca started as a worker, and that outward actions stay with it except the narrow Full Submit exception, with the person's go still needed for its own push and merge.

Acceptance criteria:
T4.AC1: Lines 11 and 19 no longer say the person always opens the coordinator or that outward actions are the coordinator's alone.
T4.AC2: The wording matches Task 2 and adds no new permission.

Global constraints:

- Documentation and docstring edits, plus the test-file edits that Tasks 15 and 16 name (test-only edits are allowed there). No change to `src/superclaude/cli/issue_watch/cycle.py`, `src/superclaude/cli/issue_watch/launch.py`, `src/superclaude/cli/issue_pipeline/brief.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, cron schedules, fixtures or any other executable behavior.
- Edit `src/superclaude/`, the repo docs and the named test files only. Run `make sync-dev` afterwards and never stage anything under `.claude/`.
- Line numbers in this plan come from the baseline commit 55ee4b49b3ad9f9fe0f9a6f6cbd689503b652ba6. Before the first edit, run `git fetch origin`, then `git diff --stat HEAD origin/integration -- <each file this plan edits>`; if any of them differ, rebase the branch onto origin/integration first and re-read the changed text. Then re-read each line before editing it; if the text moved, find it by its words.
- Owner answers are settled and are applied, not re-asked: a dead worker may be restarted on positive Orca proof; there is no hourly cap; the limit is five restarts per worker, counted across the worker's lineage (the original Task plus every replacement, WORKER-CONTRACT.md line 188); a sleeping worker is not dead; a stalled live worker waits for a person.
- Preserve: the narrow Full Submit exception (WORKER-CONTRACT.md lines 23-24 and 300-301), the default brief line at WORKER-CONTRACT.md line 463 (byte-identical, because a test and `brief.py` pin it), the ack screen check of PR 1131, WC-21 of PR 1134, the separate Status and relaunch rule at WORKER-CONTRACT.md lines 406 and 416 of PR 1130, the hand-back rounds and stops of PR 1133, the shared Full tests at `tests/skills/test_issue_protocol.py:2499-2536`, and the conditional None rules.
- Never give the coordinator a new permission. It still needs the person's go for its own push and merge and cannot borrow the Full Submit go of a launched agent.
- Do not rewrite the runbook sections of `docs/designs/issue-watcher-setup.md` (that is issue 717, item W15) and do not request an Orca restart.

Start sha: 82c1c622cb45e4f151f4773625b895100efe0ce7
Diff against the start snapshot:
Codegraph context: index_state: fresh; checked_at: 2026-12-03T14:18:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-774; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-774. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor (documentation task); the dependents it found are the files of the other tasks of this plan.
diff --git a/docs/user-guide/orchestrator-mode.md b/docs/user-guide/orchestrator-mode.md
index b0a59498a..d8c40e145 100644
--- a/docs/user-guide/orchestrator-mode.md
+++ b/docs/user-guide/orchestrator-mode.md
@@ -8,7 +8,7 @@ This guide covers what each piece does and how to use it. The rules the coordina
 
 | Piece | Who uses it | What it does | Writes anything? |
 |---|---|---|---|
-| Coordinator session | You open it | Plans the work, creates one Orca Task per unit, starts one worker per Task, reads each worker's report, does every push, PR, merge and comment | Yes, outward actions are the coordinator's alone |
+| Coordinator session | A person opens it, or a script starts it | Plans the work, creates one Orca Task per unit, starts one worker per Task, reads each worker's report, does every push, PR, merge and comment | Yes: outward actions are the coordinator's, except the governed Full Submit agent's own scoped commit, push and pull request (never a merge); the coordinator still needs the person's go for its own push or merge |
 | Worker session | Orca starts it for a Task | Runs one IronClaude command and reports with a contract file and a `worker_done` message | Its own report directory, plus any project files its command is allowed to edit (for example `/sc:implement`, or the auto-fix list of `/sc:cleanup`); a local commit only when the brief grants it |
 | `superclaude observe` | You | Read-only dashboard of the workers and the coordinator's questions | Only the record and snapshot files you ask for |
 | `/sc:sweep` (`superclaude sweep run`) | The coordinator or you | One read-only report on a Run, its worktrees and sessions | One dated report file |
@@ -16,14 +16,14 @@ This guide covers what each piece does and how to use it. The rules the coordina
 
 ## Roles in one minute
 
-- **The coordinator is a session you opened.** It is never a session that Orca started as a worker. It creates the Orca Tasks and writes each Task's brief from the template in the worker contract, with a guard line first and the command on its own `Command:` line.
+- **The coordinator is an Orca session that a person opened or a script started.** It is never a session that Orca started as a worker. It creates the Orca Tasks and writes each Task's brief from the template in the worker contract, with a guard line first and the command on its own `Command:` line.
 - **Each worker runs one command**, at the top level of its own session, never inside a subagent. Commands never call Orca themselves: fan-out is the coordinator's job.
 - **Workers run `--unattended`.** The brief gives each command `--unattended` and exactly one report directory. In that mode the command never stops to ask you a question, writes a `return-contract.yaml` on every outcome, and pushes, merges and opens nothing.
 - **Questions go to the coordinator.** A worker that needs a decision sends one message to the coordinator (once per Task). Those messages are what the observer's questions screen lists.
 - **Orca creates the worktrees** at its default location. Do not create them with raw `git worktree add`.
 - **Workers that edit project files need their own worktree.** Report-only workers may share the feature worktree, because they write only under `.dev/`. A worker that runs `/sc:implement` while anything else may write outside `.dev/` in the same worktree, or whose brief grants a local commit, gets its own child worktree (rule WC-11 in the worker contract). The coordinator decides this when it writes the brief.
 - **PRs go through `/sc:pr-submit --monitor 3`**, on `IronbellyOrg/IronClaude` only.
-- Some commands are never workers: `/sc:pr-submit`, `/sc:sweep` and `/sc:closeout` stay with the coordinator or the person.
+- Some commands are never workers: `/sc:pr-submit`, `/sc:sweep` and `/sc:closeout` stay with the coordinator or the person, except that the governed Full Submit agent runs `/sc:pr-submit --monitor 3` for its own feature branch when its launch prompt names it.
 
 ## Watching a run
 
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
