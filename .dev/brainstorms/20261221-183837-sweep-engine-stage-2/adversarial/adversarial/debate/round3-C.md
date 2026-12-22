# Round 3: Final Position of Variant C

## Evidence checked
Two isolated checks of the real source passed, with the send transport replaced and no host changes:

- Both advocates correctly identify the oversized-send path. The [sender, which builds the command arguments](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/send.py#L43-L65), put all changes in one argument and returned uncertainty after an injected launch error.
- The second advocate correctly identifies hidden urgent changes. The [event builder, which prepares the message](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py#L121-L153), retained 101 changes but hid the last, a waiting-on-person change, behind “and 81 more.” A separate case showed one change alone exceeding 200,000 serialized bytes. Fifty changes is not a size limit.

These are function checks, not suite or host acceptance results. Proposed proof names below are checks to add, not claimed existing tests.

## Resolutions and reasons
The first advocate gets the operational minimum right: consistent scope, bounded messages, and a named health reader. The second improves priority, persistent fault counting and safe offline proof. I accept those strengths, with these decisions:

1. **Same scan scope (INV-001): accept the second advocate.** Remove inherited session identity and compare saved row identities with a verified cron-origin scan. Different Run sets are not themselves corruption because Runs legitimately change. Never erase the delivered baseline to hide a mismatch.
2. **Oversized messages (INV-016): amend both.** Bound serialized bytes, not just item count. Keep urgent changes first, count omissions by kind, and retain the complete event on disk under its event identity. Acceptance must not discard the only full record. Test one oversized value as well as thousands of rows, including replacement and retry.
3. **Unavailable added sources (INV-020): accept both.** Each source needs its own initialized marker and completeness result. The first complete read joins silently. Explicit risk: items arriving during that source's initial outage are absorbed without notification. Partial pages must not initialize a source or prove disappearance.
4. **Inbox feedback (INV-021): accept both.** Stable message identities, non-consuming reads and excluding own sends prevent acknowledgement loops. A blocked inbox source is reported as blocked, not complete. No consuming-read workaround is acceptable.
5. **Self-fault notices (INV-022): amend both.** The [first-baseline branch, which exits without saving watcher state](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/pending.py#L451-L472), confirms the second advocate's storage objection. Persist the fault episode and notice before sending, retry its unchanged identity after uncertainty, and end the episode only after recovery. Delivery failure still needs the independent reader.
6. **Unwanted question relay (INV-023): accept the second advocate.** Check the installed selection and record sends, ledger writes and copied sources. Do not delete those records or restart that sender by copying an unsafe runbook command.
7. **Reboot gap (INV-024): accept the stated risk, not a claim of uninterrupted coverage.** The [owner's relayed answers, which fix scope and retirement](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/owner-answers.md#L7-L29), say “Decision 1: yes, everything belongs in this issue”, “D2: Yes, include it, issue 725 on Coder should be done as soon as possible”, and “D3: Yes, retire it”. Those answers stay closed; reported host completion remains unverified. Boot persistence belongs to the other worker.
8. **Seed-fix sufficiency (INV-026): amend the second advocate narrowly.** Preserve the [existing unread safeguards, which reject incomplete and outside-project evidence](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/coord_watch/observation.py#L208-L259). Ended lifecycle alone must not waive unrelated failures. Offline engine replay and a copied cron scan prove fresh seeding without clearing live state; actual cron success proves the launch path separately.
9. **Unread health display (INV-028): amend both.** The [status reader, which defaults to the current folder and enumerates every registered module](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/src/superclaude/cli/engine/cli.py#L148-L183), must be pointed at the deployed root and state home. Check the selected watcher and its dependencies, not the retired sender. Treat failed reads as faults. Startup-only reading still leaves an explicitly accepted gap between sessions.
10. **Startup noise (NR-1): amend both.** The [coordinator's request, which limits useful wakes](/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/brainstorms/20261221-183837-sweep-engine-stage-2/coordinator-notes.md#L9-L15), also covers workers that first appear as working. Keep their ordinary transitions silent until an actionable event, rather than silently adding them and later announcing idle. Use 600 seconds of distinct observation time while unknown, approximately two further scheduled looks. Persist the timer across restarts; an ask or done report bypasses startup suppression even while unread. An unanswered row crossing the boundary wakes once, not every tick. Existing pre-cutover rows retain their rules; first seeding remains silent.

## Final position
I concede priority ordering, offline seed proof and startup health reading. I retain durable-state protection, required inbox observation and derived liveness reporting. Writing that view never advances complete-scan health. I still dispute count-only limits, notices without durable retry identities, broad unread exemptions, wrong-root health reads and delayed startup chatter. I did not inspect the host or run full suites; deployment and reboot coverage remain unproved.

```resolutions
RES | INV-001 | FIX | --root ticks drop ORCA_IDENTITY like workspace ticks; D-1 lists watch.json baseline row ids absent from a cron-origin latest.json and reports a non-empty list, never resetting state. | proof: tests/engine/test_worker.py::test_root_tick_drops_orca_identity plus D-1 record
RES | INV-016 | FIX | Persist full events by identity before sending; retain them after acceptance. Bound every wire argument to 32 KiB with urgent-first previews, at most 50 changes, per-kind omission counts and a full-event reference. Apply limits to replacement events and retries. | proof: test_wire_byte_bounds_and_priority; test_overflow_remains_readable_after_acceptance
RES | INV-020 | FIX | Pull-request or inbox read failure never blocks the first seed; only worker-list and ask-transcript gaps do. A source first read after the seed joins the baseline silently. A failed page never yields row_gone. | proof: tests/coord_watch/test_changes.py::test_late_source_seeds_silently and ::test_source_failure_does_not_block_seed
RES | INV-021 | FIX | Inbox source is add-only: acknowledgement removal is never a change; messages from coord-watch or ask-relay are excluded; read must be non-consuming and in a checked command boundary, else the inbox source is recorded blocked. | proof: tests/coord_watch/test_changes.py::test_inbox_ack_is_not_a_change and ::test_own_wake_excluded
RES | INV-022 | FIX | Three consecutive not_seeded ticks with a known Run trigger one fault notice per episode. Persist count, episode, notice identity and acceptance outside watch.json before sending; retry unchanged until accepted, across restarts. Recovery closes the episode; delivery failure falls to startup health reading. | proof: test_not_seeded_notice_replay_across_restart through run_tick, including uncertain-send and recovery cases
RES | INV-023 | FIX | First live step reads the installed line; a line without --module coord_watch is replaced; ask-relay sends, ledger asked events and mirror copies already made are listed; runbook stage-two form carries --module coord_watch. | proof: crontab -l check plus tests/engine/test_runbook.py pin
RES | INV-024 | ACCEPT-RISK | Owner retired the prompt and gave the boot line to Coder 725; until it ships a reboot silences the watcher. Runbook LC9 records this; the INV-028 start-up read is the mitigation. | proof: runbook LC9 row text pinned by tests/engine/test_runbook.py
RES | INV-026 | FIX | Only settled workers proved ended by a complete worker list may waive missing-retired-contract unreadness; preserve outside-root, cut-show, transcript and budget blockers. Store unknown result, never cleaned. Prove engine replay and copied cron-snapshot seeding; verify live cron success without resetting state. | proof: test_host_shape_seeds_through_run_tick; test_retired_exemption_preserves_blockers; dry-seed and cron-origin success records
RES | INV-028 | FIX | At each start or resume, the coordinator reads engine status for the recorded deployed root and state home; reports unreadable status or unhealthy watcher/dependencies, excluding retired modules. Contract names this reader; cron stops between reads remain an accepted risk. | proof: test_startup_health_uses_deployed_scope; test_startup_health_read_failure; contract-text check
RES | NR-1 | FIX | Newly introduced rows stay silent except waiting-on-person, asks, done reports, finished class or proved stalls; unknown for 600 s of distinct observation time wakes once. Persist timers across restarts; seed silently, discard vanished unannounced rows, and preserve pre-cutover rules. | proof: test_startup_actionable_transitions; test_unknown_599_600_and_restart; test_working_then_idle_silent; test_unread_ask_and_done; test_grace_vanish_and_quiet_seed
```

```agreement
AGR | INV-001 | AGREE
AGR | INV-016 | AMEND
AGR | INV-020 | AGREE
AGR | INV-021 | AGREE
AGR | INV-022 | AMEND
AGR | INV-023 | AGREE
AGR | INV-024 | AGREE
AGR | INV-026 | AMEND
AGR | INV-028 | AMEND
AGR | NR-1 | AMEND
```
