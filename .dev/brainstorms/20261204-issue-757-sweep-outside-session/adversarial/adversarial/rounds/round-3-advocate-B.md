# Round 3: Advocate for Variant B (analyzer lens), final arguments

Blind debate, round 3 of 3, sequential (A done, B now, C next). Status: complete. CODE-VERIFIED this round: `asks/relay.py` (`run_sweep`, `check`, `single_run`, `SWEEP_TIMEOUT_S`), `asks/net.py` (`PRECHECK_TIMEOUT_S = 120`), `sweep/commands.py` (`run`), `sweep/probes.py` (`Budget`, source names), `sweep/report.py` (`to_json`), `WORKER-CONTRACT.md` ("The wait.", "What counts as answered", the WC-16 paragraph).

## 1. HIGH items

**INV-001 (stale sender handle).** Probe: ACCEPT. A: AMEND. A labels "a Run in the input that differs from the binding" as `binding_stale`. That is wrong half the time: under N1 the unpinned net can scan a different Run while the binding is correct, and telling the coordinator its binding is stale sends it to re-run `set-run`, which fixes nothing. Merged text: "After every `run-current`, restart, resume or `run-use`, the coordinator runs `coord-watch set-run`, which is idempotent. Two refused sends in a row set outcome `send_refused`; an input Run that differs from the binding sets outcome `run_mismatch`; `status` reports both as lapses." Kind: contract-text edit, requirement, test (refused-send and Run-change fixtures).

**INV-002 and N1 (pinning the net).** Probe: REJECT its fallback. A: AMEND. I agree with A's arithmetic, CODE-VERIFIED: `Budget` defaults to `total_s: float = 90.0`, `SWEEP_TIMEOUT_S` is 110 ("the precheck's outer limit is 120 s"), and `PRECHECK_TIMEOUT_S = 120`, so a second sweep cannot fit. Worse, the probe's fallback would not even fire: with `--run` given, `run` skips `bind_run` and the ledger and reads that Run, so a stale pin succeeds silently against the old Run and `single_run()` routes S14 relays to its inbox. Where A falls short: A makes the N1 count an optional later change. It is a precondition for Phase A. The precheck host passes the same unpinned payload, and the cron host reads `latest.json` written by that same sweep, so a multi-Run `scope.runs` gives `run_mismatch` on every tick under both hosts and Phase A delivers nothing. Merged text: "Before hookup, the Phase A gate counts `scope.runs` over at least 12 net ticks, read-only from the sweep history the net already writes. If every tick shows one Run equal to the binding, the net stays unchanged. Otherwise, pinning `check()` to the binding's Run and root becomes Phase A work under the owner's go, with one sweep only, the INV-001 `set-run` clause as the staleness guard, and a stale-binding test showing relays never go to a Run other than the coordinator's current one." Kind: owner-gated check plus a conditional requirement.

**INV-007 (2-observation rule).** Probe: ACCEPT. A: AMEND. A's per-row rule and 4-minute floor are right. Gap, CODE-VERIFIED: `to_json` gives `sources` only `name`, `coverage`, `age_seconds`, `unscanned`, and rows carry no source link, so "that row's own source was read" is not in the data. Source names do embed keys (`orca worker-show {dispatch}`, `contract {obs.dispatch}`, `git status {path}`, `orca worker-list {run} page {number}`). Merged text adds: "A row counts as read in an observation unless a Run-level worker-list source of its Run is unscanned or a source naming its Dispatch id or worktree path is unscanned. A test pins these source name formats. An observation under the 4-minute floor neither advances nor resets any row." Kind: requirement plus fixtures (chronically unscanned source; fast second snapshot; changed source name format fails the test).

**INV-014 (terminal-ask rows).** Probe: ACCEPT. A: ACCEPT with one addition. A's frozen fingerprint fixes running, ask, running. It misses a row first seen already in `terminal_ask`, which would wake `new_row` next to `[ASK-RELAY]`. Merged text adds: "A row first seen in `terminal_ask` is recorded silently; its `new_row` wake fires when it leaves `terminal_ask`." Kind: requirement plus test.

**INV-016 (wait versus deadlines).** Probe: ACCEPT. A: AMEND. A shortens the wait to the nearest deadline but leaves item 9's rule that a timeout runs a pass "only while a worker runs or an outside job is lapsed". A worker blocked on an ask is arguably not running, so the shortened timeout fires and does nothing. Merged text adds to A's: "A timeout whose deadline is due runs the due action (ask or S4 re-report, ack step, S9 check) whatever the worker state. A pending ask costs four turns an hour; the 'does NOT save' section says so." Kind: contract-text edit plus sentence test.

**INV-019 (45-minute wait).** Probe: ACCEPT. A: AMEND. CODE-VERIFIED: the wait today is `--timeout-ms 300000`, five minutes. A recomputes the claim at the cap; I make it a gate. Merged text: "One owner-gated live check runs a 45-minute `check --wait` in the coordinator's real harness mode. If the observed cap yields more idle turns an hour than the M3 measurement of today, the idle-wait change is not made." Kind: owner-gated live check.

**INV-020 (recurring prompt).** Probe: ACCEPT. A: AMEND. The in-repo half already exists: CODE-VERIFIED, WC-16 says "The coordinator keeps that pass scheduled while work remains", which item 9 rewrites. Merged text: "The item 9 rewrite removes 'keeps that pass scheduled'; an owner-gated step retires live recurring prompts and restarts or notifies running coordinators; claim (a) holds only after both." Kind: contract-text edit plus owner-gated step.

**INV-023 (receiver crash).** Probe: ACCEPT. A: ACCEPT, with one precision. The contract writes the run-notes line "before it sends `--ack`", and an acked message is presumably not redelivered (UNVERIFIED), so the start-up rule, not replay, is the real guard. Merged text: A's sentences, with "on every start, any event `received` but not `handled` in the run notes triggers a pass" first. Kind: contract-text edit plus crash-injection test.

## 2. MEDIUM and LOW items

- INV-003, 004, 005, 006, 008, 009, 010, 011, 012, 013, 015, 017, 021, 022, 024, 025, 026: agree with A.
- INV-004 addition: LC1's wrong-handle send also decides whether `send_refused` (INV-001) can ever fire; if Orca accepts silently, that detection is void and the spec must say so.
- INV-018: agree with A, plus a fact fix: the contract wait is 300000 ms today, so "keep the approved 3-minute wait" is a change in the contract edit, not a keep.

## 3. Remaining dissents

**C-006.** Steelman of the fallback: a lapsed net leaves the watcher blind. But a lapse must be reported, not papered over by a second producer (my D3). Sentence: "The watcher never runs a sweep; a missing or unusable input is an outcome counted toward health." No concession needed; A has joined.

**X-004.** Steelman of C: the brief says "no new report file" and owner confirmation admits the reading is not agreed. Concession: I accept A's wording. Sentence: "The watcher writes no file on a quiet tick; the net's existing report stays until ask coverage moves into the sweep JSON (required follow-up), and Phase A meets the literal criterion only after the owner confirms this reading in chat."

**A-002.** Steelman of C: row ids are not decision ids (my D2) and sessions churn. Sentence: A's, plus "a row first seen in `terminal_ask` is silent until it leaves it". Concession: I drop the claim that row ids are stable.

## 4. Fatal flaws

None if three conditions land: the N1 count gates Phase A (else the watcher only ever reports `run_mismatch`); the row-to-source mapping for INV-007 is pinned by test (else per-row confirmation is unimplementable from the JSON); and the deadline-due timeout clause of INV-016 (else shortened waits fire empty turns and S14 reminders lapse).
