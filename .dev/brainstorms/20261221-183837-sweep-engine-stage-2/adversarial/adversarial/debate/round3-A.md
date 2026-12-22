# Round 3: Final Position of Variant A

## 1. Probe claims I tested against the code

1. **INV-016 holds.** `send_wake` puts the whole payload into one `--payload` argument (`coord_watch/send.py:54-55`), the payload holds every change (`pending.py:132-140`), an `OSError` becomes `UNCERTAIN` (`send.py:64-65`), and a stored slot is resent first, unchanged, on every tick (`pending.py:347-349`).
2. **INV-001 holds.** Under `--root` the worker copies the caller's environment (`engine/worker.py:397`), so a hand tick keeps its Orca identity and binds to one Run; with no identity the sweep falls back to ledger Runs minus those idle over 7 days (`sweep/commands.py:586-601`). `observe` only checks that `scope.runs` is a list of strings (`observation.py:307-309`).
3. **INV-023 holds, and is worse than stated.** `MODULES` holds `sweep`, `asks`, `coord_watch` (`engine/registry.py:13-17`), and `--module` filters only when given (`engine/cli.py:101-113`). The ask relay's own header says its automation was retired by issue 1399, yet a bare tick still runs it and sends each unrelayed ask (`asks/module.py:1`, `:14-16`).
4. **New evidence on INV-021.** The repo's existing observer forbids `--peek` and `inbox` in every Orca call it makes (`observe/adapter.py:34-49`). An inbox source therefore has no checked, non-consuming read today.
5. **NR-1 has a built precedent.** A new row first seen in a terminal ask is stored silently and announced later (`coord_watch/changes.py:286-291`). The class names are fixed in `sweep/models.py:117-126` ("waiting on a person", "stalled (proved)", "finished", "could not determine", and others).

## 2. Resolutions

**INV-001 (hand tick and cron tick scan different Run sets): FIX.** One scope source for every tick: the `--root` worker drops `ORCA_AGENT_SESSION_ID` and `ORCA_TERMINAL_HANDLE`, as the workspace path already does. Re-seeding is not needed: the 100+ row wake already moved the baseline to the ledger scope, and C's never-reset-state rule stands.

**INV-016 (one huge argument can wedge the watcher): FIX.** Cap the wire payload; keep the full list in state. Uncapped, one large burst becomes a permanent `send_uncertain`.

**INV-020 (new sources against the seed guard): FIX.** Pull-request and inbox read failures must not block the first baseline. Only the worker list and ask transcripts block it, as today (`observation.py:315-318`). A source first read after the seed is absorbed silently, so its open items are not announced as new.

**INV-021 (inbox feedback loop; consensus row against the owner): FIX.** The owner put the inbox in scope (`owner-answers.md:14`). I withdraw my X-006 vote for B; the consensus row is void. The inbox source is add-only: an acknowledgement that removes a message is never a change, and messages sent from `coord-watch` or `ask-relay` are excluded. Because `observe/adapter.py:34-49` bans `inbox` and `--peek`, the plan must name a non-consuming read and add it to a checked command boundary. If none exists, the inbox source is recorded as blocked. It is never built on a consuming read.

**INV-022 (the watcher cannot report its own failure): FIX for the case it can reach, the rest moves to INV-028.** When the Run is known and the watcher stays `not_seeded` for three ticks (`HEALTH_LIMIT`, `changes.py:46`), it sends one self-fault notice per fault episode, outside the pending slot. `run_mismatch`, a refused send and a stopped cron cannot send at all, so those are INV-028's job.

**INV-023 (live line runs the ask relay): FIX.** The first live step reads the installed line. If it lacks `--module coord_watch`, it is replaced with the watcher-only form (X-007), and every ask-relay send already made is listed from the tick log and the asks module record. This applies consensus row X-007 to a host fact; decision (b) stands.

**INV-024 (reboot drops the hand line, prompt already retired): ACCEPT-RISK.** The owner retired the prompt and gave the boot line to Coder issue 725. Both answers stand. Until 725 ships, a reboot silences the watcher. Recorded: the runbook's LC9 row says the hand line dies at boot. Mitigation: INV-028's start-up read, because a reboot is exactly when the coordinator session restarts.

**INV-026 (the seed fix may not be what decides the cron line): FIX.** Acceptance must prove the cron line seeds, not only a unit test. The exemption must name a predicate: a settled row proved ended by this tick's complete Run worker list. Two unchanged unread observations are not proof (C). Budget gaps and active unread workers still block.

**INV-028 (nobody reads the liveness file): FIX.** Name one reader. The contract text this plan writes (decision (c)) makes the coordinator run `engine status --json` once whenever its session starts or resumes, and report any unhealthy module to the owner. A start-up read is not a recurring prompt, so the retired prompt stays retired. A cron stop between restarts is a recorded residual risk.

