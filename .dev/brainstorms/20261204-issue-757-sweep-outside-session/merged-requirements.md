<!-- Provenance: produced by /sc:adversarial, base Variant B, merged 2026-12-04 -->
# Spec: run the coordinator sweep outside the session and wake it only on change (issue 757)

<!-- Source: Base (original, modified): status line extended with the gate rule and the "nothing live was run" statement required by the plan -->
Design requirements, not code. 2026-12-04, base origin/integration 55fb2a574. Live Orca facts date from 2026-11-24; nothing live was run for this spec: no Orca action, install, crontab edit, commit or push happened, and every live check below (LC1 to LC11) is owner-gated and was not run. Every new name in this spec (command, verb, package, file, field, outcome, change kind) is PROPOSED unless the evidence table shows it exists. Anything not read in a source is marked UNVERIFIED. Headings and quoted phrases are cited; line numbers are not.

<!-- Source: Base (original, modified): revision for owner decisions A, B and C of 2026-12-04 -->
**Revision 2026-12-04 (owner decisions A, B and C, given in chat to the coordinator).**

- (A) `latest.json` is no longer replaced by rename. The sweep backs up the current file and overwrites it in place, so an Orca tab kept open on it updates instead of the person closing it and opening a new tab (new D11, FR-026 to FR-028 and FR-031, LC11).
- (B) OD-1 is answered with option (b): ask coverage moves into the sweep's own JSON output (new D12, FR-029 and FR-030, rewritten D9). The second half of option (b), writing no new timestamped report on a quiet tick, is staged as Phase A2 (OD-7).
- (C) The sweep's modularity was evaluated in `sweep-modularity-evaluation.md` (same folder). Result: YES, a refactor is needed; the sub-issue "Sweep Engine" is the owner's to file. If it is filed, D1 and the design packages WP5 and WP6 wait for the engine's module interface; D11 and D12 do not wait (section 8 of that file).
- This file is the current text. `adversarial/merged-output.md` is the debate-time merge and is not updated.

## 1. Summary and goals

<!-- Source: Base (original) -->
Root cause: the cost is not the printed "Nothing has changed..." text (126 to 203 output tokens) but the model turn around it, which re-reads 327,000 to 470,000 cached tokens (E1). Only fewer turns save anything. Idle turns have two sources: the in-session recurring prompt (10 or 11 minutes) and every wait timeout (`--timeout-ms 300000`, 12 an hour, E3).

<!-- Source: Base (original, modified): G2 and G3 reworded per Changes #9 and #21 (INV-024); G1 no longer implies "writes no file" per Change #19 -->
Goals:

- G1. No model turn, no wake and no coordinator-facing output when nothing changed. The watcher still writes its own health state on every tick (D9, D10); "no new report file" was owner decision OD-1, answered on 2026-12-04 with option (b) (D9): ask coverage goes into the sweep JSON in Phase A, and the timestamped report pair is handled in Phase A2.
- G2. At least once per change that survives hysteresis, combined per tick, duplicates possible. "Exactly one wake per distinct change" is not claimed: one wake carries many changes, a change that reverts before confirmation is never sent, and an uncertain send then a replacement can deliver one change under two ids.
- G3. One model-free change job and one producer sweep: the ask net's sweep per tick, plus the ask relay's own sweep on ticks with an ask (D6). The watcher never runs a sweep.
- G4. "Could not read" never reads as "no change".
- G5. WC-16, "Liveness supervision" and `docs/designs/orchestrator-mode.md` agree, tested sentence by sentence (section 8).

<!-- Source: Base (original, modified): top decision rewritten from "the ask net becomes the one outside job" to the gate rule, merged per Changes #2 and #3 (Variants A and C, Round 2 K1, Round 3 INV-002) -->
Top decision: the change check is one function in a new package, exposed as `superclaude coord-watch tick` (both PROPOSED). Before any hookup, owner-gated LC1 (a send from a real Orca precheck wakes a waiting `check --wait`) and LC2 (a precheck timing run) pick the host: if both pass, the ask net's precheck hosts the step on the payload it already holds; else one crontab line runs it with `--from`. LC10 (the N1 Run count, D2a) must pass under either host. The ask net stays installed and unchanged in Phase A.

<!-- Source: Base (original, modified): "does NOT save" list expanded per Change #21 (Variants A and C, INV-018, INV-020, INV-021); model name removed -->
What this design does NOT save:

- (a) Busy-period turns. The stall rules fire on the absence of change ("a read-only probe after 10 minutes with no semantic change"), which a change-only wake cannot report, so the 3-minute wait stays while a worker runs (about 20 turns an hour), plus a wake per worker heartbeat (`heartbeat` is in `--types`).
- (b) Idle wait timeouts: about 1.33 an hour at a 45-minute wait, if LC7 shows one is possible. Their cold-cache cost (about 12.5 times a warm turn, E11) is UNVERIFIED: a measured source says 0% cache re-writes after 10 to 30 minute gaps.
- (c) A pending ask costs a turn every 15 minutes (four an hour) for its reminder, which the coordinator owns (D5).
- (d) The paid agent run per relayed ask, and on every tick where the ask precheck fails open (coverage unknown, unreadable report, any unscanned source, E5, E23).
- (e) The sweep's 14 to 20 s, 54 Orca reads and report file per tick (E12, E13).
- (f) A second question on a row that stays waiting is invisible to the watcher (decision ids are row ids, section 5).

The claim "no model turn on an unchanged tick" holds only for idle hours, and only after LC8 (retire the in-session prompt, confirmed re-read) and LC7 (45-minute wait). Twelve wakes an hour is the ceiling on a 5-minute tick; a per-row cooldown is added only if LC6 shows flapping.

## 2. Evidence table

