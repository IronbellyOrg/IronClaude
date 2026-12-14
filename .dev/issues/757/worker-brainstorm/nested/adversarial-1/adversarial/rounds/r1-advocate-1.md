# Round 1: advocate for Variant 1 (opus:architect)

Source checked at HEAD 0dd726d18 in this worktree. Every file:line below was read in this round.

## Position summary

Variant 1 should be the base of the merge. It is the only variant that gives the implementer a complete, testable shape: five modules with exactly one writer (`state.save_state`) and one process start (`wake.send_wake`), word-for-word replacement text for all three contract edits, and four named test files that pin those boundaries. Its state mechanics are also the safest of the three on the two points that matter most for a wake: the order of the new contract rule in the per-type list (X-004) and the forget-after-2-ticks rule for first-time decisions (C-007).

V1 is not right everywhere. Its fingerprint includes worktree dirtiness (C-005, X-002), its JSON v1 boundary cannot see contract files (C-006), its state path reason does not apply to `.dev/sweeps/watch/` (X-001), and its WC-16 text runs `/sc:sweep` on heartbeat wakes. The merge should take those four corrections from V2 and V3, plus V3's fail-closed state validation and outer `timeout`.

## Steelman of each opposing variant

### Variant 2 (opus:analyzer)

**Strongest version.** V2 starts from cost, not structure. Its section 1 table names every source of a model turn and says honestly which ones an outside task can remove: only the Orca part of the 10-minute prompt, and timeout turns only while nothing is live. That is the right question for an issue about token cost. Its fingerprint is built from `SweepResult` in-process, so it can include contract path, `worker_status` and mtime, which JSON v1 does not export (`report.py:613-695` has no contract key; contracts live on the row at `models.py:156` and in `SweepResult.contracts` at `models.py:239`). It drops all worktree data because `uncommitted` is `bool(changed)` (`probes.py:949`), which flips at a worker's first edit and at each commit. It puts the state under `.dev/sweeps/watch/`, which is ignored (`.gitignore:256`) and proven not to change `git status` (`tests/sweep/test_readonly.py:503-512`), so it matches the issue's "all writes go to the state file and report output" and the issue's test plan. Its WC-16 text adds a useful guard: skip the pass when one already started after the message's `observed_at`.

**What it gets right.** The cost table (U-002), dropping dirtiness, the contract fields, the state path, the Run-mismatch check on staleness, and keeping report paths and the word "complete" out of the wake body because of `WORKER-CONTRACT.md:109`.

### Variant 3 (haiku:backend)

**Strongest version.** V3 treats the watcher as a small durable system that must never lie. State is validated fail-closed: exact schema version, no unknown fields, Run and root identity checked, symlinks refused, a size cap, and a corrupt file is kept for an operator instead of overwritten. A pending event is persisted before the send and retried before any new collection, so a crash between send and save gives a duplicate, never a lost wake, and the event id (Run + sequence + fingerprint) lets the coordinator deduplicate in its run notes. It wraps the tick in `timeout -k 5s 120s`, because `Budget(total_s=90.0)` bounds the probes but not the whole process. It is the most explicit that local state and the Orca mailbox cannot commit atomically, so the honest promise is at-least-once with idempotent handling.

**What it gets right.** Fail-closed state validation, the outer timeout, the 0700/0600 modes, the separate cron lock and state lock, "never ack externally", and the statement that sampling can miss a change that reverses between ticks (A-005).

## Strengths claimed

1. **One writer, one process start, pinned by tests (S-002, U-001).** V1 section 2 assigns all writes to `state.save_state` and all process starts to `wake.send_wake`, and section 7 `test_coord_watch_boundaries.py` checks both with an AST scan. This copies the sweep's own discipline, where `_publish` is "the only function in the package that writes" (`cli/sweep/commands.py:3-8`). V2 says "single write template" but gives no module split or boundary test; V3 has neither.
2. **The sweep package is untouched and provably so.** V1 pins `probes.ALLOWED_ORCA` as the 10-tuple (`probes.py:49-60`) and checks every non-wake argv against `check_orca_argv` (`probes.py:226-238`), with exactly one `ALLOWED_WAKE` argv allowed.
3. **No report on unchanged ticks (X-003).** `sweep run` always calls `_publish` (`commands.py:275`), and `_publish` links a new name each time and never overwrites (`commands.py:182-196`). V1 calls only `to_json(result, ctx, "")` and never `_publish`, so 288 reports per day cannot pile up. V3 publishes on every change and needs a 200-report quota to contain the side effect.
4. **Contract rule order is safe (X-004, L3).** `WORKER-CONTRACT.md:109` says a `status` "naming a report path or saying the work is complete sets S9". V1 inserts its `[coord-watch]` rule before "a `status` carrying an ack line", so it is the first `status` rule read and a scheduler wake can never fall through to the S9 clause. V2 inserts its rule "before 'any other is logged'", which is after the S9 clause, so V2 depends on body hygiene alone. V3 puts `report_path` in the body.
5. **First-time decision key survives one bad read (C-007, L3).** V1 forgets a key only after the row has left the waiting class for 2 ticks. A blocked contract makes a row class `waiting on a person` with kind `a` (`classify.py:187-188`); a one-tick budget cut that turns it into `could not determine` and back would make V2's "present now, absent at last tick" rule wake twice for one decision. V1 does not.
6. **Schema-version gate.** The diff reads JSON v1, and an unknown `schema_version` (`report.py:620`) exits 1. A refactor of `classify` cannot silently change what counts as a change.
7. **Stale Run handled on every tick (C-011, A-004).** `--run-file` is read each tick, so a new Run after #755 does not leave the watcher sending to nobody. A cron job cannot bind a Run (`probes.py:397-407`), and V2 and V3 both hard-code the id in the crontab.
8. **Scope kept (C-010, X-005).** V1 does not change the 300000 ms wait (`WORKER-CONTRACT.md:102`) and keeps the re-arm (`:290`), which the issue's Out of Scope keeps.
9. **Lost-wake loop that ends.** The baseline moves only after a send exits 0, one resend after 15 minutes without a confirming report, then `unconfirmed: true` and stop. That is at-least-once without a retry storm.
10. **Full contract text.** Section 5 gives exact replacement text for WC-16 (`:290`), the per-type rule (`:109`) and "The sweep." (`:111`), and keeps the phrases the contract test pins.

