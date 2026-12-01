871ad62512bb9c190411f90eb5ee9a3bd1430faf

Review one task for spec compliance.

Task brief: ## Task 1: Replace the immediate index-lock block in WC-9 with a bounded wait

In `src/superclaude/core/WORKER-CONTRACT.md`, WC-9 (the bullet list starting at the line `- **WC-9. No outward action from a worker; local commits only by grant.**`), the last sentence of the last sub-bullet reads `A worker that finds `index.lock` in its worktree reports `blocked` with the path.` Remove that sentence from the sub-bullet about `/sc:implement`'s private-index snapshots and add one new sub-bullet directly before that sub-bullet, still inside WC-9, so the private-index sub-bullet stays the last sub-bullet of WC-9, that states these requirements in plain words:

- A worker that finds `index.lock` in its worktree does not report `blocked` at once. It waits 1, then 2, then 3, then 4 seconds (about 10 seconds in all), checks again after each wait and carries on as soon as the lock is gone.
- If the lock is still there after the fourth wait, the worker reports `blocked` with the lock's actual path (the path git itself reports for that worktree; a linked worktree keeps its index outside a literal `.git/` folder) and its age taken from the file's modification time. The age is a hint and not proof that a writer crashed.
- The worker never deletes, moves or edits the lock. The wait is not raised for long hooks, and no environment change is added to Orca calls.

Leave the line carrying the heading phrase `No outward action from a worker; local commits only by grant` intact, because the contract test looks for `WC-9` on that same line.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains, inside WC-9, the exact phrases `waits 1, then 2, then 3, then 4 seconds`, `about 10 seconds`, `actual path`, `age from its modification time`, `never deletes, moves or edits the lock`, `checks again after each wait`, `as soon as the lock is gone`, `not raised for long hooks` and `no environment change is added to Orca calls`, and no longer contains the sentence `reports `blocked` with the path.`
- WC-9's existing sub-bullets on the local-commit grant, `git add` and `--no-verify` are unchanged, the private-index sub-bullet loses only its last sentence (the old `index.lock` sentence) and stays the last sub-bullet of WC-9, and the WC-5 line that maps `blocked` to `--outcome failed` is unchanged.
- `uv run pytest tests/skills/test_worker_contract.py` still passes after this task alone.

AC ids, in the order of the Acceptance criteria bullets: T1.AC1, T1.AC2, T1.AC3
Global constraints: 
- Change only the three files named in the tasks. `src/superclaude/core/HOW-WE-WORK.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` never mention `index.lock`, so leave them alone.
- `src/superclaude/core/WORKER-CONTRACT.md` has no copy under `plugins/` or `.claude/`; it is the only place to edit the rule. Do not touch `src/superclaude/skills/sc-git-protocol/` (its lock refusal stays as it is) and add no lock manager, helper retry or Orca patch.
- Keep every existing WC-9 git-write restriction and the WC-5 mapping of a blocked worker to a failed outcome unchanged.
- Do not lengthen the bound for long hooks and do not add environment changes to Orca calls.
Start sha: 871ad62512bb9c190411f90eb5ee9a3bd1430faf
Diff against the start snapshot: diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index ef8cbb1d1..f134c8d7e 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -43,7 +43,8 @@ These rules bind a command run with `--unattended`. Without the flag a command b
   - The only git write a brief may authorize is the worker session's end-of-Task local commit, made only when (1) the brief quotes, word for word, the user's instruction naming a local commit for that Task, (2) the worker runs alone in its own child worktree created by Orca (WC-11), and (3) the command has exited with `worker_status: succeeded`. Per-task commits inside `/sc:implement` (K3) are not part of this grant: they are delivered as `/sc:implement --commit-tasks`, typed by the person in an ordinary attended session, and they fall only at the commit positions Q8a, R0 and L0, between a task's `complete` line and the next task's start, and never while a member of a parallel batch lacks `complete`. `--commit-tasks` is refused under `--unattended` (`E-COMMIT-PRECONDITION reason=unattended`), and the pins it adds under `refs/superclaude/implement/` stay within the refs the last bullet of this rule allows.
   - The worker then reads coordinator follow-ups, refuses on a detached HEAD, the default branch or any path outside its report directory, `report_path`, `artifacts` and `.dev/tasks`, stages with `git add -- <paths>` plus `.dev/tasks`, commits with `git commit --only -- <paths>` and never `--no-verify`, never pushes, and gives the commit ID in its `worker_done` body; a refused or failed commit is reported as WC-5 states. A command's own commit step stays off under `--unattended`.
   - Outside that grant a worker never runs `git add` (including `git add .dev/tasks`), never commits, never moves HEAD and never touches a remote: the coordinator stages `.dev/tasks` (section 4). The skills that stage it themselves (`~/.claude/skills/sc-implement-protocol/refs/managed-workspace.md`, `~/.claude/skills/sc-implement-protocol/refs/ledger.md`, `~/.claude/skills/sc-workflow-protocol/SKILL.md`) defer that staging under `--unattended`.
