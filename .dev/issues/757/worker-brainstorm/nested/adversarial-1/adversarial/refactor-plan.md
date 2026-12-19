# Refactoring Plan (base: Variant 1, issue #757)

## Overview

- Base: `variant-1-opus-architect.md`
- Merge target: `../merged-output.md` (one level up from this folder)
- Inputs for every change: `variant-2-opus-analyzer.md`, `variant-3-haiku-backend.md`, `debate-transcript.md`, `invariant-probe.md`, `rounds/consensus-after-r2.md`, `rounds/r3-advocate-1.md`, `rounds/r3-advocate-2.md`, `rounds/r3-advocate-3.md`
- Planned changes: 18. Rejected alternatives: 5. Overall risk: Medium (text-only merge; nothing is run).
- The merged document is a requirements-style design brief for `/sc:design` or `/sc:workflow`. It must keep every UNVERIFIED mark, and it must carry the 4 unaddressed HIGH invariants as owner decisions, not as design facts.

## Planned Changes

| # | Change | Source | Target in base | Approach | Evidence | Risk |
|---|---|---|---|---|---|---|
| 1 | Add a "where the cost comes from" table: cron prompt, wait timeouts, heartbeat wakes, real messages, and which an outside task can remove | V2 s.1 | new section before "What runs outside the session" | insert | S-001 (2 of 3), U-002 | Low |
| 2 | State path becomes `<root>/.dev/sweeps/watch/` (gitignored, `git check-ignore` matched `.gitignore:256`); drop V1's deviation paragraph | V2 s.4 | V1 s.3 | replace | C-001, X-001 (3 of 3) | Low |
| 3 | Drop worktree dirtiness (`uncommitted`, `unpushed`, `dev_tasks_unsaved`) from the facts; keep `frozen`, `removable`, `packages` as quiet unless frozen flips | V2, V3 | V1 s.3 facts list | replace | C-005, X-002; `models.py:199-200` bool; `probes.py:937-951` | Low |
| 4 | Add contract facts (path, worker_status, question/reason/report/command values) read from `SweepResult` beside the JSON v1 row facts, with the schema gate kept on the JSON part | V2, V3 | V1 s.3 facts | insert | C-006; `models.py:115-125,239`; `report.py:613-695` has no contract key | Medium |
| 5 | Normalize source coverage to a health value (coverage text embeds a tab count, `probes.py:1373-1378`) | V3 R1 | V1 s.3 facts | replace | R1 advocate 3 | Low |
| 6 | Separate locks: `flock -n` on a cron lock file, a different state lock file in process; add `timeout -k 5s 120s` | V3, V1 R2 | V1 s.1 | replace | dispatch.py:154-166; R2 advocate 1 concession | Low |
| 7 | State validation fails closed (unknown field, wrong version or root, symlink, over 4 MiB), modes 0700/0600; an invalid state is renamed `state.bad-<ts>` and the tick re-baselines with outcome `reset` | V3, R3 A1 (INV-013) | V1 s.3 | insert | INV-013 | Medium |
| 8 | Run id: `coord-watch set-run <id>` is the only writer of `current-run`; it validates with `RUN_ID_RE`, creates the folder, writes a binding generation; a new generation re-baselines (INV-001), a mismatch without one is unhealthy; missing or invalid id sends nothing (`no_run`) | V1, V2, V3 R2/R3 | V1 s.6 risks and s.2 | replace | C-011, INV-001, INV-005 | Medium |
| 9 | Delivery: keep V1's "baseline advances only after exit 0"; delete the report-file confirmation and the 15-minute resend; add a stable event id in the payload, a pending event kept until the send succeeds, frozen once attempted (a new difference is queued as the next event) | V3, V1/V2 R2 | V1 s.4 | replace | C-008, X-003; R3 A3 backend additions | Medium |
| 10 | Orca down: when `orca_available` is false the tick does not diff, keeps baseline and keys, records `orca_down` (unhealthy) | R3 A1 (INV-010) | V1 s.4 | insert | INV-010; `probes.py:1355-1358,1390` | Low |
| 11 | Wake body names only row id, class change and waiting kind; no contract text, no path, no word "complete" | V2, R3 A1 (INV-023) | V1 s.4 | replace | X-004, INV-023; WORKER-CONTRACT.md:109 | Low |
| 12 | Health predicate and `coord-watch status --run <id>` (exit 0 or 1): Run and generation match, tick at most 15 minutes old, outcome in {unchanged, woke, rebased}, no pending event older than about 300 s | V2, V1 R3, V3 R3 | V1 s.5 WC-16 text | insert | C-009, INV-011 | Medium |
| 13 | WC-16 text rewritten: remove "Phase 1 adds this duty, not a scheduler"; `/sc:sweep` runs on a `[coord-watch]` wake, on any message except `heartbeat`, and on every timeout while unhealthy; a healthy empty timeout and a heartbeat-only wake run none; a wake inside the 5-minute cap is deferred, not dropped (`deferred <event_id>` before the ack, `swept <event_id>` after the pass); the coordinator calls `set-run` after every bind; the wait is the line-102 wait | V1, V2, V3 | V1 s.5 | replace | INV-014, INV-008, INV-030; pinned phrases `tests/skills/test_worker_contract.py:171-173` | High |
| 14 | Line-109 rule: `[coord-watch]` status handled before the ack and S9 clauses; validate source, version, current Run, event id; another Run is logged and shown, never applied | V1, V3 | V1 s.5 | replace | X-004 | Medium |
| 15 | Owner decisions section: install path (D-1), the owner's wait command (INV-008), the recurring in-session prompt (INV-027), accepted idle cost (INV-028, INV-029), live send gate (D-2) | R3 | new section | insert | INV-007, 008, 027, 028, 029 | High |
| 16 | Tests: add rebase on Run switch, unhealthy outcomes, deferred-then-swept, frozen pending payload, state reset, `orca_down`, quiet-only change does not wake | R3 | V1 s.7 | insert | INV-001, 003, 010, 011, 013, 014 | Low |
| 17 | Add the PR must say idle coordinator still costs about 12 silent turns an hour plus heartbeat turns; "tick" in criterion 1 means the scheduled check | R3 A2/A3 | new "What this does not remove" | insert | INV-028, INV-029 | Medium |
| 18 | Install: the existing crontab blocks are "managed: rewritten on every boot"; the line goes in through the managed path or a gated step in the issue-watch dispatcher; the dispatcher runs every minute under `flock -n`, so a gated step must not hold that lock for up to 120 s | R1, R2, probe INV-025 | V1 s.1 | insert | A-002, INV-025 | Medium |

## Changes NOT Being Made

| Diff point | Non-base approach | Why the base approach or the consensus stays |
|---|---|---|
| X-003 | V3: watcher publishes a report on change | `_publish` hard-links a new file every call and never overwrites (`commands.py:182-208`); the woken coordinator's own `/sc:sweep` already publishes; all three advocates agreed |
| C-010 | V2: `--timeout-ms 3600000` while idle | The wait is contract text (`WORKER-CONTRACT.md:102`) and the issue keeps only the re-arm; all three agreed it is a follow-up that must state a detection bound |
| C-001 (V3) | State outside the checkout under `~/.local/state` | `.dev/sweeps/` is gitignored and the issue expects state under `.dev/` |
| D-3 | V2: skip a pass when one completed after `observed_at` | Counterexample: collection may start before `observed_at` and finish after; the event id in the run-notes line is used |
| C-005 | V1: keep worktree dirtiness in the facts | `uncommitted` is `bool(changed)` and flips at each worker's first edit and commit |

## Risk Summary

Highest risk: change 13 (contract wording), because it must keep the pinned phrases and stay consistent with change 14. Rollback: the merged document is text; the base file is unchanged.

## Review Status

auto-approved (non-interactive, `--unattended`), 2026-11-24.
