78f22fd1e98ca71ee5c4585185da3d2fb90eabde
Review one task for spec compliance.

Task brief: ## Task 4: Record from the session log that a turn ended with nothing pending

In `src/superclaude/cli/sweep/probes.py` (`_tail_from_bytes`, `_transcript`), set a new `TranscriptTail.turn_ended_ts` (`src/superclaude/cli/sweep/models.py`) to the time of the last assistant record only when all of this holds:

- the last non-sidechain `user` or `assistant` record is an assistant record with `stop_reason` `end_turn`;
- no later `turn_duration` record has `pendingBackgroundAgentCount` above 0;
- every job that was started has ended. Started: a tool result with `backgroundTaskId`; with status `async_launched` or `teammate_spawned`; with `resumedAgentId`; any `Monitor` task. Ended: a task notification that carries a `status`, or the monitor-expired notice, read from a `user` record, a `queue-operation` record or a `queued_command` attachment; or a `TaskStop` call whose result is a success or an error saying the task is not running (R2:Q2). A resume makes the id pending again;
- the log holds no `ScheduleWakeup` or `CronCreate` call, no `scheduled_task_fire` record and no shell call that runs `worker-start`.

When the read was cut and the rest qualifies and the turn ended less than 45 minutes ago, read the skipped part line by line for the same start and end markers, and for the wakeup, cron, fired scheduled task and `worker-start` records of the last bullet (R2:P1); if the time budget ends first or the file cannot be read, the value is None. A `shortcut:` comment names the limit that a team-member helper sends no end notice, so such a session is never shown early.

T4.AC1: Tests in `tests/sweep/` cover: an ended turn; a turn in a tool call; a later user record; a pending and then finished shell job; a pending background agent; a resumed agent; a persistent and a non-persistent monitor, with an ordinary monitor event not ending it; a stopped job; each of the three notification record forms; a scheduled wakeup; a fired scheduled task; a `worker-start` call; a positive `pendingBackgroundAgentCount`; a job started before the cut of a cut read; a rejected `TaskStop` (R2:Q2); a cron and a `worker-start` before the cut (R2:P1).
T4.AC2: Existing `TranscriptTail` users keep working (the field has a default).
T4.AC3: Start state: none, launch path unchanged: src/superclaude/cli/sweep/probes.py:1079
Global constraints: ## Constraints

- Do item 7 (Tasks 1 and 2) first. It must be merged before the next release.
- Add no new sweep class.
- A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies.
- Run only the affected test files while building; run the full suite once, right before the commit.
- No paid or live model tests. Do not run `superclaude install` and copy nothing into `~/.claude`.
- Edit under `src/` only, never `.claude/`.
Start sha: 78f22fd1e98ca71ee5c4585185da3d2fb90eabde
Diff against the start snapshot: the full diff is in the file /tmp/impl-1699/T4.diff (660 lines); read all of it. Repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1699.
Codegraph context
index_state: fresh; checked_at: 2026-12-24T20:30:16Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1699; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1699
call codegraph only when index_state: fresh, never to widen scope
Q2b found no dependent outside the diff that the change breaks.
Delta diff from the previous reviewed tree (empty on the first review): the delta diff is in the file /tmp/impl-1699/T4.delta1.diff; read all of it.
Earlier blocking findings of this start (empty on the first review): F4.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:1201 anchor="A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies." chk=n,n,n,y family=helper-started-job fix=leave the value empty when the session's helper-log folder names a helper that the main log neither started nor has an end notice for (file names only) covers="A worker that waits for its own background jobs or helpers is never shown as waiting" first=A1 origin=new: A helper started by another helper has no start record in the main log, but it still reports back to the main session. In real logs the new code marks such a turn as ended while that helper is still running.
F4.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:1176 anchor="A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended." chk=n,n,n,y family=quoted-expiry-words fix=require text.startswith("<event>[Monitor expired after", len(head)) and add a test case covers="never shown as waiting because its turn ended" first=A1 origin=new: An ordinary monitor event whose output quotes the expiry words ends the still-running monitor.
F4.1 resolved
F4.2 resolved
F4.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/sweep/probes.py:1216 anchor="A worker that waits for its own background jobs or helpers is never shown as waiting because its turn ended. When the log cannot show that nothing is pending, today's 45 minute rule applies." chk=n,n,n,y family=helper-started-job fix=when the turn otherwise qualifies, also read the session's helper logs (within the time budget) for background shell and monitor starts, and leave the value empty while any has no end notice; add a test covers="A worker that waits for its own background jobs or helpers is never shown as waiting" first=A2 origin=fix-induced: A background shell command or monitor started by a helper has no start record in the main log, but it still reports back to the main session. The new code marks the turn as ended while such a job has not yet reported.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/sweep/probes.py: _Jobs, _turn_end, _log_records, _turn_end_confirmed, _helper_logs, _transcript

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