-  - `/sc:implement`'s private-index snapshots, its `refs/superclaude/implement/` refs and its revert stay allowed. A worker that finds `index.lock` in its worktree reports `blocked` with the path.
+  - A worker that finds `index.lock` in its worktree does not report `blocked` at once. It waits 1, then 2, then 3, then 4 seconds (about 10 seconds in all), checks again after each wait and carries on as soon as the lock is gone. If the lock is still there after the fourth wait, the worker reports `blocked` with the lock's actual path (the path git itself reports for that worktree; a linked worktree keeps its index outside a literal `.git/` folder) and its age from its modification time; the age is a hint and not proof that a writer crashed. The worker never deletes, moves or edits the lock. The wait is not raised for long hooks, and no environment change is added to Orca calls.
+  - `/sc:implement`'s private-index snapshots, its `refs/superclaude/implement/` refs and its revert stay allowed.
 - **WC-10. Liveness during long waits.** The worker sends heartbeats at the cadence its preamble sets. A command step that blocks a single Bash call for longer than 4 minutes (a poll wait, a long eval) must be split into waits of at most 4 minutes so the session can heartbeat between them. A command's own Agent-tool fan-out (kept unchanged by WC-7) can hold the session longer than the cadence with no way to heartbeat; that gap is accepted, not required away, because commands may not call Orca and the subagents may not send lifecycle messages (WC-7). The coordinator therefore treats a missing heartbeat as absence, never as death: it never stops, retries or releases a worker because a heartbeat is late, and it stops, retries or releases only on Orca's stall proofs or the person's recorded stop under WC-6. Absence past the deadline in "Liveness supervision" (section 4) authorizes only read-only probes, a typed nudge and a direct question to the worker, in that order. A worker that announced a long step with `expect_silence_min` gets no nudge or typed text before that window ends; read-only probes still run.
 - **WC-11. Parallel-safe writes.** Two workers in one worktree must never write the same file. Default output paths carry a timestamp or the slug the coordinator passes, and the coordinator gives every Task its own report directory; single-owner shared files (for example memory keys overwritten whole) are not written in unattended mode. Workers share the feature worktree only when they write nothing but their own report directory, which goes under `.dev/`. A worker gets its own child worktree (section 4) when its brief grants local commits; when it runs `/sc:implement` and any other writer (another worker, the coordinator, the person, a taken-over terminal or a hook) may write outside `.dev/` in the same worktree during the run; when it is a parallel experiment to compare or discard; or when its command writes the user index. The coordinator's liveness `stat` reads only the worker's own contract path and report directory.
 
--- new file: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-085242/artifacts/t1-test.log ---
Using CPython 3.11.15
Creating virtual environment at: .venv
   Building superclaude @ file:///home/coder/workspaces/worktrees/IronClaude/issue-446
      Built superclaude @ file:///home/coder/workspaces/worktrees/IronClaude/issue-446
Installed 27 packages in 40ms
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.1.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-446
configfile: pyproject.toml
plugins: anyio-4.16.0, superclaude-6.1.0
collected 827 items

tests/skills/test_worker_contract.py ................................... [  4%]
........................................................................ [ 12%]
........................................................................ [ 21%]
........................................................................ [ 30%]
........................................................................ [ 39%]
........................................................................ [ 47%]
........................................................................ [ 56%]
........................................................................ [ 65%]
........................................................................ [ 73%]
........................................................................ [ 82%]
........................................................................ [ 91%]
........................................................................ [100%]

============================= 827 passed in 1.75s ==============================
rc=0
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
