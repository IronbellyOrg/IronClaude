04f3eaff65ee1377050d20abfe077ee99c5a1ea7
Review one task for spec compliance.

Task brief: ## Task 2: Read the Runs that matter first and keep time for the transcripts

Depends on: Task 1

In `src/superclaude/cli/sweep/commands.py` (`_build_context`), keep every in-scope Run whose objective starts with `COORD-` even when the cutoff would leave it out (R2:R4), and order the ledger Runs: the coordinator Run first (objective `COORD-<main checkout folder name>`, matched so that a longer name does not count), then entries with `live_workers`, then by `last_active_at` newest first, an entry without one counting as newest. In `src/superclaude/cli/sweep/probes.py`, start the `worker-show` calls of running workers (as Task 1 defines them, R2:B4) first (the returned row order does not change), and give `Budget` a `reserve_s` (default 0, the sweep command uses 25) below which no further `worker-show` of a worker that is not running is started, so the transcript and worktree reads keep time. Below it the command also starts no further `worker-list` or `task-list` call for a ledger Run that is not the coordinator Run and has no `live_workers` (`_build_context` passes the exempt Run ids on `SweepContext`, in a field with a default); a Run not yet tied to the project stays unnamed (R2:P2). A call the reserve skips gets an `unscanned` row with the reason from `budget.budget_reason()` (R2:R1).

T2.AC1: A test in `tests/sweep/` builds a ledger with 15 Runs dated 10 days ago, the coordinator Run and one old Run with a running worker, with a fake clock on which each Orca call and each git call (R2:P2) costs time: the sweep stays inside the `Budget` total, the coordinator Run is read first, the transcripts are read and the running worker is listed. A second case with 15 recent Runs shows the transcripts are still read because of the reserve. It fails before the change. Skipped calls show as `unscanned` with the budget reason (R2:R1), and a `COORD-` Run under another name is still kept (R2:R4).
T2.AC2: A `Budget` built without `reserve_s` behaves as before; `--run`, a bound Run and the engine module (`src/superclaude/cli/sweep/module.py`) keep working; `tests/sweep/test_ledger_input.py` passes.
T2.AC3: Start state: none, launch path unchanged: src/superclaude/cli/sweep/commands.py:558
Global constraints: ## Constraints

- Do item 7 (Tasks 1 and 2) first. It must be merged before the next release.
- Add no new sweep class.
- A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies.
- Run only the affected test files while building; run the full suite once, right before the commit.
- No paid or live model tests. Do not run `superclaude install` and copy nothing into `~/.claude`.
- Edit under `src/` only, never `.claude/`.
Start sha: 04f3eaff65ee1377050d20abfe077ee99c5a1ea7
Diff against the start snapshot: the full diff is in the file /tmp/impl-1699/T2.diff (712 lines); read all of it. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1699.
Codegraph context
index_state: fresh; checked_at: 2026-12-24T20:30:16Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1699; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1699
call codegraph only when index_state: fresh, never to widen scope
Q2b found no dependent outside the diff that the change breaks.
Delta diff from the previous reviewed tree (empty on the first review): the delta diff is in the file /tmp/impl-1699/T2.delta1.diff; read all of it.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:2336 anchor="Below it the command also starts no further `worker-list` or `task-list` call for a ledger Run that is not the coordinator Run and has no `live_workers`" chk=n,y,n,y family=reserve-recheck fix=check `held()` again before the second `task-list` call and, if true, add an `unscanned` row with the budget reason first=A1 origin=new: The reserve is checked once, before the ready-only `task-list`. If that first call takes the time left below 25 s, the full `task-list` still starts for a Run that should be skipped.
F1.2 sev=blocking trigger=B1 ac=T2.AC1 at=src/superclaude/cli/sweep/probes.py:2277 anchor="Skipped calls show as `unscanned` with the budget reason (R2:R1)" chk=y,y,n,n family=silent-skip fix=when the reserve stops a later worker page and the Run is not yet tied to the project, add the one unnamed `orca worker-list (ledger Run)` row with the budget reason and set `state.truncated` first=A1 origin=new: A ledger Run whose first worker page holds only workers outside the project: the reserve stops page 2, the skip row goes into a temporary list, and that list is thrown away. The report shows no skip and is not marked cut off.
F1.1 resolved
F1.2 resolved
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/probes.py:2278 anchor=src/superclaude/cli/sweep/probes.py:2261 chk=n,y,n,n family=comment-accuracy fix=reword the comment to "a call of this Run was stopped by the time budget" first=A2 origin=fix-induced: The comment says "a later page was skipped", but the condition is also true when the first `worker-list` call gets no time because the whole budget is spent. This can only happen to a Run the reserve never holds back that is not tied to the project. The report then carries two rows named `orca worker-list (ledger Run)`, one saying "orca unavailable" and one giving the time budget. It is a small wording fault in a rare case.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/sweep/probes.py:2228, src/superclaude/cli/sweep/probes.py:2243, src/superclaude/cli/sweep/probes.py:2254, src/superclaude/cli/sweep/probes.py:2279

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
