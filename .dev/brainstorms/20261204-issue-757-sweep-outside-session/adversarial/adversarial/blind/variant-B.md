# Spec: run the coordinator sweep outside the session and wake it only on change (issue 757)

Design requirements, not code. 2026-12-04, base origin/integration 55fb2a574. Live Orca facts date from 2026-11-24; nothing live was run for this spec.

## 1. Summary and goals

Root cause: the cost is not the printed "Nothing has changed..." text (126 to 203 output tokens) but the model turn around it, which re-reads 327,000 to 470,000 cached tokens (E1). Only fewer turns save anything. Idle turns have two sources: the in-session recurring prompt (10 or 11 minutes) and every wait timeout (`--timeout-ms 300000`, 12 an hour).

Goals: G1 no turn, wake or coordinator-facing output when nothing changed; G2 one wake per distinct change, at least once; G3 one model-free job, one sweep per tick; G4 "could not read" never reads as "no change"; G5 WC-16, "Liveness supervision" and `docs/designs/orchestrator-mode.md` agree.

Top decision: the ask safety net (`ironclaude-ask-net`, every 5 minutes) becomes the one outside job. Its model-free precheck fingerprints the sweep it already runs and sends the wake itself. System cron with `--from` is the fallback if live check LC1 shows a precheck cannot send.

What this design does NOT save: (a) busy-period turns, because the stall rules fire on the absence of change ("a read-only probe after 10 minutes with no semantic change"), which a change-only wake cannot report, so a 3-minute wait stays while a worker runs (about 20 turns an hour); (b) idle wait timeouts, about 1.33 an hour at a 45-minute wait, each likely paying a cold cache (about 12.5 times a warm turn, E11); (c) the paid paid-tier run per relayed ask, and on every tick where the ask precheck fails open; (d) the sweep's 14 to 20 s, 54 Orca reads and report file per tick.

## 2. Evidence table

| # | Claim | Source | Status |
|---|---|---|---|
| E1 | Empty in-session tick: 126 to 203 output tokens, 327,000 to 470,000 re-read from cache | `.dev/issues/757/worker-brainstorm/risk-tests/results.md`, M1 | measured 2026-11-24 |
| E2 | Idle turns an hour: 1.6 to 5.4 today; 20 at a 3-minute wait; 1 at a 60-minute wait with the prompt retired | `results.md`, M3 | measured plus arithmetic; silent-turn cost UNVERIFIED |
| E3 | Contract wait: `check --wait --types status,...,heartbeat --timeout-ms 300000` | `WORKER-CONTRACT.md`, `### Liveness supervision`, "The wait." | verified in code |
| E4 | Owner: busy wait 3 min, idle wait 45 min, watcher 25 min, health 55 min, narrowed prompt every 30 min | `risk-tests/DECISIONS-2.md`, round 3, "All approved" | owner answer, not in the contract |
| E5 | Ask net: `*/5 * * * *`, precheck `superclaude asks relay --check`, timeout 120 s, `--fresh-session`, paid-tier; the precheck exits 1 only when a complete scan found nothing, every error fails open | `asks/net.py` `create_args`; `asks/relay.py` `check()` | verified in code |
| E6 | The wake is sent by the paid agent (`relay --send`); `orca_send` uses `--to run:<id> --type status --subject`, no `--from`; `escalation` is refused (`sender_not_assignee`) | `asks/relay.py` docstring, `send()`, `orca_send()` | verified in code |
| E7 | Cron send without sender: refused 6/6 (`no_active_sender_terminal`); with `--from <coordinator handle>`: 3/3 | `results.md`, T0-cron | measured 2026-11-24 |
| E8 | Wake in 0.4 s when `status` in `--types` (3/3); missed without it (3/3); unacked delivery replays (3/3) | `results.md`, T0a to T0c | measured 2026-11-24 |
| E9 | A precheck process has an accepted sender identity | none | UNVERIFIED |
| E10 | Orca precheck: any non-zero exit, error or timeout skips the run; a plain `orchestration check` from a script consumes the agent's mail | `enrichment/research-deep.md` section 3 | researched (primary docs) |
| E11 | Cache lives 5 min, refreshed on use; a cold turn costs about 12.5 times a warm one | `research-deep.md` section 4 | researched plus arithmetic |
| E12 | Sweep: 14 to 20 s, 54 Orca calls, works headless | `results.md`, T1 | measured 2026-11-24 |
| E13 | Every `sweep run` publishes a report, swaps `latest.json`, trims history after 3600 s | `sweep/commands.py` docstring, `HISTORY_RETENTION_SECONDS` | verified in code |
| E14 | Shows are now sized to the worker count (`Budget(shows=None)`), bounded by 90 s; skipped reads become unscanned sources | `sweep/probes.py` `Budget` | verified in code |
| E15 | Old 50-show cap left 20 to 23 sources unscanned | `results.md`, T1 | measured, predates E14 |
| E16 | Fingerprint without `safe_to_close.*`, `bound_reached`, per-dispatch source names: 6/6 identical when quiet | `results.md`, T2 | measured, recomputed offline |
| E17 | 11-min watcher: 15-min health fails, 25 passes; 25-min watcher: 55 passes | `results.md`, T3; `DECISIONS-2.md` | simulated 2026-11-24 |
| E18 | A `status` naming a report path or saying the work is complete sets S9; `[ASK-RELAY]` is recognized first | `### Liveness supervision`, "Per type" | verified in code |
| E19 | WC-16 keeps "Phase 1 adds this duty, not a scheduler." plus the ask-net exception; the design doc repeats it without the exception | `### WC-16. Coordinator loop`; `orchestrator-mode.md` `## 8` | verified in code |
| E20 | No `coord-watch`, merged-PR or claim-without-worktree code; the sweep does not read `result.md` | `.dev/issues/757/accuracy-check.md` rows 13, 15 | verified in code |
| E21 | Ask net installed on this host | `codebase-context.md` | UNVERIFIED |

