# Remediation: Troubleshoot Report, Orca reports live worker agents as exited (issue 1620)

Goal: Apply the fix described in /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/REPORT.md (the merged fix in /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/merged-fix.md holds the exact wording of every edit and is part of this source).

## Summary

Orca declared 43 Dispatches "The worker's agent exited" and closed them as failed; 38 of those agents kept writing to their session transcript afterwards, so the verdict is false in at least 38 of 43 cases. The repository side defect is established: the worker contract lets a coordinator settle, restart or replace a worker on Orca's exited verdict alone (WC-6 line 92, S8 line 180, L4 lines 213 and 216), and a worker whose Dispatch was closed has no allowed way to deliver its report. Which check inside Orca produces the false verdict is UNDETERMINED among three candidates and is not part of this fix. The fix is additive contract text (an exit check and a recovery notice), a display only sweep note, docs and tests, and a separate upstream report draft that is already written and is not sent.

## Files

- src/superclaude/core/WORKER-CONTRACT.md: a new WC-6 bullet "The exit check (issue 1620)" with three live signs (a screen read shows the agent interface; a read-only process listing of the worker's own session found through its ccsession tab record; an assistant record of the worker's own session more than 60 seconds newer than the Dispatch close time, both in UTC), one live sign in one read contradicts the exit, confirming takes two reads at least 5 minutes apart showing none, unreadable or disagreeing sources give unknown, contradicted or unknown means a live attempt (line 94 applies, no replacement, one L5 report); the S8 row (line 180) reworded to run the exit check first; one sentence in the paragraph after the ladder (not between the table rows) saying that exited counts as Orca's positive proof only after the exit check confirmed it, naming WC-6, S3, S6, L4 and that paragraph, that the process listing is an L1 read of the worker's own session only, and that the exit escalation's "Start it again" is a suggestion; a coordinator per-type bullet for a status whose subject and first body line start `[REPORT-REFUSED]` (a recovery notice, never a completion, handled before S9, the coordinator verifies the Dispatch is closed, runs the exit check, reads the report path 80 lines at a time and shows the person at L5; it arrives as an inbox row through the change watcher and is handled at the next check; no wake route is relied on); a new WC-22 for the worker (after a refused worker_done or ask with dispatch_inactive, send one status without --to, --run, --task-id or --dispatch-id carrying the marker in subject and first body line and the report path, then end the turn; a named exception to WC-14's turn rule and a pointer to the report file, not the closing report; a refused ask is handled as a session with no live Dispatch through the DECISION NEEDED marker; do not repeat the marker sentence that must occur exactly once in the contract). No pinned line is edited: WC-6 first sentence and line 92 phrase, line 94, L4 line 213, line 216 phrases, WC-5, WC-14, the wait line, the ASK-RELAY and SWEEP-CHANGE clauses of line 145, the S9 row prefix.
- docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md: the items that call exited durable proof of stop or release (around lines 948 and 950), line 905, the late worker_done rejection row (around line 1715) and the glossary entry (around line 2249); read each line before editing, line numbers come from a draft line map.
- src/superclaude/cli/sweep/classify.py: a display only note NOTE_EXITED_CONTRADICTED with the text "exit contradicted: transcript has records after the Dispatch closed" (it must not start with any UNREAD_NOTES string), EXIT_CONTRADICTION_MARGIN of 60 seconds with a `shortcut:` comment, a function _exit_contradicted(row, ctx) true only when the verdict is exited, dispatch_ended is set, the transcript is readable, last_activity is set and ctx.now >= last_activity > dispatch_ended + margin; the note is appended in classify() beside _exit_proof(row)[1] (line 525) and _rule_orca_exit_proof returns None when contradicted; the row keeps N_EXITED and the fallback class; the code comment records that last_activity counts every timestamped record (queue-operation, user and system included) while the contract's sign counts assistant records only.
- tests/skills/test_worker_contract.py: a new pin group for the added sentences (no existing entry edited).
- tests/sweep/test_classify.py and tests/coord_watch/test_observation.py: tests for the note (literal text and not an unread note prefix; a later record gives the note and keeps N_EXITED and the fallback class; margin bounds; a genuine exit gets no note; no contradiction without evidence; rule 2 declines STALLED with later records; an ended turn with no later record stays unconfirmed; the note survives the forced could-not-determine; an old session is flagged; a replacement session does not contradict; the note changes nothing but notes; a queue-operation only later record gives the note; coord_watch: it is not an unread note and gaining it alone is not a change). At least one test goes through classify_all with a negative witness (the runtime replay that closes the pipeline hardening check HC1).
- tests/sweep/test_inbox_source.py: inbox_source.parse keeps a status whose subject starts `[REPORT-REFUSED]`.

## Acceptance

- tests/skills/test_worker_contract.py passes with the new pin group and no existing pin edited.
- tests/sweep/test_classify.py lines 788 to 855 and tests/coord_watch/test_observation.py lines 301 to 405 pass unchanged.
- tests/issue_pipeline/test_brief.py passes unchanged (the worker brief is not changed).
- All of tests/sweep, tests/coord_watch and tests/skills pass.
- The change is limited to the files listed under Files plus the plan package, and stays inside the files the issue allows.
- No new lint or type errors are introduced (make lint) and make verify-sync passes after make sync-dev.
- The final review of the plan performs the off path review required by the pipeline hardening check HC5.

## References

- REPORT.md: /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/REPORT.md
- Merged fix: /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/merged-fix.md
- Self review: /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/self-review.md
- Audit log: /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/audit.log
- Hypothesis card (chosen): /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/tier2-system-architect-hypothesis.md
- Impact report: /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/troubleshoot/bug-orca-reports-live-worker-agents-20261222160825/impact/impact.md
- Upstream report draft (not sent): /home/coder/workspaces/worktrees/IronClaude/issue-1620/.dev/issues/1620/upstream-orca-report-draft.md

## Pipeline Hardening

pipeline_hardening_verdict: blocked
waiver_status: none
(Downstream stages must not re-green a blocked/advisory closure — spec §5.4 L411.)

## Revision 1

- Replaces package: TASK-WF-remediationSourc-20261222-173103 (archived under .dev/tasks/archive/TASK-WF-remediationSourc-20261222-173103/)
- Review report: .dev/reflect/pre-remediationSourc-20261222173403/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
