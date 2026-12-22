# Round 3: Final Position of Variant B

## 1. Claims I tested against the code

1. **INV-016 holds, and the probe's detail is slightly off.** The whole change list rides in one `--payload` argument (`coord_watch/send.py:54-55`), and an `OSError` becomes `UNCERTAIN` (`send.py:64-65`). After a failed resend the slot is not kept identical: it is rebuilt as a superseding event from this tick's changes plus the kept obligations (`pending.py:363-404`). Obligations are de-duplicated by kind and row (`pending.py:213-224`), so the payload never shrinks. A payload too big once stays too big.
2. **The body already hides safety changes today.** Changes are sorted by `KIND_ORDER`, which puts `new_row` before `class_changed`, `row_gone` and `watch_degraded` (`changes.py:48-57`, `:128-131`), and the body shows the first 20 lines only (`pending.py:122-131`). In a 100-row burst like the host's first wake, a row turning "waiting on a person" lands in "and N more". A's cap of "the first 50 changes" would cut it from the payload too.
3. **A's INV-022 fix has nowhere to count.** `not_seeded` returns before any state is written; the code says "the counters cannot live in a file that does not exist" (`pending.py:467-472`). `HEALTH_LIMIT` (`changes.py:46`) counts unusable observations, not `not_seeded` ticks. The engine record does keep a consecutive `failure_count` and `reason_code` (`engine/state.py:89-105`, `:270-274`).
4. **A's INV-001 "D-1 records the baseline's scope.runs" cannot be read.** The watcher state stores `epoch`, `seq`, `run`, `root` and `window`, no Run set (`coord_watch/state.py:35-39`). The identity drop is right: the workspace path drops `ORCA_IDENTITY` (`engine/workspace.py:141-142`); `--root` does not (`engine/worker.py:397`).
5. **INV-023 holds, with more side effects than A lists.** Besides sends, the ask relay appends `asked` events to the decision ledger and copies sources into the Coordinator folder (`asks/module.py:18-21`).
6. **INV-021.** The `inbox` and `--peek` ban is the observer's (`observe/adapter.py:34-49`); the watcher's allowlist is one send plus `run-list` and a git read (`coord_watch/policy.py:31-76`). Neither has a non-consuming inbox read.

## 2. Resolutions, item by item

**INV-001: AMEND.** Keep the identity drop for `--root`, reusing `ORCA_IDENTITY`. Replace "records scope.runs" with something that can be checked: D-1 lists the baseline row ids that are missing from a cron-origin `latest.json`. A non-empty list is reported to the owner and is never fixed by resetting state.

**INV-016: AMEND.** Cap the payload, but fill it by priority, not by sort order. Every change that is not `new_row` or `bootstrap` goes in first, then new rows up to 50 in total, then a count of the rest. The body uses the same order. Apply the cap in `build_event`, so superseding events stay capped as well.

**INV-020: AGREE.** Stated risk: a pull request opened while its source was down is taken in silently.

**INV-021: AGREE.** I withdraw X-006 (owner scope). Add-only stops an acknowledgement looking like a change; "recorded blocked" is the honest fallback.

**INV-022: AMEND.** Same behaviour, with storage named. The count of consecutive `not_seeded` ticks and the fact that a notice was sent are kept outside `watch.json`, which stays absent. Use the engine record's `failure_count` with `reason_code` `not_seeded`, or a small file beside it. A notice that is not accepted is retried on the next tick until it is accepted, then never sent again in that episode. The test runs through `run_tick`, not the module alone.

**INV-023: AMEND.** Replace the line as A says. The listing must also cover decision-ledger `asked` events and mirror copies, not only sends. The runbook's stage-two form (`runbook.md:88-92`, per the probe) must carry `--module coord_watch`, pinned by `tests/engine/test_runbook.py`, so a copied runbook line cannot restart the relay. Removing `asks` from `MODULES` is the root fix but belongs to issue 1399; I name it as an option only.

**INV-024: AGREE.** Both owner answers stand. The gap is real and recorded.

**INV-026: AMEND.** A's live acceptance cannot happen. The host is already seeded (`owner-answers.md:17`), and C's never-reset rule forbids clearing it, so no cron tick on this host will ever log "seeded". The proof that the fix works must therefore be offline:
- an engine test with the host's 14 rows and their real reasons, run through `run_tick` on a fresh state folder;
- a dry seed: the new build runs `detect` on a copy of the host's cron-origin `latest.json` in a temporary folder, without touching live state.

The live check is only that cron-origin ticks end `success`, not `not_seeded` or `run_mismatch`. An exempted settled row is stored as read with its result unknown, never as `cleaned`, so a contract that becomes readable later still raises `result_changed`.

**INV-028: AGREE.** The start-up read catches a stopped cron, because `engine status` already marks a stamp older than 600 s unhealthy (`engine/cli.py:140-144`).

**NR-1: AMEND.** I keep A's 600 s grace period. The sweep runs at most every 300 s (`coord_watch/module.py:149`), so 600 s means two further scans see the row before a decision. The 240 s hysteresis floor (`changes.py:42-44`) gives only one. Amendments:

