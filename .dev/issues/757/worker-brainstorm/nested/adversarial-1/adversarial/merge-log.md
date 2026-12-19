# Merge Log (issue #757)

- Base: `variant-1-opus-architect.md` (unchanged on disk).
- Plan: `refactor-plan.md`, 18 planned changes, 5 rejected alternatives.
- Output: `../merged-output.md`.
- Date: 2026-11-24. Source re-read at HEAD 0dd726d18 in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/`.
- Nothing was run against Orca. No git, gh or orca write commands were used. Read-only commands used: `crontab -l`, `ls -l` on binary paths, `sed -n 15p` on the owner memory file.

## Per-change record

| # | Status | Before (base) | After (merged) | Provenance tag |
|---|---|---|---|---|
| 1 | applied | No cost section | New "Where the cost comes from" table (4 rows) plus conclusion, before "What runs outside the session"; the timeout row says "not in this change" instead of V2's "only while no worker is live", to match the rejected C-010 | `Source: Variant 2, Section 1 - merged per Change #1` |
| 2 | applied | State at `~/.local/state/superclaude/coord-watch/<key>.json` with a deviation paragraph | State at `<root>/.dev/sweeps/watch/`; deviation paragraph dropped; `.gitignore:256` and `test_readonly.py:503-512` cited | `Source: Variant 2, Section 4 (path) - merged per Change #2` |
| 3 | applied | Facts held `uncommitted`, `unpushed`, `dev_tasks_unsaved` | Those three moved to "Excluded" with `probes.py:937-951` and `models.py:199-201`; `frozen` wakes, `removable`, `packages`, `status_read` are quiet | `Source: Base (original), Section 3 ... modified per Changes #3, #4, #5` |
| 4 | applied | Facts from JSON v1 only | Contract facts (`path`, `worker_status`, `blocked_question`, `reason`, `report_path`, `command`) read from `SweepResult` beside JSON v1; gate stays on JSON part; added wake kind `contract_changed` (V2 rule, `WORKER-CONTRACT.md:114`) so the new facts have a rule | same tag as #3 |
| 5 | applied | `(name, coverage)` from sources | `(name, health)`: `unscanned`/`unknown` kept, other text (e.g. `<n> entries`) counts as `read`; raw coverage text excluded | same tag as #3 |
| 6 | applied | One lock file for cron `flock -n` and in-process lock; no outer timeout | `cron.lock` and a separate `state.lock`; `timeout -k 5s 120s`; cron-lock vs state-lock behaviour stated separately (flock -n skips; held state lock exits 0) | `Source: Base (original), Section 1 - modified per Change #6 ... and Change #18` |
| 7 | applied | Atomic write only; no validation | Fail-closed on unknown/missing field, wrong version, wrong root, symlink, over 4 MiB, permission error; modes 0700/0600; bad state renamed `state.bad-<ts>`, re-baseline with `outcome=reset` (unhealthy) | `Source: ... Variant 3 "State schema and integrity" - merged per Change #7` |
| 8 | applied | `--run-file <key>.run` written by the coordinator, `--run` fixed option, missing id exits 2 | New "Run id" section: `set-run` only writer of `current-run`, `RUN_ID_RE`, folder 0700, binding generation; new generation re-baselines (`rebased`), mismatch without one unhealthy, missing or invalid id records `no_run`; `--run-file` and tick `--run` dropped | `Source: Base (original), Section 6 risk row ... replaced per Change #8` |
| 9 | applied | Report-file confirmation by `os.scandir` of `.dev/sweeps/`, 15-minute resend, `unconfirmed` flag | Those removed; baseline still moves only after exit 0; stable `event_id`; `pending_event` saved before send, frozen once attempted, a new difference becomes the next event; at-least-once stated; base `pending` (debounce) renamed `debounce` to avoid a name clash | `Source: Base (original), Section 4 "Lost-wake recovery" - replaced per Change #9` |
| 10 | applied | `orca_available` flip was a wake kind | `orca_down` subsection: no diff, baseline and keys kept, unhealthy; `orca_available` flip removed from wake kinds since the tick no longer diffs while Orca is down; pending event kept for a later tick | same tag as #9 (Change #10 inserted) |
| 11 | applied | Body "one line per change, at most 20, sanitized"; subject with first change | Body names only row id, class change and waiting kind; never contract values, a path or "complete"; rowless changes named by kind only; payload gains `version`, `run`, `event_id`, `observed_at` (consensus item 9) | `Source: Base (original), Section 4 - modified per Change #11` |
| 12 | applied | `last_tick.at` older than 15 minutes check only | Closed health predicate (Run and generation match, at most 15 minutes, outcome in {unchanged, woke, rebased}, no pending older than about 300 s); `coord-watch status --run <id>` exits 0 or 1; 15 to 20 minute detection bound stated | same tag as #9 (Change #12 inserted) |
| 13 | applied | WC-16 text ran `/sc:sweep` only on a wake with a message, read `last_tick.at` from a home-folder file, and said "keeps no recurring in-session prompt" | New WC-16 text: `/sc:sweep` on a `[coord-watch]` wake, any non-`heartbeat` message, or every timeout while unhealthy; healthy empty timeout and heartbeat-only wake run none; deferred-not-dropped with `deferred`/`swept` notes lines; `set-run` after every bind; wait sentence (line-102 wait, `status` in `--types`, at most 300000 ms); health via `status` exit code. Pinned phrases kept. The base's recurring-prompt sentence was moved to Owner decisions (INV-027 is an owner decision) | `Source: Base (original), Section 5 - WC-16 replaced per Change #13 ...` |
| 14 | applied | Line-109 rule: log, start pass, never an ack or completion | Rule handled before ack and S9 clauses; validates `source`, `version`, current Run, `event_id`; a failed check (including another Run) is logged and shown, never applied; a valid one starts the pass or is recorded `deferred` | same tag as #13 |
| 15 | applied | Install path and run-file writer listed under UNVERIFIED | "Owner decisions" section with 5 open items: D-1, INV-008, INV-027 (with the candidate WC-16 sentence held back), INV-028/029, D-2 | `Source: Debate transcript Round 3 table ... inserted per Change #15` |
| 16 | applied | Tests had report-confirmation and repeat-once cases | Those removed; added rebase on Run switch, unhealthy outcomes, frozen pending payload, state reset, `orca_down`, quiet-only no wake, body-content check, new contract phrases; deferred-then-swept pinned as contract text plus the D-2 live gate | `Source: Base (original), Section 7 - ... extended per Change #16` |
| 17 | applied | Last risk row: "Wait-timeout turns still cost a model turn. Accepted" | New "What this does not remove": about 12 silent turns an hour, heartbeat turns, the in-session prompt (about 6 an hour if narrowed), "tick" means the scheduled check; the PR must state these | `Source: R3 advocates 2 and 3 ... inserted per Change #17` |
| 18 | applied | Cron line installed by hand, `orca-ide` binary | "Install path and the boot-rewrite finding": managed blocks rewritten on every boot (confirmed with `crontab -l`), managed path or gated dispatcher step, dispatcher every minute under `flock -n /home/coder/.aidev/issue-watch.lock`, must not hold it up to 120 s. Binary set to the issue watcher's shim per consensus A-003 (not a numbered change; applied here because the required "binary and environment" part needs it) | `Source: Base (original), Section 1 - modified per ... Change #18 (install path); binary per consensus A-003` |

