# Round 3: Advocate for Variant A (architect lens), final arguments

Blind debate, round 3 of 3, sequential (A first). Input: `invariant-probe.md`, `round-2-consensus.md`, Round 2 transcripts, `round-1-tally.md`. CODE-VERIFIED items were read this round in `asks/relay.py` (`run_sweep`, `check`, `SWEEP_TIMEOUT_S`) and `asks/store.py` (`needs_relay`), and in `WORKER-CONTRACT.md` ("Run rule", "What counts as answered", "The wait.").

## 1. HIGH items

**INV-001 (stale sender handle). ACCEPT, restore from Variant A section 7 item 3.** CODE-VERIFIED: the contract's "Run rule" says "After every restart or resume the coordinator runs `run-current` first and rebinds", but nothing tells it to refresh the watcher. Merged text: "After every restart, resume or `run-use`, the coordinator runs `coord-watch set-run` before its first wait. Two refused sends in a row set outcome `send_refused`, which `status` reports as a lapse; a Run in the input that differs from the binding is outcome `binding_stale`, not `input_unusable`." Kind: contract-text edit plus requirement plus test (refused-send and Run-change fixtures).

**INV-002 (pinning the net's sweep). AMEND.** Steelman: pinning fixes N1 (my own Round 2 defect) and helps `single_run()` today. But the probe's fallback ("fall back to the unpinned sweep when the pinned one fails") runs two sweeps in one precheck, and CODE-VERIFIED `SWEEP_TIMEOUT_S = 110` against a 120 s outer limit means two cannot fit. A stale pin would also send S14 relays to the old Run's inbox. Merged text: "Phase A does not change the ask net's arguments; a Run mismatch is handled in the watcher as `binding_stale`. Pinning the net is a separate owner-gated change, made only if a live count over 12 net ticks shows `scope.runs` is not always one Run, and it ships with a stale-binding test." Kind: requirement (item 3 stays literally true) plus owner-gated live check.

**INV-007 (2-observation rule). ACCEPT with one addition.** Merged text: "Confirmation is per row: a class change or disappearance is confirmed by two consecutive observations in which that row's own source was read and agreed, the second at least 4 minutes after the first by `observed_at`. A tick that did not read the row neither advances nor resets it; a row unread for 6 ticks is outcome `stuck_partial` in `status`." The 4-minute floor answers the probe's point that a coordinator `/sc:sweep` seconds later must not count. The row-to-source mapping in `probes.py` is from the probe, not read by me; planning must confirm it. Kind: requirement plus fixtures (one chronically unscanned source; a fast second snapshot).

**INV-014 (terminal-ask rows). ACCEPT, restore from C (R2-C K6, "preserve general entity identity through that omission").** Merged text: "Every row keeps its presence in the keyed state. While a row's rule is `terminal_ask`, its fingerprint stays frozen at its last value before the ask; on leaving, the new value is compared with the frozen one, so running to ask to running yields no wake and no `row_gone`." Add C's test for false `row_gone` and false `new_row`. D2 (a second question on a still-waiting row is invisible) goes into "does NOT save" as a declared limit. Kind: requirement plus test.

**INV-016 (45-minute wait versus contract deadlines). ACCEPT; name the coordinator as reminder owner.** CODE-VERIFIED C-N3: `needs_relay` returns True only for `open`, `uncertain` or an expired `relaying` row, so a `delivered` pending ask never becomes due again, while the contract says "A pending ask is re-reported every 15 minutes". Merged text: "The wait timeout is the smallest of 45 minutes (3 while a worker runs), the time to the nearest deadline in the coordinator's run notes (S14 and S4 re-reports, ack clock, S9 deadline) and the time left in the throttle window. The coordinator owns the 15-minute ask reminder from its run notes; neither the ask net nor the watcher does." Kind: contract-text edit plus sentence test.

**INV-019 (45-minute wait feasibility). ACCEPT, restore Variant B LC6 feasibility test.** Merged text: "Before the contract edit, one owner-gated live check runs a real coordinator `check --wait` with a 45-minute timeout and records whether it completes. If the harness caps it, the idle wait equals the cap and the idle-turn claim is recomputed at that cap or withdrawn." Kind: owner-gated live check.

**INV-020 (retiring the recurring prompt). ACCEPT, restore Variant A rollout step 7.** Merged text: "An owner-gated step retires the in-session recurring prompt and restarts or notifies every running coordinator; claim (a) holds only after that step." Kind: owner-gated live check plus a rollout requirement.

**INV-023 (receiver crash). ACCEPT; I withdraw Variant A's "acks a repeat with no pass".** C was right in Round 2 (C-N1). Merged text: "The coordinator records an event id as `received` at first sight and `handled` only after the pass completes. A replayed event that is `received` but not `handled` re-runs the pass, and on every start any such event triggers a pass." Re-running is safe because the pass re-reads state. Kind: contract-text edit plus crash-injection test (before and after note, pass and ack).

## 2. MEDIUM and LOW items

- INV-003: ACCEPT as requirement: the crontab line sets the state path explicitly and `status` prints the path it read.
- INV-004: ACCEPT as test inside LC1 (send once with a wrong handle, record refusal or silent accept) and as stated risk.
- INV-005: ACCEPT as requirement, restore Variant A FR-008: 2 MiB cap as in `observe/sweepfile.py`, `rows` list required, duplicate `row_id`, future or unparseable `observed_at` all map to `input_unusable`.
- INV-006: ACCEPT as requirement: the catch-all writes outcome `error`, counted toward health.
- INV-008: ACCEPT as stated risk measured by LC6; a per-row cooldown is added only if LC6 shows flapping.
- INV-009: ACCEPT as requirement if the precheck host is chosen: hard skip under 45 s, report the maximum of at least 60 runs, and a skipped step writes a `skipped_time` stamp.
- INV-010: ACCEPT as requirement: a throttle re-arm runs the deferred pass at its timeout whatever the worker state; state the worst-case lapse report time.
- INV-011: ACCEPT as requirement, restore Variant A: `bind` seeds the baseline silently except outstanding decisions; every body is capped at 20 lines plus "and N more".
- INV-012: ACCEPT as requirement: an empty recomputed change list drops the pending event; a zero-row complete snapshot is valid; restore Variant C's 8 MiB and 100-record bounds.
- INV-013: ACCEPT as stated risk, measured by LC3.
- INV-015: ACCEPT as requirement: a replacement is recomputed against the delivered baseline but keeps unconfirmed positive obligations (I concede C's point); counters for changes already in a pending event are cleared; the contract tells the receiver to collapse a `supersedes` chain.
- INV-017: ACCEPT (addressed), contingent on INV-014.
- INV-018: ACCEPT as stated risk: heartbeat wakes go in "does NOT save".
- INV-021: ACCEPT as stated risk, restore Variant B's "does NOT save" list (paid run per fail-open tick, 14 to 20 s sweep per tick).
- INV-022: ACCEPT as stated risk; the outside alarm stays an owner-gated open item.
- INV-024: ACCEPT as requirement: claim "at least once per change that survives hysteresis, combined per tick, duplicates possible".
- INV-025: ACCEPT (addressed); if the net is not installed, `status` says "no input", not a lapse loop.
- INV-026: ACCEPT: drop "new worker result" (the inbox `worker_done` covers it); Phase C names the terminal-read timeout as contract text plus a test; dropping the implement-finished watcher is listed as an owner action outside the repo.

## 3. Remaining dissents

**C-006 (fallback sweep).** Steelman of my old position: a lapsed net leaves the watcher blind. But B's D3, confirmed by C, shows a fallback either swaps `latest.json` to another scope or writes untrimmed reports. Full concession. Sentence: "The watcher never runs a sweep; a missing or unusable input is an outcome counted toward health."

**X-004 ("no new report file").** Steelman of C: the brief says it literally, and A and B asked for owner confirmation, which admits it is not yet agreed. Concession: Phase A is not called full literal compliance. Sentence: "The watcher writes no file on a quiet tick; the ask net's existing report stays until ask coverage moves into the sweep JSON, which is listed as required work, and Phase A is described as meeting the literal criterion only after the owner confirms this reading in chat."

**A-002 (row-id stability).** Steelman of C: row ids are not decision ids (D2) and sessions can be renamed. Concession: never call a row id a decision id. Sentence: "Row ids are treated as identities that may churn: new rows and decisions are primary, class change and disappearance secondary; a churned id costs at most one 'gone' and one 'new row' wake, LC3 counts churn, and same-row repeat questions are a declared limit."

## 4. Fatal flaws

No fatal design flaw remains if the eight HIGH amendments land. Two conditions stand: the consensus text for N1 (item 14, "pass `--run`/`--root` from the binding") would be fatal to S14 if shipped in Phase A, which my INV-002 amendment removes; and claim (a) stands or falls on the two owner-gated checks INV-019 and INV-020, so the spec must state it as conditional on them.
