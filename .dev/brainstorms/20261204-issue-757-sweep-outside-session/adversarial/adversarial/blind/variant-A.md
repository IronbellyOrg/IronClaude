# Spec: run the coordinator sweep outside the session and wake it only on change (issue 757)

Status: requirements, no code; origin/integration 55fb2a574, read 2026-12-04. `results.md` and `DECISIONS-2.md` are under `.dev/issues/757/worker-brainstorm/risk-tests/` (live tests of 2026-11-24, not re-run). Anything not in the sources is marked UNVERIFIED.

## 1. Summary and goals

- Build one model-free job, `superclaude coord-watch tick` (new; no `coord_watch` code exists), run by system cron. It reads the sweep snapshot the ask safety net already refreshes every 5 minutes, compares it with the last state it delivered, and sends one Orca `status` wake only on a real change or a first-time outstanding decision.
- The ask net stays the only sweep producer, so there is one sweep per 5 minutes, not two.
- The job is a small framework: a fixed detector interface, per-detector fingerprints, one state file. Sweep change, merged PR and claim without worktree (the owner's 2026-12-03 checks) are its first three detectors; a later check is one module and one test.
- Goals: no model turn, no wake and no coordinator-facing output on an unchanged tick; at-least-once delivery of each distinct change; "could not read" is never "no change"; WC-16, "Liveness supervision" and `docs/designs/orchestrator-mode.md` describe one division of duty.

## 2. Decisions

### D1. Scheduler and where it runs (Q1): hybrid, system cron for the watcher, the existing Orca automation for the sweep

- **Choice.** A crontab line runs `superclaude coord-watch tick` every 5 minutes, 2 minutes after the ask net (`2-59/5 * * * *`), with absolute paths, an in-process `fcntl.flock` lock and an outer `timeout -k`: the `cli/issue_watch/dispatch.py` pattern ("One cron entry runs a sweep", absolute paths, `fcntl.flock`, `LOOP_CAP_S`). `ironclaude-ask-net` keeps relaying asks and, as it already does, keeps `latest.json` fresh.
- **Rejected: the ask net precheck as the one job.** A precheck exit other than 0 "skips the run" and exit 0 starts the paid paid-tier agent (research section 3, `asks/net.py`). A precheck that sent wakes would exit 1 every tick, overloading "exit 1 ... a complete scan found nothing" (`asks/relay.py`). Its sender identity is UNVERIFIED.
- **Rejected: cron with its own sweep** (doubles 14 to 20 s and 54 Orca calls per tick, `results.md` T1) and **`/loop`, `CronCreate`, `Monitor`** (session-bound, "expire after 30 days and do not catch up", seed brief).

### D2. State source (Q2): `latest.json` is the input, an own state file is the baseline

- **Choice.** Input: `<coordinator root>/.dev/sweeps/latest.json`, which `_publish_latest` swaps by rename so "a reader never sees a half file" (`sweep/commands.py`). Baseline: a new file `$XDG_STATE_HOME/superclaude/coord-watch.json` with sidecar `coord-watch.lock`, written with `sweep.ledger.write_atomic` and `locked`, the pattern of `asks/store.py`. Env override `SUPERCLAUDE_COORD_WATCH_STATE`, mirroring `SUPERCLAUDE_ASK_LEDGER`.
- **Rejected: compare `latest.json` with its own history.** History is what was observed, not what was delivered; Alertmanager moves its log only after the send (research section 1), which is what at-least-once needs.
- **Rejected: the ask ledger.** Per-ask lifecycle and quarantine rule; sharing couples two schemas that change for different reasons.

### D3. Wake sender and identity (Q3): the cron process sends with `--from <coordinator handle>`

- **Choice.** The tick sends `orca orchestration send --to run:<id> --type status --from <handle>`. A new verb `coord-watch set-run`, run in the coordinator's terminal, records `{run, root, handle}` from `ORCA_TERMINAL_HANDLE`. Evidence: a cron send without a sender "FAILED 6/6 (`no_active_sender_terminal`); with `--from <coordinator terminal handle>` it succeeded 3/3" (codebase-context). The coordinator re-runs `set-run` whenever it re-runs `run-use` (`### Run rule`). Since the sender is the coordinator's own handle, the receiver checks payload fields, "never the sender" (`results.md`).
- **Rejected: the ask net's paid agent sends**, as `relay --send` does: one paid-tier run per wake (`asks/net.py` `MODEL_ARGS`).

### D4. Scope vs the 2026-12-03 owner addition (Q4)

| Item | In this issue | Why |
|---|---|---|
| Change wake from sweep facts | Yes | The issue's core |
| Merged-PR check | Yes, detector 2 | Owner asked; exercises the detector interface |
| Claim-without-worktree check | Yes, detector 3 | Same |
| Deploy the ask net | Yes, as an owner-gated rollout step | This design depends on it for `latest.json` freshness |
| Timeout on every `orca terminal` read | Only reads on the watcher's own path; coordinator-side reads (A1b, A3, L1 probes) go to a separate issue | Different component: contract text for the coordinator session |
| Drop the implement-finished watcher | Yes, contract text plus an owner-gated retirement step | Where it lives is UNVERIFIED (not in the repository) |

Rejected: sweep-change wake only. It drops a direct owner instruction and leaves the extension points untested.

### D5. Cadence and health limit (Q5)

- Watcher tick every 5 minutes (normally one file read, no Orca call). The owner's 25-minute watchman interval (DECISIONS-2), approved for a watchman that ran its own sweep, applies to detectors 2 and 3, stamp-gated, never `*/25` (gaps "[25, 25, 10]"). This re-use of an approved value needs the owner's confirmation in chat.
- Watcher health limit: 55 minutes as approved ("55 min: 0.18% in one seed, 0% in the other two"). Loose for a 5-minute tick; lowering it needs a T3 re-run and the owner.
- Coordinator wait: 3 minutes busy, 45 idle, as approved (DECISIONS-2, "All approved"). Answer to Q5: an idle coordinator still pays one turn per timeout, 1.33 an hour, each likely cold ("a cold wake costs about 12.5 times a warm one", research summary). The saving comes from retiring the recurring in-session prompt.

### D6. One sweep per tick (Q7): one producer, two consumers

- **Choice.** The ask net's sweep is the single producer. The tick uses `latest.json` when it is fresh: `observed_at` no older than 600 s (`STALE_AFTER_S`, "the delivery limit of WORKER-CONTRACT.md S14", `asks/net.py`), `scope.root` equal to the recorded root, and `scope.runs` equal to `[run]`. Only when it is stale does the tick run `superclaude sweep run --run <id> --root <root>` itself, and it raises a `net_lapsed` event once, so each job watches the other.
- **Rejected: two independent sweeps.** Double Orca load and two report files every 5 minutes.

### D7. Unscanned sources (Q6)

- Each detector returns `complete`, `partial` or `could_not_read`. The snapshot is `partial` when any `sources[].unscanned` is set or `summary.bound_reached` is above 0 ("a count, not a yes/no", `results.md` T1). On `partial`, scanned rows are compared and the rest carry their baseline forward; nothing is removed, as in `asks/store.py` ("with unknown coverage no row is ever closed"); a new decision id still wakes.
- The producer's `worker-show` budget is raised as approved ("shows sized to the worker count (safety cap 400)", DECISIONS-2); whether `probes.Budget` supports this is UNVERIFIED.
- Rejected: partial treated as complete. T1: "20 to 23 sources came back `unscanned`" in a 70-dispatch Run, which would mean false "no change" and false removals.

## 3. Functional requirements

Structure (new): `src/superclaude/cli/coord_watch/` with `commands.py` (`set-run`, `tick`, `status`), `state.py`, `fingerprint.py`, `notify.py` (the one Orca send) and `detectors/` plus a `DETECTORS` tuple. Detector interface: `name`, `version`, `cadence_s` (0 = every tick), `confirm_ticks`, `observe(ctx) -> Observation{outcome, items, unscanned_ids}`. A new detector is one module, one tuple entry, one test file.

| ID | Requirement | Acceptance check |
|---|---|---|
| FR-001 | `tick` uses no model, starts no agent, never calls `orchestration check` | Recorded Orca argv contains no `check` |
| FR-002 | Two unchanged complete ticks: no send, no stdout, no new file under `.dev/sweeps/` | Two identical `latest.json` fixtures; folder listing unchanged |
| FR-003 | A fingerprint change or a new decision id gives exactly one send per tick, combining all changes | Three changes give one send with three entries |
| FR-004 | The delivered baseline moves only after a send returns `ok: true` | Refused send leaves `delivered` unchanged; next tick resends the same `event_id` |
| FR-005 | Writes: state file, lock, renamed-aside corrupt file, and (fallback only) what `superclaude sweep run` writes | Boundary test records paths of patched `os.open`, `os.replace`, `os.rename`, `os.unlink` |
| FR-006 | An overlapping tick exits with a distinct skip code and writes nothing | Hold the lock, run tick |
| FR-007 | Every subprocess has a timeout; the tick ends under a cap (proposed 270 s, the `issue_watch` `LOOP_CAP_S`) | A sleeping fake runner yields `could_not_read`, not a hang |
| FR-008 | `could_not_read` never changes the baseline or sends a change wake | Missing, over 2 MiB (`SWEEP_FILE_MAX_BYTES`), non-JSON, wrong-root `latest.json` |
| FR-009 | `status` prints binding, `last_tick_at`, `last_complete_tick_at`, per-detector outcome, pending event, `send_refusals`, `lapsed` (no tick for 55 minutes) | JSON keys pinned |
| FR-010 | `set-run` needs `ORCA_TERMINAL_HANDLE` and checks the Run id with `RUN_ID_RE` | Unset env gives exit 2 |
| FR-011 | Detector 2 reports a PR merged since its last probe whose head branch belongs to a worktree in `worktrees[...]` | Fake read; the probe tool is UNVERIFIED (any `gh` call names `--repo IronbellyOrg/IronClaude`) |
| FR-012 | Detector 3 (claim without worktree) reports an issue number with a `.dev/issues/<N>/` folder in the coordinator root and no worktree whose branch matches `issue-<N>`, held over 2 probes | Test with fixture folders and worktree rows. That a claim always leaves `.dev/issues/<N>/` is UNVERIFIED |
| FR-013 | Wake ordering is stable: changes sorted by detector name, then item id | Test pins order |

## 4. State and fingerprint specification

**State file** (`coord-watch.json`, version 1): `version`, `binding{run, root, handle, set_at}`, `detectors{<name>: {version, delivered_fp, delivered_items, observed_items, confirm_counts, last_run_at, last_outcome, consecutive_partial}}`, `decisions_delivered[]`, `pending{event_id, seq, payload, first_tried_at, attempts}`, `seq`, `last_tick_at`, `last_complete_tick_at`, `send_refusals`.

**Sweep-change items.** One item per row, keyed by `row_id`, stable state = `{class, waiting_kind, rule, policy, person_started}`.

**Excluded from every fingerprint** (they move every tick or with the probe budget): `observed_at`, `collected`, `sources[].age_seconds`, per-dispatch source names, `evidence`, `notes`, `detail`, `safe_to_close.*`, `summary.*`, `safety_net.*`, `report_path`. Evidence, T2: with `safe_to_close.*`, `bound_reached` and per-dispatch source names removed, "the fingerprint was identical in 6 of 6 quiet runs". Excluding `detail` is a judgment, UNVERIFIED.

**Decision ids.** The union of own-project `asks[].ask_id` (filtered with the same rule as `relay.own_project_asks`, WC-19) and `row_id` of every row with a non-null `waiting_kind`. Kept as a set, not only hashed, so "first outstanding" is a set difference (research, fingerprint rule 4).

**Canonical form.** `json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=True)` over items sorted by id, then SHA-256, as `asks/store.payload_hash` already does with `sort_keys`. Each detector has its own `version`; a version bump re-baselines that detector silently (no wake) and leaves the others untouched.

**Hysteresis.** Per detector `confirm_ticks`: a new decision id, a new row and a merged PR count on first sight (monotone facts). A class change or a row's disappearance counts after 2 consecutive snapshots that scanned that row (Nagios SOFT to HARD). Claim without worktree counts after 2 probes. A change that reverts before confirmation produces nothing.

**First-time outstanding decision rule.** A decision id wakes the first time it is seen and is not in `decisions_delivered`, on a complete or partial snapshot. It leaves `decisions_delivered` only after a complete snapshot no longer shows it, so a decision that comes back later wakes again.

**"Could not read".** An outcome, never a fingerprint value: baseline kept, `confirm_counts` untouched, shown by `status`. After 3 consecutive `could_not_read` or `partial` outcomes for one detector, one `blind` event is sent; another only after a complete outcome in between.

## 5. Wake protocol

- **Command.** `orca orchestration send --to run:<run> --type status --from <handle> --subject "Sweep change" --body <body> --payload <json> --json`. `status` because the contract wait includes it and T0b showed a wait without `status` "missed it (3/3)"; `escalation` is refused for a sender that is not an active Dispatch (`asks/relay.py` docstring).
- **Body.** First line `[SWEEP-CHANGE] <event_id>`, then one line per change (`<detector> <item id>: <from> -> <to>`), at most 20 lines plus "and N more". The body never names a report path and never contains an ack line.
- **Payload.** `source: "coord-watch"`, `version: 1`, `run`, `root`, `event_id`, `seq`, `kinds[]` (`decision_new`, `row_added`, `row_removed`, `class_changed`, `merged_pr`, `claim_without_worktree`, `blind`, `net_lapsed`), `changes[]`, `coverage` (`complete` or `partial`), `snapshot_observed_at`, `latest_path`.
- **Event id.** First 16 hex characters of SHA-256 over the canonical `changes[]` plus `seq` of the first attempt. A retry of a pending event keeps its id; if more changes arrive before it is delivered, the pending event is replaced by one combined event with a new id (coalescing), and the old id is never sent again.
- **Recognition, S9 and acks.** A new clause, checked right after `[ASK-RELAY]` and before the ack and S9 clauses (text in section 7, item 2). Without that order, the current rule that a `status` "naming a report path or saying the work is complete sets S9" could misfire, which is also why the body names no report path. A payload that fails the checks is logged and shown to the person. A wake is never a stall proof (WC-10).
- **Dedupe.** The coordinator already writes "one run-notes line per message ID" before acking; it also records the `event_id` and acks a repeat with no pass.
- **At-least-once.** Send first, then write the baseline: a crash between them gives a duplicate with the same id, never a loss. A receipt means "stored, not read" (research section 3); an unacked batch replays (T0c, 3/3).

## 6. Failure modes

| Failure | Required behavior |
|---|---|
| Watcher dead | No sends. The coordinator runs `superclaude coord-watch status` beside `superclaude asks net-status` on every start, wake and timeout, and reports `lapsed` (55 minutes) to the person; reinstall needs the owner's go. Its own WC-16 pass on timeouts continues, so the loss is latency, not coverage |
| Orca down | Stale `latest.json`, fallback sweep fails (`runtime_unavailable`). Outcome `could_not_read`, baseline kept, no send, `last_tick_at` still written. The first complete tick after recovery compares with the delivered baseline |
| Ask net lapsed, Orca up | Fallback sweep runs; one `net_lapsed` event; comparison continues |
| Send refused (stale handle) | Same `event_id` kept pending and retried each tick; `send_refusals` counted; `status` says to re-run `set-run`. Only `ok: true` counts, as `relay.orca_send` checks (silent accept of an unknown handle, Orca issue 13363, is UNVERIFIED today) |
| Partial scan | Carry forward (section 4); new decisions still wake; no removals; `blind` after 3 in a row |
| Double fire | Non-blocking `fcntl.flock`: second tick exits with the skip code; coordinator drops a repeated `event_id` |
| Baseline corrupt, missing or old version | Renamed aside; first complete snapshot becomes the baseline silently, except every current decision id wakes once (duplicates over losses, Alertmanager "fail open") |
| Coordinator restarted | `set-run` rewrites the handle; same Run under the one-Run rule, so the baseline is kept |

## 7. Contract and doc changes

All edits in `src/superclaude/core/WORKER-CONTRACT.md` (then `make sync-dev`, `make verify-sync`; nothing under `.claude/` is staged) and `docs/designs/orchestrator-mode.md`.

1. **`### WC-16. Coordinator loop`.** Replace the sentences from "The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler." through "...or on one coordinator session staying open." with:

   > The coordinator runs this pass on wakes and wait timeouts only and keeps no recurring prompt, loop, Monitor or scheduled task for it in its session. Two jobs run outside every session and without a model: the ask safety net under "Terminal asks (S14)" in "The sweep", and the change watcher under "Change watcher (issue 757)" in "The sweep". The change watcher compares the latest sweep snapshot with the last state it delivered and sends one `status` wake only when something changed or a decision first became outstanding. Neither job decides anything: the classes stay those of WC-10, and the coordinator decides and acts.

2. **`### Liveness supervision`, per-type paragraph.** After the `[ASK-RELAY]` clause, insert: "a `status` whose first body line starts `[SWEEP-CHANGE]` is a change-watcher wake, accepted only when its payload `source` is `coord-watch`, its `version` is known and its `run` is this Run, never judged by its sender; it is never S9 and never an ack; the coordinator runs its WC-16 pass, and a repeated event id is logged and acked with no pass;".
3. **`### Liveness supervision`, new block "Change watcher (issue 757)"** after the "Ask safety net" block: created by an owner-approved crontab line; bound with `superclaude coord-watch set-run` in the coordinator terminal after every `run-use`; health shown by `superclaude coord-watch status` and checked on every start, wake and timeout; a lapse over 55 minutes is reported to the person.
4. **The wait.** Only if D5 is confirmed: keep the command and its `--types`, and replace `--timeout-ms 300000` with 180000 while any worker is running and 2700000 otherwise.
5. **Drop the implement-finished watcher.** One WC-16 sentence: a finished `/sc:implement` is noticed through `worker_done` and the change watcher, not a session watcher. The sweep does not read `result.md` (accuracy check, row 13), so S9 stays with the coordinator's own pass.
6. **`docs/designs/orchestrator-mode.md`, `## 8. WC-16 and the never-as-worker list`, `### WC-16. Coordinator loop`.** It carries "The coordinator keeps that pass scheduled while work remains. Phase 1 adds this duty, not a scheduler." with no ask-net exception, so it already disagrees with the contract. Replace those two sentences with the item 1 text so both files match word for word.

## 8. Test plan

- **New, `tests/coord_watch/`:** FR-001 to FR-013; quiet fingerprint from T2-like fixtures (stable fields equal, excluded fields moving); exclusion list pinned; key-order stability; hysteresis revert; first and re-outstanding decisions; partial carry-forward; pending coalescing; crash between send and write keeps the `event_id`; corrupt baseline; stale `latest.json` gives fallback and one `net_lapsed`; every `DETECTORS` entry implements the interface and has a test module.
- **Write boundary.** The sweep package keeps exactly three writers (`_publish`, `_publish_latest`, `_trim_history`); `coord_watch` imports none and never writes under `.dev/sweeps/` itself.
- **Orca boundary.** `tests/sweep/test_probes_allowlist.py` keeps `len(set(probes.ALLOWED_ORCA)) == 12`; `coord_watch` has its own allowlist of one `orchestration send` template, pinned, and no argv with `check`, `terminal send` or `automations`.
- **Re-derived pins.** `tests/skills/test_worker_contract.py` pins 'The one exception is the ask safety net under "Terminal asks (S14)" in "The sweep"'; replace it with phrases of the new WC-16 text and add pins for the `[SWEEP-CHANGE]` clause and the "Change watcher" block, derived from the file (accuracy check row 11: old pins moved). One test asserts the WC-16 text is identical in the contract and the design doc.
- **Keep green:** `tests/sweep/test_cli_contract.py` (`safety_net`), `tests/asks/`, the `latest.json` name pin.

## 9. Rollout and owner-gated steps

Phase A (no live action): code, tests, contract and doc edits, PR through `/sc:pr-submit --monitor 3`. Every later step is a live Orca action or an install and needs the owner's go in chat:

1. Re-run T0-cron on the current Orca: a cron send with `--from` wakes a waiting `check --wait`.
2. Install the ask net: `superclaude asks install-net --workspace <the coordinator's worktree selector>` ("The first creation needs the owner's go in chat", `asks/net.py`).
3. Run `superclaude coord-watch set-run` in the coordinator terminal.
4. Install the crontab line, keeping a copy of the crontab before and after.
5. Re-collect T2 live with the raised budget (it "was recomputed from the saved facts, not re-collected").
6. Confirm D5, then change the wait timeouts.
7. Retire the recurring in-session prompt and the implement-finished watcher.
8. After a week, compare turns an hour with M1 (1.6 to 5.4 empty ticks an hour).

## 10. Risks and open items (UNVERIFIED unless stated)

- Cron send with `--from` on the current Orca version (proven only 2026-11-24).
- Whether `ironclaude-ask-net` is installed here; whether `probes.Budget` can be sized by worker count.
- Merged-PR probe tool, its credentials under cron, read-only in effect.
- Whether every claim leaves `.dev/issues/<N>/`; where the recurring prompt and implement-finished watcher live.
- Excluding `detail` from the fingerprint is untested.
- The ask net still publishes a timestamped report every 5 minutes, and `asks/relay.py` reads it for `COVERAGE_MARK`, so "no new report file" holds for the watcher only. Changing that is a separate issue.
- Cost (sourced): the approved 3-minute busy wait raises turns an hour ("It does not save tokens", `results.md` M3).
- 99 of 100 rows "could not determine" in one Run (DECISIONS-2, issue 766) limits what `class_changed` catches.
- The `2-59/5` offset assumes the ask net's sweep ends within 2 minutes (measured 14 to 20 s).