## 3. Decisions

**D1. Scheduler (Q1).** Recommended: extend the ask net. After its ask scan, `asks relay --check` runs the change check on the same payload and sends the wake. Fallback if LC1 fails: one cron entry in the issue-watch pattern (absolute paths, `fcntl.flock`) reading `latest.json` and sending with `--from` (E7).
Rejected: a separate cron `coord-watch` as primary. The wake travels through Orca in every design (E6, E7), so an Orca-independent schedule adds no reliability: with the runtime down, neither job can wake the coordinator and its own wait fails too. A second job means a second sweep (E12) and a second health rule; the ask net already has `asks net-status` and is the contract's named exception (E19). Cron's one advantage is a measured send (E7) against an unverified one (E9), which is why it stays the fallback and LC1 gates the build.

**D2. State source (Q2).** Recommended: own state file beside the ask store under `$XDG_STATE_HOME/superclaude/` (name set in the plan), written with `sweep.ledger.write_atomic` under `locked` as `asks/store.py` does. Input is the payload `run_sweep` already parsed.
Rejected: `latest.json` plus history. It records the last observation, not the last delivery; any sweep moves it, including the coordinator's `/sc:sweep`, and history ends at 3600 s (E13). Alertmanager moves "last notified" only after a successful send (research section 1).

**D3. Wake sender (Q3).** Recommended: the model-free process that compared sends `--type status --subject "Sweep change"`. The precheck tries without `--from`, as `orca_send` does; the cron fallback passes the coordinator's handle, recorded in the state file when the coordinator starts. The receiver never trusts the sender (with `--from` the message appears to come from the coordinator itself, T0-cron) and checks payload `source`, `version`, `run`, `event_id`.
Rejected: a paid agent sends, as the ask relay does: one model run per change defeats G1. `escalation` is refused (E6).

**D4. Scope (Q4).** Recommended: one issue, three phases. A: deploy the ask net with the owner's go (U1), add the change check and wake, retire the recurring prompt, change the contract. B: merged-PR and claim-without-worktree checks as extra fingerprint keys. C: a timeout on every `orca terminal` read; drop the implement-finished watcher.
Rejected: one build for all. Neither probe exists (E20) and both need GitHub reads, which neither `ALLOWED_ORCA` nor `ALLOWED_GIT` in `sweep/probes.py` permits. Where the implement-finished watcher lives is UNVERIFIED (not in the repo). Section 6 reserves Phase B change kinds so the protocol does not change.