**NR-1 (start-up noise): FIX.** Reuse the terminal-ask deferral. A new row classed "could not determine" is held out of the baseline with its first-seen time. Grace period: 600 s. That is two 300 s watcher cycles, so the third look decides, and it matches `HEALTH_STALE_S`. The held row wakes as `new_row` when it becomes "waiting on a person", "finished" or "stalled (proved)", or when an ask appears. It also wakes when it is still "could not determine" at 600 s, so a real change is never lost. If it reaches any other class (for example "working"), it joins the baseline silently, so later changes wake as they do today. The first seed stays silent. NR-1 covers new rows only; narrowing wakes for existing rows would exceed the note.

## 3. Final position

**I concede:**
- X-006 to C, because of the owner's scope answer. I add C's exclusion of watcher-sent messages and require the add-only rule above.
- X-005 to C's derived liveness view, because the owner asked for a liveness file. It is written from `state.json`, never as a second source of health truth, and INV-028 names its reader.
- X-001 to C: the seed fix is CORE, not an owner-ruling branch. REQ-A02's branch is gone.
- A-010: my "keep the in-chat prompt until LC4 and LC9 pass" is overtaken by decision (c). INV-024 records the gap instead.

**I still disagree with:**
- B, where it treats `run_mismatch` as "expected" in status. C is right that missing, ambiguous and unreadable targets share one reason. The marker must wait for a schema field that records proven absence (INV-008).
- C, where its liveness file would move the health stamp. Only a complete scan moves it.
- Both, on leaving the host build check out of step 0. Step 0 must also check issues 989 and 1443 and PR 1563, and, from INV-023, the module set of the installed line.

**Owner questions left open, not decided here:** crediting PR 1358; whether any project besides the coordinator's should run the watcher.

## 4. Resolutions block

```resolutions
RES | INV-001 | FIX | Every engine tick, --root included, drops ORCA_AGENT_SESSION_ID and ORCA_TERMINAL_HANDLE before the worker starts, so hand and cron ticks scan the same ledger Run set; D-1 records the host baseline's scope.runs. | proof: tests/engine/test_worker.py::test_root_tick_drops_orca_identity
RES | INV-016 | FIX | The wire payload carries at most 50 changes plus a count of the rest; the full list stays in watch.json; a burst of 5000 new rows yields a payload under 32 KiB and a send that is accepted. | proof: tests/coord_watch/test_pending.py::test_large_burst_payload_is_bounded
RES | INV-020 | FIX | Pull-request or inbox read failure never blocks the first seed; only worker-list and ask-transcript gaps do. A source first read after the seed joins the baseline silently. A failed page never yields row_gone. | proof: tests/coord_watch/test_changes.py::test_late_source_seeds_silently and ::test_source_failure_does_not_block_seed
RES | INV-021 | FIX | Inbox source is add-only: acknowledgement removal is never a change; messages from coord-watch or ask-relay are excluded; read must be non-consuming and in a checked command boundary, else the inbox source is recorded blocked. | proof: tests/coord_watch/test_changes.py::test_inbox_ack_is_not_a_change and ::test_own_wake_excluded
RES | INV-022 | FIX | With a known Run, three consecutive not_seeded ticks send one self-fault notice per episode outside the pending slot; run_mismatch, refused sends and stopped cron are covered by INV-028. | proof: tests/coord_watch/test_module.py::test_not_seeded_three_ticks_sends_one_notice
RES | INV-023 | FIX | First live step reads the installed engine line; a line without --module coord_watch is replaced by the watcher-only form, and every ask-relay send already made is listed from the tick log and asks record. | proof: crontab -l shows exactly one engine line containing --module coord_watch; engine status shows no asks attempt after the change
RES | INV-024 | ACCEPT-RISK | Owner retired the prompt and gave the boot line to Coder 725; until it ships a reboot silences the watcher. Runbook LC9 records this; the INV-028 start-up read is the mitigation. | proof: runbook LC9 row text pinned by tests/engine/test_runbook.py
RES | INV-026 | FIX | Seed exemption covers a settled row proved ended by this tick's complete Run worker list; budget gaps and active unread rows still block; acceptance needs a cron-origin tick in the cron log recording coord_watch seeded or quiet. | proof: tests/engine/test_quiet_tick.py::test_host_shape_seeds_through_run_tick plus cron log line
RES | INV-028 | FIX | The contract text requires the coordinator, at each session start or resume, to run engine status --json once and report any unhealthy module to the owner; a cron stop between restarts is a recorded residual risk. | proof: tests/engine/test_runbook.py pins the contract sentence
RES | NR-1 | FIX | A new row classed could not determine is held silently for 600 s; it wakes on becoming waiting on a person, finished or stalled (proved), on an ask, or at 600 s; other classes join baseline silently. | proof: tests/coord_watch/test_changes.py grace, 599/600 s boundary and per-class cases
```