Rejected alternatives (X-003 watcher report, C-010 3600000 ms wait, V3 state under `~/.local/state`, D-3 timestamp skip, C-005 keep dirtiness): none adopted. C-010 appears only as Follow-up 1, as the plan says.

## Citation checks

Every kept `file:line` was re-read. Fixes made:

- `models.py:115-125,239` (plan): line 239 is `SweepInput.contracts`, not `SweepResult`. The merged text cites `models.py:156` (`SessionRow.contract`, the path from `SweepResult`) and keeps `:239` labelled as `SweepInput.contracts`.
- `models.py:199-200` (plan): widened to `:199-201` so `dev_tasks_unsaved` is covered.
- `dispatch.py:154-166` "uses two files" (consensus): those lines show one file (`run-all.lock`). The merged text cites `dispatch.py:154,161` for that file and `crontab -l` for the cron-line lock `/home/coder/.aidev/issue-watch.lock`.
- `tests/skills/test_worker_contract.py:167-175` (base): narrowed to `:171-173`, the three pinned phrases.
- `commands.py:182-196` (base, `_publish` never overwrites): widened to `:182-208`.
- `orca_worktree.py:890`: confirmed as the `"CronCreate"` allowlist string only; the session-only and 30-day claims stay UNVERIFIED.
- Owner memory `coordinator-never-stop-polling.md:15`: outside the checkout; re-read and confirmed (wait command and 10-minute CronCreate sweep).
- Confirmed unchanged: `WORKER-CONTRACT.md:98,102,104,105,108,109,111,114,136,138,290`; `probes.py:46,49-60,130,214-216,282,331-332,397-407,937-951,1355-1358,1373-1378,1390`; `commands.py:3-8,87-92,275`; `report.py:613-615,619-695,620`; `classify.py:358-366,903,933,958-959`; `models.py:50-51`; `main.py:585-587`; `dispatch.py:152-171,367,449-451`; `issue_watch/cli.py:462`; `.gitignore:256`; `test_readonly.py:195-223,448-466,503-512`; `test_cli_registration.py:48-69`; `docs/designs/orchestrator-mode.md:686`; `issue-body.md:26,34,73`.
- Dropped as no longer needed: `generate.py:42` (home state folder, only used by the dropped deviation paragraph), `commands.py:155,248` (report-name confirmation, removed by Change #9).

## Post-merge validation

### Heading hierarchy

- One H1, 16 H2 sections in the required order (Summary through Follow-ups), H3 only under H2. No skipped levels.

### Internal references

- Section names referenced in text ("What this does not remove", "Owner decisions", "Run id", "Delivery and health", "UNVERIFIED") all exist.
- Outcomes named in the state shape (`unchanged`, `woke`, `rebased`, `send_failed`, `collect_failed`, `no_run`, `orca_down`, `reset`) match the health predicate and tests.
- `set-run`, `status --run`, `tick`, `print-cron` appear in both the code layout table and the text.
- The contract text test's phrases ("deferred, not dropped", "re-baselines", "unhealthy", "`status` in `--types`", "`[coord-watch]`") all occur in the WC-16 replacement text.

### Contradictions found and fixed

- The base listed `locked` as a tick outcome but also said a held lock writes nothing. `locked` was dropped from the outcome list.
- The base said "a tick that finds the lock held exits 0"; with a separate cron lock, `flock -n` skips the command instead. Stated separately for the two locks.
- Base field `pending` (debounce) clashed with the new pending event. Renamed `debounce`.
- `orca_available` as a wake kind contradicted Change #10 (no diff while Orca is down). Removed from wake kinds.
- The base WC-16 sentence "keeps no recurring in-session prompt" would decide INV-027. Moved to Owner decisions.

### Open items, not contradictions

- INV-003 (does a quiet-only change move the baseline) is not settled by the debate; marked open in the brief.
- INV-021 (one Run per watcher) is stated as a residual under "Run id".
- INV-002, INV-015, INV-017, INV-019, INV-020 (MEDIUM or LOW) are not in the plan and are not addressed.

## Summary

- Planned: 18. Applied: 18. Partially applied: 0. Skipped: 0.
- Rejected alternatives honoured: 5 of 5.
- Additions beyond the plan's wording, each needed to keep a planned change consistent: `contract_changed` wake kind (#4), payload `version` field (#14 validates it), rowless body lines by kind (#11), `debounce` rename (#9), binary per A-003 (#18).
- Unaddressed HIGH invariants carried as owner decisions: INV-008, INV-027, INV-028, INV-029.