**D5. Cadence and health (Q5).** Recommended: ride the 5-minute ask-net tick; health limit 15 minutes (3 ticks), UNVERIFIED until LC5. Coordinator wait: 3 minutes while a worker runs, 45 while none does (E4). Retire the recurring prompt.
Rejected: the 25-minute stamp-gated watcher with 55-minute health. It was sized for a separate job sweeping on its own; riding an existing tick costs no extra reads and cuts latency from 25 to 5 minutes. Rejected: the narrowed prompt every 30 minutes; it is 2 of 3.3 idle turns an hour (`DECISIONS-2.md` cost table) and its job moves outside. An idle coordinator still pays a turn per wait timeout; whether one 45-minute wait fits the session's tool limits is UNVERIFIED (LC6).

**D6. One sweep per tick (Q7).** Recommended: one, reused from `check()`. `relay --send` keeps its own sweep and never runs the change check, so the baseline has one writer.
Rejected: two sweeps: double the reads and time (E12), two reports per tick, two writers of `latest.json`.

**D7. Unscanned sources (Q6).** Recommended: a tick is complete, partial (any `sources[].unscanned`) or unreadable. Partial keeps the last delivered value for rows whose source was not read (`keep_firing_for`, research section 1); positive new evidence (new row, new decision id) still wakes; absence never does.
Rejected: trusting a raised budget. Since issue 766 shows are sized to the worker count (E14), so E15 is stale, but the 90 s budget can still cut reads.

## 4. Functional requirements

| ID | Requirement | Acceptance check |
|---|---|---|
| FR-001 | The change check runs inside `asks relay --check` on the existing payload; no second sweep. | Fake sweep called once per `check()`. |
| FR-002 | The precheck exit code depends on asks only (E5). | Every (asks, change sent/failed/none) pair gives today's code. |
| FR-003 | Equal fingerprints on consecutive complete ticks and no new decision: no send, no output, only `last_tick_at` changes. | Fake sender: zero calls; state diff. |
| FR-004 | At most one wake per tick, listing every change. | Two changed rows: one send. |
| FR-005 | The baseline moves only after an accepted send, atomically. | Refused send: baseline unchanged; next tick resends with the same `seq`. |
| FR-006 | A new decision id wakes on first sight, complete or partial scan. | Fixture: one wake. |
| FR-007 | Unreadable tick: no wake, no baseline move. | Fake sweep `(None, reason)`. |
| FR-008 | Health limit reached in unreadable ticks: one `watch_degraded` wake; one `watch_recovered` on the next complete tick. | 4 unreadable plus 1 complete: 2 wakes. |
| FR-009 | Never calls `orchestration check` (E10); sweep allowlist stays 12. | Grep test; `tests/sweep/test_probes_allowlist.py`. |
| FR-010 | Writes only to its state file, the ask store, the run ledger and `<root>/.dev/sweeps/`. | Temporary HOME and root, list written paths. |
| FR-011 | Every finished tick stamps `last_tick_at` and outcome; `net-status` flags it past the limit. | Stale-stamp test. |
| FR-012 | The coordinator handles `[SWEEP-CHANGE]` per section 6. | Contract pin test. |
| FR-013 | The wake body has no file path and no "complete" wording. | Formatter test. |
| FR-014 | With the net lapsed, the coordinator runs the pass on each wake or timeout. | Contract pin test. |

## 5. State and fingerprint

**Included** (per row, keyed by `row_id`, from `sweep/report.py` `to_json`): `class`, `waiting_kind`, `rule`, `policy`, `person_started`. Top level: the `row_id` set, the ids under `waiting`, the worktree identities in `worktrees` (which field identifies a worktree is UNVERIFIED). Phase B adds `merged_pr` and `claim_without_worktree`.

**Excluded:**

| Field | Reason |
|---|---|
| `observed_at`, `collected`, `sources[].age_seconds` | Change every tick. |
| `evidence`, `notes`, `detail` | Free text with times and excerpts. |
| `safe_to_close.*` | Flipped 4 times in T2, 3 on a cut read (E16). |
| `summary.*`, incl. `bound_reached` | Derived counts; move when a dispatch is added (E16). |
| `sources[].name` | Per-dispatch names (E16); coverage is D7's job. |
| `safety_net` | Time-based; the net's own health rule covers it. |
| `asks` | Relayed once by the ask relay ("One ask, one relay", S14). |

**Canonical form.** Per row, included fields as JSON with sorted keys, separators `,` and `:`, UTF-8, absent as `null`, sets as sorted lists; row hash SHA-256. Tick fingerprint: SHA-256 over sorted `row_id:row_hash` lines plus top-level sets, shown as 16 hex characters (the T2 form). Identity and state stay apart, so a wake names the rows that changed.