## Weaknesses identified in others

### Variant 2

- **Rule order (L3).** Its per-type rule comes after the S9 clause at `WORKER-CONTRACT.md:109`; only the body rule protects it.
- **Decision key flaps.** `(row_id, waiting_kind)` "present now and absent before" re-wakes on a one-tick read failure; its 2-tick guard covers class moves into `could not determine`, but V2 does not say the waiting key survives that tick.
- **Scope creep on the wait (X-005).** `--timeout-ms 3600000` is seen only in the owner's memory, not in the source (V2 section 10 says so), and the issue keeps only the re-arm. A one-hour wait with a dead watcher depends entirely on a staleness check that runs only on a pass, which is itself one hour away.
- **Fixed Run id.** `--run` is mandatory with no refresh, so #755-style Run changes need a person to edit the crontab.
- **Thin structure.** No module split, no boundary test, one test file.

### Variant 3

- **Publishes reports (X-003).** It calls the publisher on every change, which `_publish` (`commands.py:153-208`) makes permanent, and then needs a quota and operator archiving to contain it.
- **Report path in a `status` body (X-004).** Exactly what `WORKER-CONTRACT.md:109` says sets S9. V3 asks for the observer rule to be "recognized before worker S9 handling" but does not write that rule.
- **Contract wording only described.** "Update Liveness supervision" with no text, and its WC-16 replacement drops the pinned phrase "it is never posted" only if the implementer guesses where it goes.
- **No dead-watcher detection (C-009).** `last_error` is recorded, but nothing reads it.
- **Dedup in run notes is new coordinator machinery.** Line 105 already writes one run-notes line per message ID before `--ack`; V3 adds event-id dedup on top without saying how it differs.

## Concessions

1. **Worktree dirtiness should leave the fingerprint (C-005, X-002).** `uncommitted` is `bool(changed)` (`probes.py:949`) and `unpushed` flips on every push (`probes.py:937-942`). V1 marks only `worktree_frozen` as a wake kind, so a dirtiness flip is a quiet change, but V1 does not say whether a quiet-only change moves the baseline. Drop `uncommitted`, `unpushed` and `dev_tasks_unsaved` from the facts; keep `frozen`, `removable` and `packages`.
2. **Contract changes are invisible to JSON v1 (C-006).** `to_json` exports no contract field (`report.py:619-695`). A `blocked` contract does reach V1 through the class change (`classify.py:187-188`), and S9 is still caught by the in-session sweep that `stat`s each contract path on every wake or timeout (`WORKER-CONTRACT.md:111`), so the loss is small. Still, a `succeeded` contract with no `worker_done` will not wake. The merge should add contract path and `worker_status` from `SweepResult` beside the JSON facts.
3. **The state path reason does not apply to V2's path (X-001).** `.dev/sweeps/` is ignored (`.gitignore:256`), and writing there leaves `git status` empty (`test_readonly.py:508-512`). V1's flapping argument is right only for paths outside `.dev/sweeps/`. V2's path also matches the issue's test plan.
4. **V1's WC-16 text runs `/sc:sweep` on heartbeat wakes.** "only on a wake that delivered at least one message" includes `heartbeat`, which is in `--types` (`WORKER-CONTRACT.md:102`). It should read "a `[coord-watch]` wake or a message other than `heartbeat`".
5. **Confirmation by report file is weak.** A person running `/sc:sweep` by hand gives a false confirmation (V1 section 8 says so). V2's "skip if a pass started after `observed_at`" guard is a better receiver-side rule.
6. **The Run file adds a coordinator duty** not yet in the contract (V1 section 8).
7. **Take from V3:** fail-closed state validation, the outer `timeout`, and file modes.
8. **A second crontab line may be the wrong install** (A-002 below); V1 already lists this as UNVERIFIED.