<!-- Source: Base (original, modified): rows E5, E14 and E20 corrected; rows E22 to E30 added per Changes #1, #7, #8, #13, #17 and the Round 2 and Round 3 code checks -->
| # | Claim | Source | Status |
|---|---|---|---|
| E1 | Empty in-session tick: 126 to 203 output tokens, 327,000 to 470,000 re-read from cache | `.dev/issues/757/worker-brainstorm/risk-tests/results.md`, M1 | measured 2026-11-24 |
| E2 | Idle turns an hour: 1.6 to 5.4 today; 20 at a 3-minute wait; 1 at a 60-minute wait with the prompt retired | `results.md`, M3 | measured plus arithmetic; silent-turn cost UNVERIFIED |
| E3 | Contract wait: `check --wait --types status,...,heartbeat --timeout-ms 300000` | `WORKER-CONTRACT.md`, `### Liveness supervision`, "The wait." | verified in code |
| E4 | Owner: busy wait 3 min, idle wait 45 min, watcher 25 min, health 55 min, narrowed prompt every 30 min | `risk-tests/DECISIONS-2.md`, round 3, "All approved" | owner answer, not in the contract |
| E5 | Ask net: `*/5 * * * *`, precheck `superclaude asks relay --check`, timeout 120 s (`PRECHECK_TIMEOUT_S = 120`), `--fresh-session`, a paid agent; the precheck "exits 1 only when a complete scan found nothing", every error fails open | `asks/net.py` `create_args`; `asks/relay.py` `check()`; contract "Ask safety net (issue 980, decision 4)" | verified in code |
| E6 | The wake is sent by the paid agent (`relay --send`); `orca_send` uses `--to run:<id> --type status --subject`, no `--from`; `escalation` is refused (`sender_not_assignee`) | `asks/relay.py` docstring, `send()`, `orca_send()` | verified in code |
| E7 | Cron send without sender: refused 6/6 (`no_active_sender_terminal`); with `--from <coordinator handle>`: 3/3 | `results.md`, T0-cron | measured 2026-11-24 |
| E8 | Wake in 0.4 s when `status` in `--types` (3/3); missed without it (3/3); unacked delivery replays (3/3) | `results.md`, T0a to T0c | measured 2026-11-24 |
| E9 | A precheck process has an accepted sender identity | none | UNVERIFIED |
| E10 | Orca precheck: any non-zero exit, error or timeout skips the run; a plain `orchestration check` from a script consumes the agent's mail | `enrichment/research-deep.md` section 3 | researched (primary docs) |
| E11 | Cache lives 5 min, refreshed on use; a cold turn costs about 12.5 times a warm one | `research-deep.md` section 4 | researched plus arithmetic; the 12.5 figure is UNVERIFIED for this harness (see section 1 (b)) |
| E12 | Sweep: 14 to 20 s, 54 Orca calls, works headless | `results.md`, T1 | measured 2026-11-24 |
| E13 | Every `sweep run` publishes a report and a JSON pair, replaces `latest.json` by rename (a new inode each run; D11 changes this step), trims history after 3600 s (`HISTORY_RETENTION_SECONDS = 3600`) | `sweep/commands.py` docstring | verified in code (today's behavior) |
| E14 | Shows are sized to the worker count (`Budget(shows=None)`), bounded by a 90 s total (`total_s: float = 90.0`); skipped reads become unscanned sources, so the 90 s total can still cut reads. The 50-read cap cited by two variants is stale | `sweep/probes.py` `Budget` | verified in code |
| E15 | Old 50-show cap left 20 to 23 sources unscanned | `results.md`, T1 | measured, predates E14 |
| E16 | Fingerprint without `safe_to_close.*`, `bound_reached`, per-dispatch source names: 6/6 identical when quiet | `results.md`, T2 | measured, recomputed offline |
| E17 | 11-min watcher: 15-min health fails, 25 passes; 25-min watcher: 55 passes | `results.md`, T3; `DECISIONS-2.md` | simulated 2026-11-24 |
| E18 | A `status` naming a report path or saying the work is complete sets S9; `[ASK-RELAY]` is recognized first | `### Liveness supervision`, "Per type" | verified in code |
| E19 | WC-16 keeps "The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler." plus the ask-net exception; the design doc has the first two without the exception and lacks the `cap_reached`, WC-18 and WC-19 sentences, so the paragraphs already differ | `### WC-16. Coordinator loop`; `orchestrator-mode.md` `## 8. WC-16 and the never-as-worker list` | verified in code |
| E20 | No `coord-watch` and no claim-without-worktree code; the sweep does not read `result.md`; a merged-PR reader exists outside the sweep (E26) | `.dev/issues/757/accuracy-check.md` rows 13, 15; Round 2 prior-art finding | verified in code |
| E21 | Ask net installed on this host | `codebase-context.md` | UNVERIFIED |
| E22 | `SWEEP_TIMEOUT_S = 110` ("the sweep's own budget is 90 s; the precheck's outer limit is 120 s"); `Budget` `per_call_s: float = 10.0`; `orca_runner` 30 s per call; a second sweep cannot fit in one precheck | `asks/relay.py`; `sweep/probes.py`; `sweep/ledger.py` | verified in code (the 30 s was read by the invariant probe, not re-read) |
| E23 | The ask relay reads the published report for the cut-tail mark: `coverage_unknown()` reads `report_path` for `COVERAGE_MARK = "Ask coverage unknown"`; an unreadable report fails open | `asks/relay.py` | verified in code |
| E24 | A delivered ask never becomes due again: `needs_relay` is true only for `open`, `uncertain` or an expired `relaying`; the contract says "A pending ask is re-reported every 15 minutes" | `asks/store.py`; contract "Terminal asks (S14)" | verified in code |
| E25 | Terminal-ask rows (rule `terminal_ask`, waiting kind `"a"`) are in the JSON `waiting.a`; only the Markdown renderer leaves them out | `sweep/classify.py`; `sweep/report.py` | verified in code |
| E26 | A merged-PR reader exists: `scripts/merged_pr_log.py` needs `GH_TOKEN` ("token that can read pull requests in both orgs (required)"), with no fallback login | `scripts/merged_pr_log.py` | verified in code; behavior under a scheduler UNVERIFIED |
| E27 | Model-free precheck recipes start a script detached and "exit non-zero so Orca starts no agent session"; `skipped_precheck` "in this Orca build is UNVERIFIED" | `scripts/merged_pr_log_orca_automation.md`, `scripts/worktree_cleanup_orca_automation.md` | verified in docs; behavior UNVERIFIED |
| E28 | The net's sweep is not pinned to a Run: `run_sweep()` adds `--run` only "when given" and `check()` passes none; on a multi-Run payload `send()` fails with "no single Run to send to" | `asks/relay.py` | verified in code (frequency is LC10) |
| E29 | T0-cron sent `--payload '{"source":"coord-watch","version":1,"test":true}'` with `--from`; "Subject, body and payload arrived intact"; a model session acting on it was not exercised | `.dev/issues/757/worker-brainstorm/risk-tests/scripts/t0_cron.py`; `results.md` T0 (as quoted in Round 2) | measured 2026-11-24; coordinator handling UNVERIFIED |
| E30 | Run rule: "After every restart or resume the coordinator runs `run-current` first and rebinds to the project's existing Run with `run-use`" | contract `### Run rule` | verified in code |
| E31 | The observer's cache key for `latest.json` is (folder, name, inode, `st_mtime_ns`, size); its docstring says "The sweep swaps the file in by rename, so a new run gives it a new inode." An in-place rewrite keeps the inode, and the key still changes because mtime and size change | `observe/collector.py` `_read_sweep` | verified in code |
| E32 | `_publish_latest` writes a temp file in the same folder, `fsync`s it and `os.replace`s it onto `latest.json`; a failure leaves the old file and returns a reason; `_trim_history` also removes a stale `.latest.json.<pid>.<ns>.tmp` | `sweep/commands.py` | verified in code |
| E33 | Ask coverage today: the model carries `ask_coverage_unknown` per row; the Markdown report prints "Ask coverage unknown (tail cut, no assistant record in it): ..." when any row has it; the JSON has no coverage key; the relay reads the report text and also tests for unscanned sources named `claude project ...` or `transcript ...` | `sweep/models.py`, `sweep/report.py`, `asks/relay.py`, `sweep/probes.py` (source names) | verified in code |
| E34 | Convention for new JSON keys: "additive, schema_version stays 1" (`asks`, `rows[].detail`); `JSON_SCHEMA_VERSION = 1` | `sweep/report.py` header; `sweep/models.py` | verified in code |

## 3. Decisions

<!-- Source: Variant A section 2 D1 and Variant C section 2 D1, merged into Base D1 per Change #2 (Round 2 K1, Round 3 INV-006 and INV-009); B's "precheck primary, cron fallback" replaced -->
**D1. Scheduler (Q1): a live gate picks the host.** Recommended: one function in a new `coord_watch` package (PROPOSED; no detector interface until a second check exists), exposed as `superclaude coord-watch tick`. It is hooked to no scheduler until two owner-gated checks have run: LC1 (a real Orca precheck sends `--type status --from <recorded handle> --payload ...` and a waiting `check --wait` wakes; one extra send uses a wrong handle) and LC2 (a timing run: 20 or more precheck runs with the step, maximum reported, hard skip under 45 s remaining, `skipped_time` stamp). If both pass, `asks relay --check` calls the function on its in-memory payload as a side effect: the exit code stays asks-only (E5), and a catch-all writes outcome `error` (counted toward health) without changing it. If either fails, a crontab line in the issue-watch pattern (absolute paths, `fcntl.flock`, explicit state path) runs `coord-watch tick` with `--from` and reads `latest.json` (D6). Under either host the ask net stays installed and unchanged in Phase A; retiring its paid schedule needs a tested handover and the owner (OD-5).
Rejected: system cron as the default now (A, C): the precheck sender is gated, not assumed, and cron stays the measured fallback (E7). Rejected as a pick: a separate Orca automation whose precheck exits non-zero (E27), until its skip behavior is measured. Rejected: retiring the paid ask net now (C), which would put S14 on new code.

<!-- Source: Base (original, modified): extended with C's write rules, A's env override and the explicit state path, merged per Change #4 (INV-003) -->
**D2. State source (Q2).** Recommended: an own state file beside the ask store under the XDG state folder (`$XDG_STATE_HOME/superclaude/`, PROPOSED name `coord-watch.json` with a sidecar lock `coord-watch.lock`), written under `sweep.ledger.locked` with `write_atomic` as `asks/store.py` does, plus file and directory fsync and private permissions, which the helper does not do. The state path is set explicitly in the crontab line or recorded at `bind`/`set-run`, and `coord-watch status` prints the path it read, so the scheduler and the coordinator's shell cannot resolve different files unseen. An environment override (PROPOSED `SUPERCLAUDE_COORD_WATCH_STATE`, mirroring `SUPERCLAUDE_ASK_LEDGER`) serves tests. The baseline is the last DELIVERED state.
Rejected: `latest.json` plus history as the baseline: it records the last observation, any sweep moves it (including `/sc:sweep`), and history ends at 3600 s (E13); Alertmanager moves "last notified" only after a successful send (research section 1). Rejected: the ask ledger, which has its own lifecycle.

<!-- Source: Variant A, Round 2 finding N1, with Round 3 INV-002 wording from B and C, merged per Change #3 -->
**D2a. N1 gate: one Run in scope before hookup.** N1 is the defect that the ask net's sweep is not pinned to a Run (E28), so its payload may list several Runs; the watcher would then report `run_mismatch` on every tick under either host and deliver nothing. Recommended: before hookup, LC10 counts `scope.runs` over at least 12 net observations, read-only from the sweep history (12 ticks fit in its 3600 s, E13). If any observation is not exactly the bound root and Run, Phase A stays blocked until an owner-approved one-sweep repair covers both the precheck and the paid-send scans and validates current routing authority before observing asks or sending (an earlier `set-run` is not proof of current authority). Until then: no hookup, the blocker is reported, and neither repaired S14 routing nor change delivery is claimed. Phase A does not change the net's arguments: a second sweep cannot fit a 110 s sweep cap in a 120 s precheck (E22), and a stale pin would succeed silently against the old Run.
Rejected: pinning the net with a fallback to the unpinned sweep (invariant probe): two sweeps in one precheck, and the fallback would not fire on a stale pin.

<!-- Source: Variant A, section 2 D3, and Variant C, section 2 D3, merged into Base D3 per Change #6 (Round 3 INV-001, INV-004) -->
**D3. Wake sender (Q3).** Recommended: the model-free process that compared sends `--type status` with `--from <recorded coordinator handle>` always, under both hosts (cron measured 3/3 with it, refused 6/6 without, E7). `coord-watch bind` and `set-run` (PROPOSED) record `{run, root, handle, epoch}`. The coordinator runs the idempotent `set-run` after every `run-current`, restart, resume or `run-use` (E30); the exact clause, with `send_refused` and `run_mismatch`, is Edit 7 in section 8. With `--from` the message appears to come from the coordinator itself, so the receiver trusts payload fields, never the sender. If LC1's wrong-handle send is accepted silently, `send_refused` detection is void and the spec says so.
Rejected: the paid agent sends, as the ask relay does (one model run per change defeats G1). Rejected: sending without `--from` (B's original primary), unmeasured (E9). `escalation` is refused (E6).

<!-- Source: Base (original, modified): extended with the prior-art reader, the OD-4 rule for "new worker result" and the named terminal-read timeout mechanism, merged per Change #7 (Variant C, Round 2 D4, INV-026) -->
**D4. Scope (Q4).** Recommended: one issue, three phases (see "Phases" in section 10). Phase A: the change wake, the contract edits and the cadence change. Phase B: merged-PR and claim-without-worktree checks as extra fingerprint keys; their change kinds are reserved now (section 6) so the protocol does not change. Phase C: terminal-read timeouts and the implement-finished watcher.

- Merged PRs: `scripts/merged_pr_log.py` is prior art (E26), but it needs `GH_TOKEN` and is cross-organization, so Phase B reuses only a scoped read seam (any `gh` call names `--repo IronbellyOrg/IronClaude`). The credential under the scheduler is the real gate (OD-6); neither sweep allowlist reads GitHub.
- Claim without worktree: no code exists (E20); that every claim leaves `.dev/issues/<N>/` is UNVERIFIED.
- "New worker result" is not deleted without the owner (OD-4); the sweep does not read `result.md` (E20).
- Terminal-read timeout: contract text plus a test for the coordinator's own `orca terminal` reads; sweep reads are already bounded (`orca_runner` 30 s, `Budget` 10 s per call, E22).
- The implement-finished watcher is not in the repository (location UNVERIFIED); dropping it is a contract sentence plus an owner action outside the repo.

Rejected: one build for all, because neither Phase B probe exists and both need GitHub reads. Rejected: deferring coordinator-side terminal-read timeouts to another issue (A), because the owner asked for every read.

<!-- Source: Base (original, modified): rewritten per Change #8 (Round 2 K5, Round 3 INV-016 and INV-019; C's process) -->
**D5. Cadence and health (Q5).** Recommended:

- Waits stay as the owner decided (E4): 3 minutes while a worker runs, 45 otherwise. The contract wait today is 300000 ms (E3), so 3 and 45 are a contract change, made only after LC7 and the owner's confirmation (OD-2); until then the contract keeps 300000 ms.
- Wait timeout = the smallest of 45 minutes (3 while a worker runs), the time to the nearest deadline in the run notes (S14 and S4 re-reports, ack clock, S9 deadline) and the time left in the throttle window; a timeout whose deadline is due runs the due action whatever the worker state (exact text: Edit 5).
- The coordinator owns the 15-minute ask reminder, because the shipped store never makes a delivered ask due again (E24); reminders are keyed by ask id plus due occurrence and kept across restart.
- The watcher rides the 5-minute tick. A 15-minute health limit is a proposal needing the owner's confirmation in chat and an LC5 re-run of T3 for a 5-minute tick; until then `status` uses 55 minutes. Complete-ask coverage keeps its own 10-minute clock ("A lapse shows").
- 45-minute feasibility is gate LC7: one real 45-minute `check --wait` in the coordinator's harness mode. If the observed cap gives more idle turns an hour than today's M3 measurement (E2, on matched idle workloads), the idle-wait change is not made and the idle-saving claim is withdrawn. The invariant probe notes a 10-minute cap on a foreground shell call in this harness (UNVERIFIED for the coordinator's real mode).
- The recurring prompt is retired only through LC8 (OD-3).

Rejected: the 25-minute watcher with 55-minute health as the target (sized for a self-sweeping job; 55 stays only as the `status` default until OD-2). Rejected: C's 5-minute busy wait (contradicts the approved 3). Rejected: the narrowed prompt every 30 minutes (2 of 3.3 idle turns an hour, `DECISIONS-2.md`).

<!-- Source: Base (original, modified): rewritten from "one sweep per tick reused from check()" to "one producer" per Change #9 (Round 2 D3, Round 3 C-006 and INV-005) -->
**D6. One producer (Q7).** Recommended: the watcher never runs a sweep; a missing or unusable input is an outcome counted toward health. The ask net's sweep is the single producer. Input is the in-memory payload when the precheck hosts the check; otherwise `<root>/.dev/sweeps/latest.json`, accepted only when `schema_version` is known, `observed_at` parses, is at most 600 s old and not in the future, `scope.root`, `scope.runs == [run]` and `window` equal the binding, the file is under 2 MiB (`SWEEP_FILE_MAX_BYTES`, `observe/sweepfile.py`), `rows` is a list and row ids are unique. Any failure is `input_unusable`, never a change and never `net_lapsed`; a differing Run is `run_mismatch`. Sweeps: one sweep per tick plus the ask relay's own sweep on ticks with an ask (`relay --send` never runs the change check, so the baseline has one writer). If the net is not installed (E21), `status` says "no input". The cron host reads `latest.json` with the in-place protocol of D11 (shared lock, one retry); a busy lock or a torn read is `unreadable`, not `input_unusable`. The file is rewritten in place, so its inode no longer changes: `observed_at`, never the inode or the mtime, identifies an observation.
Rejected: a fallback sweep inside the watcher (A): a second producer that moves `latest.json` to another scope or leaves untrimmed reports ("Only the default folder gets latest.json and the trim", `sweep/commands.py`). Rejected: `latest.json` as the input under every host (A).

<!-- Source: Base (original, modified): extended with stuck_partial and the coverage-loss event per Change #10 (Variants A and C) -->
**D7. Unscanned sources (Q6).** Recommended: a tick is complete, partial (any `sources[].unscanned`) or unreadable. On partial, rows whose source was not read keep their baseline (`keep_firing_for`, research section 1), nothing is removed, and new rows and decisions still wake; absence never does. A row unread for 6 ticks gives `stuck_partial`. Coverage loss wakes once at the health limit (`watch_degraded`), and `watch_recovered` once on the next complete tick. Per-row confirmation: section 5.
Rejected: trusting the sized budget (E14): the 90 s total can still cut reads.

<!-- Source: Variant C section 5 and Variant A section 5 (pending, coalescing), Round 2 K2, Round 3 INV-012/INV-015 (C amendments), merged as new D8 per Change #15 -->
**D8. Pending event and receiver.** Recommended:

- One pending slot, written atomically with the baseline under the same lock BEFORE the first send, and retried under the same event id and payload.
- A new change replaces it with one combined event (new id, `supersedes`, `duplicate_possible: true` after any uncertain attempt), recomputed against the delivered baseline but keeping unconfirmed positive obligations. An empty recomputed list drops the pending event only when no retained obligation or unfinished receiver work remains.
- The baseline and `seq` move only after `ok: true`; sender acceptance advances the delivered baseline, never receiver completion.
- Counters for changes already inside a pending event are cleared, without reconfirming an unchanged pending target against the old baseline.
- Overflow reports degraded or full-resync status, never silent deletion.
- Urgent ask relays use the existing `[ASK-RELAY]` path and never wait behind a general event.
- The receiver (the coordinator) records `received` and `handled` separately (section 6, Edit 4).

Rejected: C's ordered 100-event queue: the coordinator re-reads state, so a queue of old states has no reader; C's retained obligations are kept.

<!-- Source: Variant C, Round 3 X-004 sentence (C's standing dissent; A and B wording agreed), merged as new D9 per Change #19 -->
**D9. Quiet-tick report (OD-1 answered 2026-12-04: option (b)).** The owner chose option (b): ask coverage moves into the sweep's own output. Recommended staging:

- Phase A: the watcher writes no report and prints nothing on a quiet tick; it writes only its own health state, which stays permitted. Ask coverage goes into the sweep JSON and the relay prefers it (D12). `latest.json` is rewritten in place, so it is no longer a new file each run (D11).
- Phase A2: the sweep stops writing a new timestamped report pair (`<stamp>-sweep.md` and `.json`) on a tick where nothing changed. It needs D12 first, because the relay reads the Markdown report today (E23). Open points that the design must settle before it is built: what `report_path` names on a quiet tick (the newest report that still exists), that `_trim_history` never removes the newest report, and which consumers read `report_path` (the coordinator contract, the `/sc:sweep` command, the relay fallback; each UNVERIFIED). Where it is built is OD-7: a flag on `sweep run` in this issue, or the publication policy of the Sweep Engine if that sub-issue is filed.
- Until Phase A2 exists, Phase A does not meet the literal "no new report file" criterion, and this spec never claims the watcher "writes no file".
Rejected: option (a), allowing the net's per-tick reports as the final state (the owner declined it); building the no-new-report change before D12 (the relay would read a report that is not there and fail open into a paid run on every quiet tick).

<!-- Source: Variant C section 7 and Variant A section 6 (watcher dead), Round 2 consensus item 13, Round 3 INV-006/INV-010, merged as new D10 per Change #20 -->
**D10. Health.** Recommended: `coord-watch status` and `asks net-status` are read on every coordinator start, wake and timeout. Every tick writes its outcome and `last_tick_at` (`skipped_time` for a hard skip, `error` from the catch-all); cron output goes to a bounded log; `status` reads lock-free and prints the state path. A lapse is reported to the person; reinstalling needs the owner's go. An independent stale alarm outside Orca is an owner-gated open item, with the honest limit that no local process can prove itself alive while stopped. Until it exists, only next-wake discovery of a dead watcher is provided: with the watcher dead no wake arrives, so the worst time to report a lapse is the health limit plus one idle wait (55 plus 5 minutes under today's contract wait; 55 plus 45 after Edit 5).
Rejected: a second Orca automation that watches cron (C), which adds a job without an independent channel.

<!-- Source: Base (original, modified): new decision D11 from owner decision A of 2026-12-04; protocol worked out in the design stage -->
**D11. `latest.json` is rewritten in place, with a backup (owner decision A).** Why: `_publish_latest` writes a temp file and replaces `latest.json` by rename (E32), so every run gives the file a new inode (E31). A viewer that follows the file, such as an Orca tab kept open on it, then shows a stale file and the person has to close it and open a new tab (the owner's report). That an Orca tab follows an in-place change is UNVERIFIED (LC11). Recommended protocol; it is the whole change to the sweep's output step, and the sweep package keeps its three writing functions (`_publish`, `_publish_latest`, `_trim_history`), because the backup, lock and restore are private helper functions (`_latest_backup`, `_latest_lock`, `_latest_restore`, `_latest_create`) called only from `_publish_latest`, not a fourth public writer (built and tested as described here):

1. Open `latest.json` for writing without truncating it. It is created on the first run only. Never open it through a symlink; it must be a regular file.
2. Take an exclusive advisory lock on it, waiting at most 2 s. If the lock is not free, write nothing, leave the file as it is and return one reason line (the existing convention: one stderr line, the exit code unchanged).
3. Back up the current content: copy it (a copy, never a hard link, because a hard link shares the inode and the in-place write would change the backup too) to a temp file in the same folder, then replace the fixed name `latest.json.bak` by rename. If the backup fails, stop before touching `latest.json`.
4. If the new content is shorter than the old, pad it with spaces up to the old length. Trailing spaces are valid JSON, so between the write and the truncate the file is still a complete document.
5. Write the content from offset 0 in full and `fsync`.
6. Truncate the file to the exact new length and `fsync`. The final bytes equal the printed payload, as today.
7. Release the lock.

What a reader sees: before step 5, the old file; during the write call itself, possibly a mix of old and new bytes (the one invalid moment); after the write and before the truncate, the new document plus trailing spaces (valid); afterwards, the exact new file. Cooperating readers (the observer and the watcher) take a shared lock for the read and retry once after 250 ms on a busy lock or a parse failure, so they never accept a mix (FR-028). A reader that does not lock, including a person's Orca tab, can see the mix for the length of one write call and shows the next state at the next change event. A crash during step 5 leaves a damaged `latest.json` and a complete `latest.json.bak`; the next run rewrites the file, and until then readers report it unreadable.

The cost of decision A, stated plainly: the rename swap guaranteed that no reader ever sees a half file, and the in-place write narrows that window but cannot remove it. `_trim_history` never removes `latest.json` or `latest.json.bak`, and removes leftover backup temp files older than the retention (FR-031). The timestamped report pair is not part of this decision (D9, Phase A2). The code and documents that say "by rename" are listed in section 8.
Rejected: keeping the rename swap (the owner decided otherwise); a hard-link backup (shares the inode); truncate-then-write (an empty file for the whole write); a reader fallback to `latest.json.bak` (it hides a failed run behind old data; a person can read the backup by hand).

<!-- Source: Base (original, modified): new decision D12 from owner decision OD-1 option (b) of 2026-12-04; key design worked out in the design stage -->
**D12. Ask coverage is part of the sweep JSON (OD-1, option (b)).** Today the JSON has no coverage key, so the relay re-reads the Markdown report and also inspects unscanned sources (E33). Recommended: `to_json` adds one top-level key (additive, `schema_version` stays 1, E34):

`ask_coverage`: `{"complete": <bool>, "unknown_rows": [<row_id>, ...], "unscanned_sources": [<source name>, ...]}`

`unknown_rows` holds the sorted ids of rows with `ask_coverage_unknown`; `unscanned_sources` holds the sorted names of unscanned sources that start with `claude project ` or `transcript `; `complete` is true only when both lists are empty. This is the verdict the relay derives today: the report prints the marker exactly when `unknown_rows` is not empty, and the relay's source test is the second list. So a parity test can compare the old text-based verdict with the new field over the existing fixtures (FR-029). `asks.relay.coverage_unknown(payload)` uses `ask_coverage.complete` when the key is present and well formed, and falls back to today's logic (report text and sources, failing open) when the key is absent, so an older sweep still works; a malformed value counts as unknown (FR-030). `COVERAGE_MARK` stays only for that fallback. Effect: the relay no longer needs the Markdown report to decide coverage, which is the precondition for Phase A2.
Rejected: a coverage line only in the Markdown (status quo); a new schema version (the convention for added keys is "additive, schema_version stays 1"); computing coverage inside the watcher (a second implementation of the same rule).

## 4. Functional requirements

<!-- Source: Base (original, modified): FR-001, FR-002, FR-003, FR-005, FR-010 and FR-011 rewritten for the gate rule, one producer and health; FR-015 to FR-025 added from Variants A and C and Round 3 per Changes #2 to #6, #9, #11, #13, #15, #17, #20 -->
| ID | Requirement | Acceptance check |
|---|---|---|
| FR-001 | The change check is one function behind `superclaude coord-watch tick` (PROPOSED). It never runs a sweep and never starts a model or an agent. When the precheck hosts it, it runs on the payload `check()` already holds. | Fake sweep: the watcher calls it zero times; called once per `check()` when hosted. |
| FR-002 | When hosted, the exit code depends on asks only (E5); the catch-all writes `error`; under 45 s remaining the step skips with `skipped_time`. | Every (asks, step outcome) pair gives today's code. |
| FR-003 | Equal fingerprints on consecutive complete ticks and no new decision: no send, no stdout, no report; only the state file's tick stamp, outcome and `recent_ticks` change. | Fake sender: zero calls; state diff limited to those fields. |
| FR-004 | At most one change wake per tick, listing every change; the body holds at most 20 change lines plus "and N more". | Two changed rows: one send; 100+ changed rows: bounded body. |
| FR-005 | The pending event is written atomically with the baseline before the first send; the baseline and `seq` move only after `ok: true` (D8). | Refused send: baseline unchanged, next tick resends the same id and payload; crash injected before and after each write and send. |
| FR-006 | A new decision or a new row wakes on first sight, complete or partial scan. | Fixture: one wake. |
| FR-007 | Unreadable tick or `input_unusable`: no wake, no baseline move, counted toward health. | Fake input `(None, reason)` and each D6 validation failure. |
| FR-008 | Health limit reached in unreadable ticks: one `watch_degraded` wake; one `watch_recovered` on the next complete tick. | 4 unreadable plus 1 complete: 2 wakes. |
| FR-009 | Never calls `orchestration check` (E10); the sweep allowlist stays 12; `coord_watch` has its own allowlist of one `orchestration send` template, with no `check`, `terminal send` or `automations` argv. | Grep test; `tests/sweep/test_probes_allowlist.py`; recorded argv. |
| FR-010 | The watcher writes only its state file, lock, `recover` quarantine copy and a bounded cron log; when hosted, the ask store, run ledger and `<root>/.dev/sweeps/` writes stay the net's own. | Temporary HOME and root; patched file calls record written paths. |
| FR-011 | Every finished tick stamps `last_tick_at` and outcome; `coord-watch status` reads lock-free, prints the state path it read, and flags a stamp past the health limit (55 minutes until OD-2). | Stale-stamp test; status under a held lock. |
| FR-012 | The coordinator handles `[SWEEP-CHANGE]` per sections 6 and 8. | Contract pin test. |
| FR-013 | The wake body has no file path and no "complete" wording. | Formatter test. |
| FR-014 | With the watcher or the ask net lapsed, the coordinator runs its pass on each wake or timeout. | Contract pin test. |
| FR-015 | `latest.json` input is validated as in D6. | One fixture per rule, each `input_unusable`. |
| FR-016 | `bind`/`set-run` record the binding; `set-run` is idempotent (Edit 7). | Re-run keeps epoch, baseline, pending; Run change needs migration. |
| FR-017 | `send_refused` and `run_mismatch` show in `status` (Edit 7). | Refused-send and Run-change fixtures. |
| FR-018 | Per-row confirmation (section 5). | T-C, T-J. |
| FR-019 | Terminal-ask rows keep presence and frozen fingerprints (section 5). | T-I. |
| FR-020 | State recovery rules (section 5). | Missing, corrupt, wrong-version, oversize fixtures. |
| FR-021 | No scheduler hookup until LC1, LC2 and LC10 pass (D1, D2a). | Rollout checklist. |
| FR-022 | An overlapping tick exits with a distinct skip code (PROPOSED) and changes nothing. | Hold the lock, run tick. |
| FR-023 | Urgent ask relays never wait behind a general event (D8). | Pending event plus a new ask: the relay goes on its own path. |
| FR-024 | `bind` seeds the baseline silently except outstanding decisions. | 100-row bind: one `bootstrap` event of outstanding decisions only. |
| FR-025 | A fingerprint-profile version bump re-baselines silently. | Zero sends, new baseline. |
| FR-026 | `_publish_latest` rewrites `latest.json` in place with the protocol of D11 (lock, backup, pad, write, truncate); after the first run its inode never changes; its final bytes equal the printed payload; `latest.json.bak` equals the previous content. | Inode equal before and after a run; content equals stdout; backup equals the old bytes; shorter, longer and equal-length payloads. |
| FR-027 | A failed lock (not free after 2 s) or a failed backup leaves `latest.json` untouched and gives one stderr line; the exit code is unchanged. | Fault injection: lock held by another process; backup write fails; old bytes intact. |
| FR-028 | A cooperating reader never accepts a torn file: it takes a shared lock, retries once after 250 ms on a busy lock or a parse failure, then reports `unreadable`. | Stress test: 1,000 rewrites against concurrent reads; zero accepted torn parses. Crash injection after the backup and after the write but before the truncate. |
| FR-029 | The JSON has a top-level `ask_coverage` key with `complete`, `unknown_rows` and `unscanned_sources` (D12); `schema_version` stays 1. | Key pin test; parity with the report-text verdict over the existing fixtures. |
| FR-030 | `asks.relay.coverage_unknown` prefers `ask_coverage.complete` when present and well formed, falls back to the report text and sources when absent, and counts a malformed value as unknown. | Four fixtures: true, false, absent, malformed. |
| FR-031 | `_trim_history` never deletes `latest.json` or `latest.json.bak` and removes backup temp files older than the retention. | Trim test with fresh and old temp files. |

## 5. State and fingerprint

<!-- Source: Base (original, modified): worktree identity named and `report_path` and terminal-ask handling added, merged per Change #12 (Variant A section 4, Round 2 D5) -->
**Included** (per row, keyed by `row_id`, from `sweep/report.py` `to_json`): `class`, `waiting_kind`, `rule`, `policy`, `person_started`. Top level: the `row_id` set, the ids under `waiting`, and the worktree identities in `worktrees`, keyed by `path`. A worktree's `removable` flag and branch are included only if LC3 shows them quiet; `uncommitted` flips are excluded. Phase B adds `merged_pr` and `claim_without_worktree`.

**Excluded:**

| Field | Reason |
|---|---|
| `observed_at`, `collected`, `sources[].age_seconds` | Change every tick. |
| `evidence`, `notes`, `detail` | Free text with times and excerpts; excluding `detail` is a judgment, UNVERIFIED. |
| `safe_to_close.*` | Flipped 4 times in T2, 3 on a cut read (E16). |
| `summary.*`, incl. `bound_reached` | Derived counts; move when a dispatch is added (E16). |
| `sources[].name` | Per-dispatch names (E16); coverage is D7's job. |
| `safety_net` | Time-based; the net's own health rule covers it. |
| `report_path` | A new path every tick (E13). |
| `asks` | Relayed once by the ask relay ("One ask, one relay", S14). |

<!-- Source: Base (original, modified): profile version rule added per Change #12 (Variant A section 4) -->
**Canonical form.** Per row, included fields as JSON with sorted keys, separators `,` and `:`, UTF-8, absent as `null`, sets as sorted lists; row hash SHA-256. Tick fingerprint: SHA-256 over sorted `row_id:row_hash` lines plus top-level sets, shown as 16 hex characters (the T2 form). Identity and state stay apart, so a wake names the rows that changed. The fingerprint profile has a version; a version bump re-baselines silently (no wake).

<!-- Source: Base (original, modified): binding, epoch, pending and counters added per Changes #4, #5, #6, #11, #15 (Variants A and C section 4) -->
**State fields** (all PROPOSED). `version`; binding `{run, root, handle, epoch, set_at}` and the state path; `delivered_fingerprint`, `delivered_rows`, `delivered_decisions`; `pending` (one slot: `event_id`, `seq`, payload, `supersedes`, `duplicate_possible`, `first_tried_at`, attempts); per-row candidate state (value, first observation time, agreeing count, unread-tick count); `seq`; `last_tick_at`, `last_complete_tick_at`, `last_outcome`; `consecutive_unreadable`, `send_refusals`, `degraded`; `recent_ticks`.

<!-- Source: Variant C section 4 (write and recovery rules, bounds), merged per Change #5; A's silent re-baseline rejected -->
**Writes and recovery.** Same-directory temporary file, private permissions, file fsync, atomic replace, directory fsync; the lock inode is never replaced. Missing state requires `bind`/`set-run`, never a silent empty baseline. Invalid state (wrong types, duplicate keys, unknown version, binding mismatch, oversize) is kept unchanged and reported as a state error. An explicit `coord-watch recover` (PROPOSED) keeps a quarantine copy, starts a new epoch and sends one capped full-current-state `bootstrap` event; earlier events may replay, so state loss cannot promise duplicate suppression. Bounds: state file 8 MiB, 100 `recent_ticks` records, a bounded cron log; a reached bound reports degraded or full-resync status, never silent deletion (D8).
Rejected: A's silent re-baseline after state loss, which can hide a completion or a merge.

<!-- Source: Base (original, modified): B's snapshot-level 2-tick rule replaced by per-row confirmation, merged per Change #11 (Round 3 INV-007, C amendment; C-N2) -->
**Per-row confirmation (hysteresis).** New rows and new decisions count on first sight. A class change or a disappearance is confirmed by two consecutive eligible agreeing observations in which that row's own source was read, the second at least 4 minutes after the first by `observed_at`.

- A tick that did not read the row neither advances nor resets it; an unknown source mapping counts as not read. A contradictory eligible observation resets the candidate.
- A row counts as read unless a Run-level worker-list source of its Run, or a source naming its dispatch id, contract path or worktree path, is unscanned. Source names embed these keys (`orca worker-show {dispatch}`, `contract {obs.dispatch}`, `git status {path}`, `orca worker-list {run} page {number}`, read in `probes.py` in Round 3); `to_json` has no row-to-source link. A test pins the formats, and the mapping must cover every discovery and row source, including transcript-only rows.
- A disappearance needs positive proof that discovery covering the identity completed. A confirmed disappearance wakes on its own, worded "gone from the sweep", never "dead" (WC-16: "A missing heartbeat is absence, never death").
- Counters advance only on a newer distinct observation; two ticks reading one `latest.json` count once. The 4-minute floor stops a `/sc:sweep` or `relay --send` run, which also rewrite `latest.json`, from counting seconds later.
- Six unread ticks for a row give `stuck_partial` (D7); unrelated unread sources do not block other rows.

Latency cost: up to one tick (about 5 minutes) for a class change or disappearance.

<!-- Source: Variant C, Round 3 INV-014 amendment (A and B agreeing), merged per Change #13 -->
**Terminal-ask rows.** A `terminal_ask` row is in the JSON `waiting.a` (E25) and is also relayed as `[ASK-RELAY]`, so it must not wake twice. Every row keeps its presence in state. During `terminal_ask` its comparison fingerprint is frozen and ask-derived decisions and class moves are suppressed; on leaving, an announced row is compared with its pre-ask fingerprint. A row first seen in `terminal_ask` is recorded silently and gets one deferred discovery notice on leaving, compared from its first non-ask fingerprint; if it disappears first, there is no `row_gone`. Entering or re-entering an ask alone never creates discovery or disappearance.

<!-- Source: Base (original, modified): decision-id limit added per Change #14 (Round 2 D2, Round 3 A-002) -->
**First-time outstanding decision.** `decisions_now - delivered_decisions`, if non-empty, wakes this tick with no hysteresis (terminal-ask rows excepted). An id leaves `delivered_decisions` only after a confirmed disappearance, so a decision that returns wakes again. Decision ids are row ids (`models.py` declares `waiting_a` and `waiting_b` as row ids; Round 2 code read), so a second question on a row that stays waiting is invisible. The design stage either adds a stable decision token (field UNVERIFIED, needs a code read) or accepts the limit (section 1 (f)); a row id is never called a decision id. Row ids may churn: new rows and decisions are primary, class change and disappearance secondary; a churned id costs a "gone from the sweep" and a "new row" wake, LC3 counts churn, and no fixed maximum of churn wakes is promised.

<!-- Source: Base (original, modified): split into unreadable versus input_unusable and run_mismatch per Changes #6 and #9 -->
**Could not read.** No payload, no rows list, or a lock timeout: unreadable. A `latest.json` failing D6: `input_unusable`. A Run differing from the binding: `run_mismatch`. In each case: no wake, no baseline move, the matching counter plus one, counted toward health. Never "no change". When hosted, the ask precheck keeps its fail-open exit 0.

## 6. Wake protocol

<!-- Source: Variant A section 5 (command with --from), merged into Base per Changes #6 and #16 -->
**Message.** `orca orchestration send --to run:<id> --type status --from <recorded coordinator handle> --subject "Sweep change" --body ... --payload ... --json`, under either host. `status` because a wait without it missed the wake 3/3 (E8); `escalation` is refused (E6). T0-cron delivered a `--payload` (E29); LC1 covers it from a precheck.

<!-- Source: Variant A section 5 (20-line cap), merged into Base per Change #16 -->
**Body.** First line `[SWEEP-CHANGE] <event_id>`, then one line per change (`<kind> <row_id> <from> -> <to>`), at most 20 change lines plus "and N more". No report path, no "complete" wording, never an ack line (E18).

<!-- Source: Variant C section 5 (id inputs, epoch) and Round 2 K6, replacing Base payload per Change #16 -->
**Payload** (field names PROPOSED except `source` and `version`, which T0-cron already sent). `source: coord-watch`, `version: 1`, `run`, `epoch`, `seq`, `event_id`, `kinds[]`, `changes[]` (`{kind, row_id, from, to}`), `coverage` (`complete` or `partial`), `snapshot_observed_at`, and on a replacement `supersedes` and `duplicate_possible`. No report path.

**Event id.** The first 16 hex characters of SHA-256 over root, Run, epoch, `seq` and the canonical change list. A retry of the pending event keeps its id and payload; a replacement gets a new id (D8). B's readable `<run>:<seq>:<fingerprint>` is dropped because it collides across a recovery epoch.

**Change kinds** (reserved now, PROPOSED): `new_row`, `new_decision`, `class_changed`, `row_gone`, `watch_degraded`, `watch_recovered`, `net_lapsed` (age-only), `merged_pr` and `claim_without_worktree` (Phase B), `bootstrap` (outstanding decisions after `bind`; full current state after `recover`).

**Asks stay separate** `[ASK-RELAY]` messages, recognized by their first body line. C's `[COORD-WATCH]` envelope is rejected because nesting breaks that recognition.

<!-- Source: Base (original, modified): recognition order kept; the message is a hint; throttle exemption added per Changes #16 and #18 (Round 2 K7, B refinement) -->
**Recognition.** In "Per type", the `[SWEEP-CHANGE]` clause comes after `[ASK-RELAY]` and before the ack-line and S9 clauses (Edit 3). The coordinator checks payload `source`, `version` and its own Run, never the sender. The message is a hint: the coordinator re-reads `latest.json` at once when fresh and scoped (else runs `/sc:sweep`) and acts under the state table. This read is not throttled, because the 5-minute bound applies only to the heartbeat sweep "The sweep.". A forged wake costs one read, never an action.

**S9 and acks.** The wake is never an ack line, never a stall proof (WC-10) and never sets S9; S9 comes only from its own trigger, seen in the re-read state.

<!-- Source: Variant C, Round 3 INV-023 wording (A withdrawing "ack a repeat with no pass"), replacing Base "Dedupe", merged per Change #17 -->
**Receiver: received and handled.** The coordinator records an event id as `received` in its run notes before `--ack` and as `handled` only after current-state processing succeeds, and resumes every `received` but unhandled event on each start, resume and later turn (exact text: Edit 4). Because an acked message is presumably not redelivered (UNVERIFIED), this start-up rule, not replay, is the real guard. A `supersedes` chain covers earlier work only when every retained obligation is processed. An outward action whose destination cannot dedupe is reported as uncertain, never promised exactly once. Variant A's rule "ack a repeat with no pass" is withdrawn.

<!-- Source: Base (original, modified): delivery claim narrowed per Changes #15 and #21 (INV-024) -->
**At least once.** Persist, send, then advance the baseline and `seq` only on `ok: true` (D8). A crash between send and write gives a duplicate, never a loss. Accepted means stored, not read; an unread delivery replays to the next wait (E8), so a delivered event is never re-sent. The claim is G2. An `ok: true` for a wrong or stale handle without delivery would lose the change; LC1 decides whether that can happen.

## 7. Failure modes

<!-- Source: Base (original, modified): rows updated for always --from and one producer; rows from Variants A and C and Round 3 added per Changes #5, #6, #9, #10, #20 -->
| Failure | Required behavior | Basis |
|---|---|---|
| Send refused (`no_active_sender_terminal`, stale handle) | Keep pending event and baseline; retry next tick under the same id; two in a row give `send_refused`; the coordinator re-runs `set-run`. A silent accept of a wrong handle would lose the change (LC1 decides). | Measured for cron (E7); precheck UNVERIFIED (E9) |
| Input Run differs from the binding, or `latest.json` unusable | `run_mismatch` or `input_unusable`, no wake, counted toward health; under N1 a mismatch can occur with a correct binding, so it blocks Phase A (D2a). | Code (E28, D6); frequency is LC10 |
| Wait lacks `status`, or coordinator mid-turn | Wake waits unread and Orca replays; no resend; LC4 checks the live wait. | Measured 3/3 (E8) |
| Coordinator dies between `received` and `handled` | The next start, resume or turn re-runs the event (section 6). | Design rule; crash tests |
| Precheck hits 120 s | Orca skips (fail-closed); the step hard-skips under 45 s remaining (`skipped_time`); the sweep may use 110 s (E22). | Code (E5, E22); researched (E10) |
| Watcher step raises in the precheck | Catch-all writes `error`, counted toward health; exit code unchanged. | Design rule |
| Crash between send and write | Duplicate, deduped by event id. | Design rule |
| Orca runtime down | Unreadable tick; the coordinator's wait fails too; the first complete tick after recovery compares with the delivered baseline. | Researched, not measured |
| Ask net deleted, disabled, Orca closed, or never installed | Shown by both status reads on every start, wake and timeout ("no input" if never installed); the coordinator runs its pass on each wake or timeout and reports; reinstall only with the owner's go. | Contract ("A lapse shows"); E21 UNVERIFIED |
| Watcher dead (cron line removed, step never runs) | No wakes. Discovered at the next coordinator start, wake or timeout through `status` (worst case in D10). An independent stale alarm is an owner-gated open item. | D10 |
| State missing, invalid or oversize | Missing: `status` says to run `bind`/`set-run`. Invalid: kept unchanged, state error reported, explicit `recover` (section 5). | Design rule (C) |
| Partial sweep | D7 rule; a row unread for 6 ticks gives `stuck_partial`. | Measured with old cap (E15); current rate UNVERIFIED |
| Flapping field | Excluded, plus per-row 2-observation confirmation; a cooldown only if LC6 shows flapping. | Measured (E16) |
| Most rows "could not determine" | Class wakes catch little; new rows and decisions still wake. | `DECISIONS-2.md` ("99 of 100"), issue 766 |
| Pending ask with a delivered relay | The coordinator's own 15-minute reminder from its run notes; the store will not re-relay (E24). | Code (E24) |

## 8. Contract and doc changes

<!-- Source: Base (original, modified): edit set rewritten with exact replacement text from Variant A section 7 items 1 to 3, Base section 8 and Round 2 K7 (A and B), with Round 3 wording for INV-001, INV-016, INV-020 and INV-023, merged per Changes #6, #8, #17, #18 -->
Files: `src/superclaude/core/WORKER-CONTRACT.md` (synced core file: `make sync-dev`, `make verify-sync`; never stage `.claude/`) and `docs/designs/orchestrator-mode.md`. This spec edits neither. Rules: the outside job is "the sweep report" or `superclaude sweep run`, never "The sweep." (the coordinator's heartbeat sweep, which `/sc:sweep` "does not replace"); the 5-minute bound on "The sweep." stays, because the wait includes `heartbeat`.

**Edit 1. `### WC-16. Coordinator loop`, trigger sentence (both files).** Replace "On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, runs `/sc:sweep` and reads its report before it acts." with:

> On every coordinator wake, and on a wait timeout only while a worker runs, an outside job is lapsed, a deadline in its run notes is due or a pass skipped by the 5-minute bound is waiting, at most once every 5 minutes, the coordinator runs "The sweep." under `### Liveness supervision` unchanged and, in the same pass, reads the sweep report `latest.json` when it is fresh and scoped to its Run, else runs `/sc:sweep` and reads its report, before it acts.

**Edit 2. `### WC-16. Coordinator loop`, scheduling sentences (both files).** In the contract, replace the sentences from "The coordinator keeps that pass scheduled while work remains." through "...or on one coordinator session staying open."; in the design doc, which has no exception sentence (E19), replace "The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler." In both files the new text is:

> No session schedules this pass, and the coordinator keeps no recurring prompt, `/loop`, Monitor or scheduled task for it in its session. Two jobs run outside every session and without a model: the ask safety net and the change watcher, both described under `### Liveness supervision`. Neither job runs "The sweep." or updates heartbeat records: the ask safety net relays open asks (S14) and publishes the sweep report, and the change watcher compares that report with the last state it delivered and sends one `[SWEEP-CHANGE]` wake only when something changed or a decision first became outstanding. Both re-create nothing by memory and depend neither on this pass, nor on a wait that expired, nor on one coordinator session staying open. Neither job decides anything: the classes stay those of WC-10, and the coordinator decides and acts.

This removes "keeps that pass scheduled"; a live recurring prompt still needs LC8.

**Edit 3. `### Liveness supervision`, "Per type" (contract).** Insert after the `[ASK-RELAY]` clause and before "a `status` carrying an ack line":

> a `status` whose first body line starts `[SWEEP-CHANGE]` is a change wake from the change watcher, accepted only when its payload `source` is `coord-watch`, its `version` is known and its `run` is this Run, and never judged by its sender; it is never S9, never an ack line and never a stall proof; the coordinator records its event id as `received` before `--ack`, reads the sweep report at once when it is fresh and scoped to this Run (else runs `/sc:sweep`), whatever the 5-minute bound on "The sweep.", acts under the state table, and records the event id as `handled` only after that processing succeeds; a payload that fails these checks is logged and shown to the person;

**Edit 4. `### Liveness supervision`, "The wait." (contract), receiver clause.** Add after the bullet "The coordinator handles every message in the batch and writes one run-notes line per message ID before it sends `--ack`.":

> - A `[SWEEP-CHANGE]` event id is recorded as `received` in the run notes before `--ack` and as `handled` only after current-state processing succeeds. On every start, resume and later turn the coordinator resumes every event that is `received` but not `handled`; unavailable evidence leaves it unhandled. A repeated event id that is already `handled` is logged and acked. A `supersedes` chain covers earlier work only when every retained obligation is processed. Outward actions use stable semantic action keys and durable completion evidence; an action whose destination cannot dedupe is reported as uncertain, never promised exactly once.

**Edit 5. `### Liveness supervision`, "The wait." (contract), wait and timeout rule.** Made only after LC7 passes and the owner confirms in chat (OD-2); until then the contract keeps `--timeout-ms 300000` unchanged. Replace `--timeout-ms 300000` in the wait command with `--timeout-ms <T>` and add:

> - The timeout T is the smallest of 2700000 (45 minutes), or 180000 (3 minutes) while any worker runs; the time to the nearest deadline in the run notes (S14 and S4 re-reports, the ack clock, the S9 deadline); and the time left in the 5-minute window of "The sweep." after a skipped pass. A timeout whose deadline is due runs the due action (ask or S4 re-report, ack step, S9 check) whatever the worker state, and a timeout re-armed for a skipped pass runs that pass whatever the worker state. The coordinator owns the 15-minute re-report of a pending ask from its run notes, keyed by ask id plus due occurrence and kept across restart; neither the ask safety net nor the change watcher re-reports a delivered ask.

**Edit 6. `### Liveness supervision`, "The sweep." (contract), timing.** Replace "After every wake or timeout, at most once every 5 minutes, the coordinator runs one sweep:" with:

> After every wake, and on a wait timeout only while a worker runs, an outside job is lapsed, a deadline in the run notes is due or a pass skipped by this bound is waiting, at most once every 5 minutes, the coordinator runs one sweep:

and add at the end of that paragraph:

> A pass skipped by the 5-minute bound re-arms the wait with the time left in the window. Reading the sweep report for a validated `[SWEEP-CHANGE]` wake is not bound by this limit.

**Edit 7. `### Run rule` (contract), `coord-watch set-run` clause.** Add after the bullet "After every restart or resume the coordinator runs `run-current` first and rebinds...":

> - After every `run-current`, restart, resume or `run-use`, the coordinator runs `superclaude coord-watch set-run` in its own terminal before its first wait. The command is idempotent: the same root and Run keep the watcher's epoch, baseline, pending event and receiver progress and update only the sender handle; a real Run change needs explicit migration that keeps unresolved old-Run work. Two refused sends in a row set outcome `send_refused`, and an input Run that differs from the binding sets outcome `run_mismatch`; `superclaude coord-watch status` reports both as lapses.

**Edit 8. `### Liveness supervision`, new block "Change watcher (issue 757)" after "Ask safety net (issue 980, decision 4)" (contract).**

> **Change watcher (issue 757).** A model-free job, `superclaude coord-watch tick`, compares each sweep report of the ask safety net with the last state it delivered and sends one `status` wake whose first body line is `[SWEEP-CHANGE] <event id>` when a row changed, appeared or is gone from the sweep, or a decision first became outstanding. It is bound with `superclaude coord-watch set-run` (see "Run rule"), never runs a sweep of its own and never decides anything. Its health is shown by `superclaude coord-watch status`, which the coordinator reads beside `superclaude asks net-status` on every start, wake and wait timeout; a lapse is reported to the person, and reinstalling it needs the owner's go.

One host sentence is added, chosen by LC1 and LC2: either "It runs inside the precheck of the ask safety net, which keeps its asks-only exit code." or "It runs from one owner-approved crontab line."

**Edit 9. "Ask safety net (issue 980, decision 4)", bullet "A lapse shows." (contract).** Replace "Every coordinator start and wake runs `superclaude asks net-status`" with "Every coordinator start, wake and wait timeout runs `superclaude asks net-status` and `superclaude coord-watch status`". The net's own behavior is unchanged in Phase A.

**Phase C edits (contract, later).** One WC-16 sentence that a finished `/sc:implement` is noticed through `worker_done` and the change watcher, not a session watcher (Variant A section 7 item 5), made only after OD-4 is answered; and one sentence that bounds every coordinator `orca terminal` read with a timeout, its value set in the design stage, with a test.

**Doc and code edits for D11 and D12 (no contract text).** Found by search; the design stage re-reads each one.

- Code and comments that say "by rename": the module docstring and `_publish_latest` in `src/superclaude/cli/sweep/commands.py`; the header comment and `_read_bytes` in `src/superclaude/cli/observe/sweepfile.py` (shared lock and retry); the `_read_sweep` docstring in `src/superclaude/cli/observe/collector.py` (the cache key still works, the sentence "a new run gives it a new inode" becomes false).
- Documents: `src/superclaude/commands/sweep.md`; `src/superclaude/core/HOW-WE-WORK.md` ("swaps the same JSON onto `latest.json`"), which is a core file that must be copied byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and has its level table copied into `src/superclaude/core/CLAUDE.md`, both checked by tests (project CLAUDE.md); `docs/user-guide/observer.md` ("by rename, so the observer never reads a half file"), `docs/user-guide/cli-groups.md`, `docs/user-guide/commands.md`, `docs/user-guide/orchestrator-mode.md`.
- Tests that pin the rename swap: in `tests/sweep/test_cli_contract.py` the tests whose names contain "swapped_in", "swap" and "renames_a_complete_temp_file" and the stale-temp tests; in `tests/sweep/test_readonly.py` the tests that say a run "adds exactly one report and changes nothing else" and the no-temp-file tests; `tests/observe/test_sweepfile.py` and `tests/observe/test_collector.py`; `tests/asks/test_asks.py` for coverage; `tests/sweep/test_report.py` for the "every key present" pins that must gain `ask_coverage`.
- Not changed: `sweep/probes.py` (`ALLOWED_ORCA` stays 12 templates), the classification, and the timestamped report pair (until Phase A2).

<!-- Source: Variant A section 8 (re-derived pins) and Round 2 K7 (sentence-level parity), merged per Change #18 -->
**Tests.** `tests/skills/test_worker_contract.py` pins 'The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep"', which Edit 2 removes; replace it with phrases of the new texts, derived from the file (`accuracy-check.md` row 11: old pins moved), and add pins for Edits 3 to 9. The sentence-level parity test:

> For each sentence that Edits 1 and 2 put into `### WC-16. Coordinator loop`, one test asserts that the sentence appears verbatim in both `src/superclaude/core/WORKER-CONTRACT.md` and `docs/designs/orchestrator-mode.md`, and that "keeps that pass scheduled" and "Phase 1 adds this duty, not a scheduler." appear in neither. The whole paragraphs are not compared, because they already differ (E19).

## 9. Verification plan

<!-- Source: Base (original, modified): offline tests T-A to T-G kept; T-H to T-N added from Variants A and C and the invariant probe per Change #22 -->
**Offline tests** (fixtures, fake sweep and fake sender; no live Orca):

- T-A determinism under shuffled keys. T-B each excluded field changed, fingerprint unchanged.
- T-C first-time decision, partial and unreadable sequences; per-row confirmation with a chronically unscanned source, a second snapshot under 4 minutes, two ticks on one observation (counted once), 6 unread ticks (`stuck_partial`).
- T-D refused-then-accepted send; pending-slot crash injection before and after each write and send; replacement with `supersedes`; empty recomputed list with and without retained obligations.
- T-E exit-code table and one sweep per `check()` when hosted; `error` from the catch-all; `skipped_time`.
- T-F write confinement (FR-010), state recovery, size bounds.
- T-G allowlist 12, the `coord_watch` send allowlist, contract and design-doc pins, sentence parity, `make verify-sync`.
- T-H receiver crash tests around the `received` write, state read, outward action, `handled` write and batch ack, with supersession and mixed message types.
- T-I terminal-ask fixtures: running to ask to running; first seen in ask, then disappearance; re-entry.
- T-J source-name format pin (`probes.py`).
- T-K empty and zero-row snapshots (zero rows is valid and yields "gone from the sweep" after confirmation).
- T-L 100+ rows: bounded body, `bind` seeding, `recover` event.
- T-M every D6 rule; `run_mismatch`; `send_refused`.
- T-N wait-rule sentence pins.
- T-O in-place publication: inode kept across runs; shorter, longer and equal-length payloads; backup content; lock held by another process; backup failure; crash injected after the backup, after the write and before the truncate; the temp-file cleanup (FR-026, FR-027, FR-031).
- T-P reader protocol: 1,000 rewrites against concurrent shared-lock readers and zero accepted torn parses; a non-locking reader may fail to parse and must report `unreadable`, never a wrong state (FR-028).
- T-Q ask coverage: parity of the JSON field with the report-text verdict over the existing fixtures; the four relay fixtures (true, false, absent, malformed); the key pin (FR-029, FR-030).

<!-- Source: Base (original, modified): LC list renumbered and extended to LC1 to LC10 from the invariant probe and Round 3, merged per Changes #2, #3, #8, #21, #22 -->
**Live checks.** Each is a separate owner-gated step approved in chat before it runs. None was run for this spec.

| LC | Check | Gates |
|---|---|---|
| LC1 | From a precheck on a scratch Run, send a `status` with `--from` and `--payload`; record whether a waiting `check --wait` woke; send once with a wrong handle (refused or silent accept). | D1; `send_refused` (D3) |
| LC2 | Timing run: 20 or more precheck runs with the step; maximum reported; hard skip under 45 s and `skipped_time` confirmed. | D1 |
| LC3 | Repeat T2 live: 6 quiet ticks, 6 equal fingerprints; count row-id churn; check worktree `removable` and branch. | Section 5 |
| LC4 | A coordinator handles one `[SWEEP-CHANGE]`, including payload visibility. | Edits 3, 4 |
| LC5 | Repeat T3 for a 5-minute tick. | OD-2 |
| LC6 | Turns and wakes an hour, busy and idle. | Saving claim; cooldown |
| LC7 | One real 45-minute `check --wait` in the coordinator's harness mode. | D5; Edit 5 |
| LC8 | Retire the in-session prompt; restart or notify running coordinators with a confirmed re-read. | Unchanged-tick claim |
| LC9 | Scheduler persistence across a workspace restart. | Release gate |
| LC10 | Count `scope.runs` over at least 12 net ticks, read-only. | D2a |
| LC11 | Open `latest.json` in an Orca tab, run `superclaude sweep run` twice, and record whether the tab shows the new content without being closed. Also open it in the observer during a run. Needs only a sweep run, no scratch Run. | D11; the owner's reason for decision A |

<!-- Source: Variant A section 9 (8-step rollout), merged with the gates per Change #23 -->
**Rollout order.** Phase A code, tests and edits go through a PR with `/sc:pr-submit --monitor 3`, with no live action. Every later step is a live action and none runs before the owner's go in chat:

1. Install the ask net if absent (`superclaude asks install-net --workspace <selector>`, "The first creation needs the owner's go in chat"), then `asks net-status` (OD-3).
2. Run LC10, LC1 and LC2; stop and report if no host remains (D1, D2a).
3. Run `coord-watch bind` and `set-run` in the coordinator terminal.
4. Hook the step into the chosen host; for cron, keep a crontab copy before and after (OD-3).
5. Run LC3 and LC4.
6. Run LC5 and LC7; with OD-2, make Edit 5.
7. Retire the in-session prompt (LC8) and, after OD-4, the implement-finished watcher.
8. After a week, compare turns an hour with M1 (1.6 to 5.4) and run LC6; check LC9 at the next workspace restart.
9. LC11 any time after D11 is built and before anyone relies on an open tab. It does not depend on steps 1 to 8.

## 10. Open items, contradictions and owner decisions

<!-- Source: Base (original, modified): items kept and updated; item 3 restated as OD-1; item 7 restated as OD-4; items 9 to 12 added per Change #24 -->
**Open items and contradictions.**

1. Cadence: the issue body says a 5-minute cron and 15-minute health; the 2026-11-24 comment and `DECISIONS-2.md` say 25/3/45/55 minutes ("All approved"); the contract still says `--timeout-ms 300000`. This spec keeps the 3 and 45 minute waits as approved, applied only after LC7 and OD-2, and proposes the 5-minute tick with 15-minute health in place of 25 and 55, with `status` on 55 until OD-2.
2. In-session prompt: 10 minutes (issue body) versus 11 (2026-12-03 comment); later "every 30 minutes" for a narrowed one. Retiring it is an owner action outside the repo (LC8).
3. "No new report file" on unchanged ticks conflicts with the ask net publishing a report and `latest.json` every 5 minutes (E13), which the ask relay reads for the cut-tail mark (E23) and the observer reads. Owner decision OD-1 (D9); C's literal reading stands as a dissent until then.
4. "A third unscanned" (E15) and the 50-read cap predate sized shows (E14).
5. T0b tested a wait without `status`; the contract wait includes it. The live session's wait is unknown (LC4).
6. Units differ: 327,000 to 470,000 cache tokens per empty turn (`results.md`) versus about 56,000 "units" per average turn (`DECISIONS-2.md`); do not compare.
7. "New worker result": the sweep does not read `result.md` (E20); whether a new contract file changes a row is UNVERIFIED (OD-4).
8. `orca_send` has no `--from` (E6); every watcher send uses it (D3); whether a precheck can send at all is LC1.
9. Whether Orca runs a precheck while the same automation's previous paid run is active is unmeasured; a skipped precheck is a missed tick.
10. Silent acceptance of an unknown handle (Orca issue 13363, cited by Variant A) is UNVERIFIED; LC1 decides.
11. Snapshot polling cannot see transitions that begin and end between ticks (Variant C).
12. The independent stale alarm has no channel yet (D10).
13. Sweep modularity: `sweep-modularity-evaluation.md` (same folder) answers YES, a refactor is needed, as the sub-issue "Sweep Engine" that the owner files. Its effect on D1, WP5 and WP6, Phase A2, Phase B and Phase C is in section 8 of that file.
14. Decision A trades the rename swap's guarantee that no reader sees a half file for a visible tab (D11). The window is narrowed and closed for readers that lock; it is not closed for a viewer that does not.

<!-- Source: Base (original, modified): owner decisions OD-1 to OD-6 added from the Round 3 resolutions of A, B and C, per Change #24 -->
**Owner decisions.** Each is answered in chat; none is assumed by this spec.

- OD-1. ANSWERED 2026-12-04 by the owner: option (b). Ask coverage moves into the sweep's own JSON output (D12) in Phase A; the timestamped report pair is handled in Phase A2 (OD-7).
- OD-2. Cadence. Confirming the 5-minute tick and 15-minute health (after LC5) moves `status` from 55 to 15 minutes; declining keeps 55. Confirming the 3/45 waits (after LC7) makes Edit 5; declining or a failed LC7 keeps 300000 ms and withdraws the idle-saving claim.
- OD-3. Live go. The ask-net install lets LC10, LC1 and LC2 run; the crontab line or precheck hookup turns the watcher on; retiring the in-session prompt (LC8) makes the unchanged-tick claim possible. Without each go its step does not run.
- OD-4. "New worker result". "`worker_done` covers it" (once shown): no field is added. "Narrow it": the criterion is rewritten as stated. "Add a result revision": a structured revision is added to the shared collector with fixtures.
- OD-5. Paid ask schedule. "Separate issue": this issue leaves the net as is. "Last phase here": a phase moves asks into the watcher with a tested handover keeping S14 deadlines.
- OD-6. Merged-PR credential. A scoped read credential in the scheduler's environment unblocks Phase B's merged-PR check; without it `merged_pr` stays reserved and unbuilt.
- OD-7. Where Phase A2 (no new timestamped report on a quiet tick) is built. "In this issue": a flag on `sweep run`, built after D12. "In the Sweep Engine": it becomes the engine's publication policy and waits for that sub-issue. The owner's decision on filing the sub-issue settles this; without a filed sub-issue the first answer applies.

<!-- Source: Base (original, modified): D4's three phases set out as a table with Variant A and C scope items, per the merge instruction -->
### Phases

| Phase | Delivers | Gates |
|---|---|---|
| A | `coord-watch` verbs (`tick`, `bind`, `set-run`, `status`, `recover`, PROPOSED), fingerprint, state, pending event, wake; Edits 1 to 4 and 6 to 9; Edit 5 after LC7 and OD-2; `latest.json` in place with backup (D11); `ask_coverage` in the sweep JSON and the relay preferring it (D12) | LC1, LC2, LC10 before hookup; LC3, LC4 after; LC11 for D11; OD-3. D11 and D12 do not wait for the watcher or for the Sweep Engine |
| A2 | No new timestamped report pair on a quiet tick (D9) | D12 built; consumers of `report_path` checked; OD-7 |
| B | Merged-PR and claim-without-worktree checks with the reserved kinds | OD-6; read seam scoped to `IronbellyOrg/IronClaude` |
| C | Timeout on every coordinator `orca terminal` read; drop the implement-finished watcher | OD-4; watcher location UNVERIFIED |

<!-- Source: Base (original, modified): new list per the merge instruction, from the Round 3 fatal-flaw conditions of A, B and C and the invariant probe gates -->
### What the design stage must produce next

1. The `coord_watch` module layout, verbs, flags and exit codes (each PROPOSED name confirmed or replaced), and how `asks relay --check` calls the step if it hosts it.
2. The state schema with types, the lock protocol, the write sequence and the `recover` flow.
3. The row-to-source mapping from `probes.py`, including transcript-only rows, with pinned source-name formats.
4. The stable decision token: a named field after a code read, or the accepted limit.
5. The pending-event and receiver state machines, and the run-notes format for `received` and `handled`.
6. Edits 1 to 9 checked against the current contract and design doc, and the re-derived pins.
7. A test list mapped to FR-001 to FR-025 and T-A to T-N.
8. A runbook for LC1 to LC11, each with its pass rule and the owner's go named.
9. The worst-case lapse-report time, and the stale alarm design if the owner wants one.
10. The code-level design of the in-place protocol (D11): the helper names, the lock timeouts, the pad and truncate edge cases, and the one reader function shared by the observer and the watcher.
11. The `ask_coverage` key (D12) with its parity test, and Phase A2: the flag, or its hand-over to the Sweep Engine (OD-7).
12. The effect of the Sweep Engine sub-issue on D1 and the packages WP5 and WP6, once the owner has decided whether to file it.