**State fields.** `version`, `run`, `delivered_fingerprint`, `delivered_rows`, `delivered_decisions`, `candidate_rows`, `seq` (raised only after an accepted send), `last_tick_at`, `last_outcome`, `consecutive_unreadable`, `degraded`, and `coordinator_handle` (cron fallback only).

**Hysteresis.** A changed row hash counts when seen on 2 consecutive complete ticks (Nagios soft to hard), so a one-tick flip never wakes; cost up to 5 minutes latency. A vanished row counts after 2 complete ticks without it and never wakes on its own; it rides the next wake.

**First-time outstanding decision.** `decisions_now - delivered_decisions`, if non-empty, wakes this tick with no hysteresis. An id leaves `delivered_decisions` only after 2 complete ticks without it.

**Could not read.** No payload, no rows list, not exactly one Run in scope, or a lock timeout. No wake, no baseline move, `consecutive_unreadable` plus one. Never "no change". The ask precheck keeps its fail-open exit 0.

## 6. Wake protocol

**Message.** `orca orchestration send --to run:<id> --type status --subject "Sweep change" --body ... --payload ... --json`; the cron fallback adds `--from`. `--payload` is not used by `orca_send` today, so LC1 covers it.

**Body.** First line `[SWEEP-CHANGE] <event id>`, then one line per change (`<kind> <row_id> <from> -> <to>`); no path, no "complete" (E18).

**Payload.** `source` = `sweep-change`, `version` = 1, `run`, `event_id` = `<run>:<seq>:<fingerprint>`, `seq`, `fingerprint`, `observed_at`, `outcome`, `changes` [`{kind, row_id, from, to}`]; `kind` in `class_changed`, `new_row`, `new_decision`, `watch_degraded`, `watch_recovered`, reserved `merged_pr`, `claim_without_worktree`.

**Recognition.** In "Per type", `[SWEEP-CHANGE]` is checked before the ack-line and S9 clauses, as `[ASK-RELAY]` is. The coordinator checks `source`, `version`, its own Run (`### Run rule`, one Run per project) and an unseen `event_id`, then reads `latest.json` itself (the message is a hint, the state is re-read) and acts under the state table.

**S9 and acks.** The wake is never an ack line and never sets S9; S9 comes only from its own trigger, seen in `latest.json`.

**Dedupe.** The run-notes line per message ID (written before `--ack`) carries the `event_id`; a repeat is logged and ignored. The fingerprint in the id makes a resend with new content a new event.

**At-least-once.** Compute, send, then write the baseline and raise `seq` only on `ok: true`. A crash between send and write gives a duplicate, never a loss. Accepted means stored, not read; an unread delivery replays to the next wait (E8), so a delivered event is never re-sent.

## 7. Failure modes

| Failure | Required behavior | Basis |
|---|---|---|
| Send refused (`no_active_sender_terminal`) | Keep baseline, retry next tick; persistent in the precheck means switch to the cron fallback. | Measured for cron (E7); precheck UNVERIFIED (E9) |
| Wait lacks `status` | Wake waits unread; the contract wait includes it, LC4 checks the live one. | Measured 3/3 miss (E8) |
| Coordinator mid-turn | No resend; Orca replays. | Measured 3/3 (E8) |
| Precheck hits 120 s | Orca skips (fail-closed); no stamp, so `net-status` shows the lapse. Sweep may use 110 s (`SWEEP_TIMEOUT_S`), leaving about 10 s. | Code (E5); rule researched (E10) |
| Crash between send and write | Duplicate, deduped. | Design rule only |
| Orca runtime down | Unreadable tick; the coordinator's wait fails the same way. | Researched, not measured |
| Net deleted, disabled, Orca closed | `net-status` on every start and wake; coordinator runs the pass itself and reports; reinstall only with the owner's go. | Code and contract ("A lapse shows") |
| Partial sweep | D7 rule. | Measured with old cap (E15); current rate UNVERIFIED |
| Flapping field | Excluded, plus 2-tick confirmation. | Measured (E16) |
| Most rows "could not determine" | Class wakes catch little; new rows and decisions still wake. | `DECISIONS-2.md` ("99 of 100"), issue 766 |

## 8. Contract and doc changes

`src/superclaude/core/WORKER-CONTRACT.md` (synced core file: `make sync-dev`, `make verify-sync`; never stage `.claude/`):