## Shared-assumption responses

- **A-001: QUALIFY.** All three depend on `orchestration send --to run:<id>` from a process with no terminal or Run. The `send --help` text quoted by V1 and V2 ("a sender in no Run must use run:<id>") supports it, but acceptance and the wake of `check --wait` are unproven. Make one live send from a cron-like environment to a scratch Run the first implementation step, and stop if it fails, with no fallback to typing (`WORKER-CONTRACT.md:136-138`).
- **A-002: QUALIFY.** A hand-added line can be wiped because the crontab blocks say "managed: rewritten on every boot". V1's `print-cron` never edits the crontab, which is the right primitive, but the install itself must go through the Coder template or a hook in the existing issue-watch dispatcher, which the owner's "cron + one dispatcher, nothing manual" memory favours.
- **A-003: QUALIFY.** `orca_binary()` takes any path from `ORCA_CLI_COMMAND` (`probes.py:214-216`), so the choice between `orca-ide` and the shim is one config value. The issue watcher already runs under cron with the shim; use the shim path unless a cron-environment test shows `orca-ide` works.
- **A-004: REJECT.** The assumption is false: #755 shows several Runs over a coordinator's life. A fixed `--run` in the crontab goes stale. V1's `--run-file`, read every tick, is the mitigation; a missing or bad id exits 2 like `_check_run_ids`.

## Per-point positions

| Point | Level | Winner | Confidence | Evidence |
|---|---|---|---|---|
| S-001 | L1 | V2 | 60% | V2's cost table states which turns an outside task cannot remove, which frames the whole spec better than a scheduler-first opening. |
| S-002 | L2 | V1 | 80% | Only V1 names one writer and one process start per module, mirroring `commands.py:3-8`. |
| S-003 | L2 | V1 | 75% | V1 gives replacement text for `WORKER-CONTRACT.md:109`, `:111` and `:290`; V3 only describes the Liveness change. |
| S-004 | L2 | V1 | 70% | Four named files including an AST boundary test and an allowlist pin of `probes.py:49-60`; V2 has nine tests in one file, V3 a paragraph. |
| C-001 | L2 | V2 | 55% | `.dev/sweeps/` is ignored (`.gitignore:256`) and git status stays empty (`test_readonly.py:508-512`), and the issue expects state under `.dev/`. |
| C-002 | L1 | V1 (with V2) | 60% | `coord-watch` is shorter and two variants agree; nothing in the source decides it. |
| C-003 | L2 | Tie (all) | 90% | All three use the Run mailbox; `terminal send` is ruled out by the input veto at `WORKER-CONTRACT.md:136-138`. |
| C-004 | L1 | V1 | 65% | A fixed `[coord-watch]` prefix is a matchable rule key and also tells a reader what changed; V3's event-id subject is unreadable. |
| C-005 | L3 | V3 | 60% | Dropping only the dirty flags (`probes.py:937-951`) keeps `frozen`, which WC-16 lists as an escalation (`:290`); V2 drops all worktree data. |
| C-006 | L3 | V2 | 60% | JSON v1 has no contract key (`report.py:619-695`); in-process `SweepResult.contracts` (`models.py:239`) does. |
| C-007 | L3 | V1 | 70% | Forget-after-2-ticks absorbs a one-tick read failure; V2's present/absent rule re-wakes on it. |
| C-008 | L3 | V1 | 60% | Advance-after-send plus one bounded resend gives at-least-once without a report per event; V3's durable pending needs `_publish` and a quota. |
| C-009 | L3 | V2 | 55% | V2 checks both age and Run mismatch; V1 checks age only; V3 has no reader. |
| C-010 | L2 | V1 | 70% | The 300000 ms wait is contract text (`WORKER-CONTRACT.md:102`) and the issue keeps only the re-arm; 3600000 is unsourced. |
| C-011 | L3 | V1 | 65% | Cron cannot bind a Run (`probes.py:397-407`) and Runs change (#755); a run file read each tick tracks that. |
| X-001 | L2 | V2 | 60% | V1's flapping reason is true only outside `.dev/sweeps/`, which is ignored (`.gitignore:256`). |
| X-002 | L3 | V2/V3 | 70% | `uncommitted=bool(changed)` (`probes.py:949`) flips at each first edit and commit, so it is noise for a wake fingerprint. |
| X-003 | L2 | V1/V2 | 85% | `_publish` never overwrites (`commands.py:182-196`), so publishing per change leaves permanent files the coordinator's own `/sc:sweep` already produces. |
| X-004 | L3 | V1 | 85% | A `status` naming a report path sets S9 (`WORKER-CONTRACT.md:109`); V1 also places its rule before that clause, V2 after it. |
| X-005 | L2 | V1/V3 | 70% | Changing the wait is outside the issue's scope and the 3600000 value is seen only in memory, not source. |