1. **Scope.** The note's first sentence also covers a worker the coordinator just started. So a new row wakes at once only if its class is "waiting on a person", "finished" or "stalled (proved)", or it carries an ask. A row classed "could not determine" is held. Any other class ("working", "idle", "fenced", "person session (active)") joins the baseline silently at once.
2. **Stuck row.** A held row that is still "could not determine" when `observed_at` minus its first `observed_at` reaches 600 s or more wakes as `new_row`, even if it is unread. This is the "stuck row" of the note. The existing `stuck_partial` token is only a reason code (`module.py:19-23`) and wakes nobody.
3. **Time.** The clock is observation time, never wall time, because the detector reads no clock (`changes.py:3-7`).
4. **Bookkeeping.** The hold marker joins `_BOOKKEEPING` (`pending.py:228`), so it is never compared as a field. A held row that vanishes is dropped like `entered_in_ask` (`changes.py:337-339`). Stated risk: a worker that starts and ends inside 600 s without a done report never wakes.
5. **Unchanged.** The first seed stays silent, and existing rows are unchanged.

## 3. Final position

**I concede:**
- X-006 to C, by the owner's answer.
- `run_mismatch` shown as "expected": A and C are right that missing, ambiguous and unreadable Runs share one reason (`module.py:24-25`). The marker waits for INV-008's schema field.
- Step 0 checks issues 989 and 1443 and PR 1563 in the host build, plus (INV-023) the installed module set. I already took A-008 in round 2, so A's "both" does not apply to me.

**I still dispute:**
- A on INV-016 ordering, INV-022 storage, INV-026's live proof and NR-1's scope, as above.
- C, if it keeps a liveness file that moves the health stamp. Only a complete scan moves it (`engine/state.py:253-269`).

```resolutions
RES | INV-001 | FIX | --root ticks drop ORCA_IDENTITY like workspace ticks; D-1 lists watch.json baseline row ids absent from a cron-origin latest.json and reports a non-empty list, never resetting state. | proof: tests/engine/test_worker.py::test_root_tick_drops_orca_identity plus D-1 record
RES | INV-016 | FIX | build_event caps the payload at 50 changes plus a remainder count, every kind other than new_row and bootstrap first; body uses the same order; superseding events stay capped. | proof: tests/coord_watch/test_pending.py::test_large_burst_keeps_class_change_in_payload_and_body
RES | INV-020 | FIX | Pull-request or inbox read failure never blocks the first seed; only worker-list and ask-transcript gaps do. A source first read after the seed joins the baseline silently. A failed page never yields row_gone. | proof: tests/coord_watch/test_changes.py::test_late_source_seeds_silently and ::test_source_failure_does_not_block_seed
RES | INV-021 | FIX | Inbox source is add-only: acknowledgement removal is never a change; messages from coord-watch or ask-relay are excluded; read must be non-consuming and in a checked command boundary, else the inbox source is recorded blocked. | proof: tests/coord_watch/test_changes.py::test_inbox_ack_is_not_a_change and ::test_own_wake_excluded
RES | INV-022 | FIX | With a known Run, three consecutive not_seeded ticks, counted outside watch.json, send one self-fault notice per episode outside the pending slot, retried until accepted; run_mismatch, refused sends and stopped cron go to INV-028. | proof: tests/engine/test_quiet_tick.py::test_not_seeded_three_ticks_sends_one_notice
RES | INV-023 | FIX | First live step reads the installed line; a line without --module coord_watch is replaced; ask-relay sends, ledger asked events and mirror copies already made are listed; runbook stage-two form carries --module coord_watch. | proof: crontab -l check plus tests/engine/test_runbook.py pin
RES | INV-024 | ACCEPT-RISK | Owner retired the prompt and gave the boot line to Coder 725; until it ships a reboot silences the watcher. Runbook LC9 records this; the INV-028 start-up read is the mitigation. | proof: runbook LC9 row text pinned by tests/engine/test_runbook.py
RES | INV-026 | FIX | Settled rows proved ended by a complete worker list are exempt, stored read with unknown result, not cleaned; proof is offline (host-shape run_tick test, dry seed on copied latest.json); live check is cron ticks ending success. | proof: tests/engine/test_quiet_tick.py::test_host_shape_seeds_through_run_tick plus dry-seed record
RES | INV-028 | FIX | The contract text requires the coordinator, at each session start or resume, to run engine status --json once and report any unhealthy module to the owner; a cron stop between restarts is a recorded residual risk. | proof: tests/engine/test_runbook.py pins the contract sentence
RES | NR-1 | FIX | New rows wake at once only if waiting on a person, finished, stalled (proved) or asking; could-not-determine rows wake at 600 s observation time if unchanged; other classes join baseline silently. | proof: tests/coord_watch/test_changes.py per-class, 599/600 s boundary, vanish-in-grace cases
```

```agreement
AGR | INV-001 | AMEND
AGR | INV-016 | AMEND
AGR | INV-020 | AGREE
AGR | INV-021 | AGREE
AGR | INV-022 | AMEND
AGR | INV-023 | AMEND
AGR | INV-024 | AGREE
AGR | INV-026 | AMEND
AGR | INV-028 | AGREE
AGR | NR-1 | AMEND
```