1. `### Liveness supervision`, "The wait.": two timeouts, 3 minutes while any worker runs and 45 minutes while none does; `status` stays in `--types`.
2. Same heading, "Per type": add before the ack-line and S9 clauses: "a `status` whose first body line starts `[SWEEP-CHANGE]` is a change wake from the ask safety net: check its payload `source`, `version`, Run and `event_id`, log the event id, read the sweep's `latest.json` and act under the state table; it never sets S9 or opens the ack rules by itself."
3. "The sweep.": "After every wake or timeout, at most once every 5 minutes" becomes "after every wake, and on a wait timeout only while a worker runs or the ask safety net is lapsed".
4. "Ask safety net (issue 980, decision 4)": add a bullet that the precheck also compares each sweep with the last delivered state, sends one `[SWEEP-CHANGE]` wake per change, model-free, and stamps every finished tick.
5. `### WC-16. Coordinator loop`: replace "Phase 1 adds this duty, not a scheduler." and the exception sentence after it with:

> No session schedules this pass. The sweep runs outside every session in the ask safety net, the recurring Orca automation under "The sweep": every 5 minutes its model-free precheck relays open asks (S14) and, when the sweep differs from the last state it delivered or a decision first becomes outstanding, sends one `[SWEEP-CHANGE]` wake to the Run. It re-creates nothing by memory and does not depend on this pass, on a wait that expired, or on one coordinator session staying open. No recurring prompt, `/loop`, Monitor or scheduled task in a session runs the sweep. When `superclaude asks net-status` reports the job missing, disabled or lapsed, the coordinator runs this pass itself on every wake or wait timeout until the job is back.

`docs/designs/orchestrator-mode.md`, `## 8. WC-16 and the never-as-worker list`, `### WC-16. Coordinator loop`: the same replacement, ending today's disagreement (E19). `tests/skills/test_worker_contract.py`: re-derive the WC-16 pins (`accuracy-check.md` row 11).

## 9. Verification plan

Offline: T-A determinism (same payload, shuffled keys, same fingerprint); T-B each excluded field changed, fingerprint unchanged; T-C hysteresis, first-time decision, partial and unreadable sequences against a fake sweep and sender; T-D refused-then-accepted send and an injected crash between send and write; T-E exit-code table and one sweep per `check()`; T-F write confinement; T-G allowlist 12, contract and design-doc pins, `make verify-sync`.

Live, each a separate owner-gated step approved in chat before any build or install:

- LC1 (gates D1): from an automation precheck on a scratch Run, send a `status` to `run:<id>` with and without `--from`, with `--payload`; record sender and whether a waiting `check --wait` woke.
- LC2: `superclaude asks install-net` (owner's U1 go), then `asks net-status`.
- LC3: repeat T2 live on current code: 6 quiet ticks, 6 equal fingerprints.
- LC4: a coordinator session handles one `[SWEEP-CHANGE]` under the new rule.
- LC5: repeat T3 for a 5-minute tick to fix the health limit.
- LC6: confirm a 45-minute wait is possible and count turns over one idle hour (target about 1.33 against 1.6 to 5.4).

## 10. Open items and contradictions

1. Cadence: issue body 5-minute cron and 15-minute health; 2026-11-24 comment and `DECISIONS-2.md` 25/3/45/55 minutes ("All approved"); the contract still says `--timeout-ms 300000`. This spec keeps 3 and 45, replaces 25 and 55 with the 5-minute tick and 15 minutes; owner to confirm.
2. In-session prompt: 10 minutes (issue body) vs 11 (2026-12-03 comment); later "every 30 minutes" for a narrowed one. Retiring it is an owner action outside the repo.
3. "No new report file" on unchanged ticks conflicts with the ask net publishing a report and `latest.json` every 5 minutes (E13), which the observer reads. Suggested reading: no new coordinator-facing output.
4. "A third unscanned" (E15) predates sized shows (E14).
5. T0b tested a wait with `worker_done,escalation,question`; the contract wait includes `status`. The live session's wait is unknown.
6. Units differ: 327,000 to 470,000 cache tokens per empty turn (`results.md`) vs about 56,000 "units" per average turn (`DECISIONS-2.md`); do not compare directly.
7. "New worker result" is a success criterion, but the sweep does not read `result.md` (E20); whether a new contract file changes a row is UNVERIFIED.
8. `orca_send` has no `--from` and works only if the paid agent's terminal supplies a sender (inferred, UNVERIFIED). Moving the send into the precheck is the riskiest step.
