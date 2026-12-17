# Diff Analysis: spec comparison (issue #757, outside-session sweep watcher)

## Metadata

- Generated: 2026-11-24T11:55:00Z
- Variants compared: 3 (V1 opus:architect, V2 opus:analyzer, V3 haiku:backend), files `variant-1-opus-architect.md`, `variant-2-opus-analyzer.md`, `variant-3-haiku-backend.md` in this folder
- Total differences found: 22
- Categories: structural (4), content (11), contradictions (5), unique (3), shared assumptions (6 surfaced, 4 UNSTATED promoted)
- Facts checked by the orchestrator after the variants were written (not taken from any variant):
  - `.gitignore:256` ignores `.dev/sweeps/`, and `git check-ignore -v .dev/sweeps/watch/x.json` matches that line.
  - `models.py:199-200` types worktree `uncommitted` and `unpushed` as `bool | None`.
  - A cron daemon is running (pid 426). The user crontab holds a block `# aidev02-issue-watch (managed: rewritten on every boot)` with `* * * * * /usr/bin/flock -n /home/coder/.aidev/issue-watch.lock /usr/local/bin/superclaude issue-watch run-all --orca /home/coder/.config/orca/linux-orca-cli-shim/orca ...` and a `# aidev02-log-rotate` block.
  - `orca-ide` is at `/home/coder/.local/bin/orca-ide` and the shim at `/home/coder/.config/orca/linux-orca-cli-shim/orca`; `/usr/bin/flock` exists.
  - `tests/skills/test_worker_contract.py:171-173` pins "On every coordinator wake", "it is never posted", "It never stops watching on its own".

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Opening | Scheduler first, then module table | Root-cause table of model-turn costs first | Boundary and "verified corrections" first | Low |
| S-002 | Module layout detail | Five named modules with one writer each | One package, no per-module split | One command, no module split | Medium |
| S-003 | Contract wording | Three separate edits (WC-16, line 109, line 111) with replacement text | WC-16, wait command, line 109 | One WC-16 block, "Liveness supervision" only described | Medium |
| S-004 | Test plan | Four named test files plus a phrase test | One file, nine numbered tests | One paragraph of test themes | Medium |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | State file location | `~/.local/state/superclaude/coord-watch/<key>.json`, outside the checkout | `<root>/.dev/sweeps/watch/<run>.json` | `~/.local/state/superclaude/coordinator-watch/<run>/state.json` | Medium |
| C-002 | Command and package name | `coord-watch` | `coord-watch` | `coordinator-watch` | Low |
| C-003 | Wake channel | Orca mailbox `status` to `run:<id>` | same | same | Low (agreement) |
| C-004 | Wake subject | `[coord-watch] <n> change(s): ...` | `coord-watch change` | `coordinator-watch.v1:<event_id>` | Medium |
| C-005 | Fingerprint, worktree facts | Includes `uncommitted`, `unpushed`, `dev_tasks_unsaved`, `frozen`, packages | Excludes all worktree data | Excludes broad dirty flags | High |
| C-006 | Fingerprint, contracts | Not included | Includes contract path, worker_status, mtime | Includes contract path/status/question/reason/report | Medium |
| C-007 | First-time decision key | `row_id|waiting_kind|rule`, forgotten after 2 ticks away | `(row_id, waiting_kind)`, present-now and absent-before | Event id from Run + sequence + fingerprint | Medium |
| C-008 | Lost-wake recovery | Baseline advances only after a successful send; resend once after 15 min if no report file appears | Same advance-after-send; duplicates harmless | Pending event persisted before send, retried before any new collection, deduplicated by event id in coordinator run notes | High |
| C-009 | Dead-watcher detection | Coordinator reads `last_tick.at`; over 15 min tells the person once | Coordinator stats `last_tick_at`; over 15 min or wrong Run returns to 300000 ms | Records `last_error` only | High |
| C-010 | Remaining timeout turns | Accepted as out of scope | Proposes `--timeout-ms 3600000` while nothing is live and watcher is fresh | Notes the cost, no change | High |
| C-011 | Run id source | `--run-file` written by the coordinator at Run binding, or `--run` | `--run` mandatory | `--run` mandatory, never discovered | Medium |

## Contradictions

| # | Point of Conflict | Positions | Impact |
|---|---|---|---|
| X-001 | Is the checkout a safe place for the state file? | V1: no, git status would flap (only `.dev/sweeps/` shown ignored). V2: yes, under `.dev/sweeps/watch/`. The orchestrator check shows `.dev/sweeps/` is ignored, so V1's reason does not apply to V2's path, but V1's reason applies to any path outside `.dev/sweeps/`. | Medium |
| X-002 | Does worktree dirtiness belong in the fingerprint? V1 yes; V2 and V3 no. `uncommitted` is a bool, so it flips on clean/dirty, which happens at each worker commit or first edit. | High |
| X-003 | Does the watcher publish a report? V3 calls the existing publisher on change and puts `report_path` in the message. V1 and V2 never publish and let the woken coordinator run `/sc:sweep`. | High |
| X-004 | May a wake `status` body name a report path? V2: never, because WORKER-CONTRACT.md:109 says a `status` "naming a report path or saying the work is complete sets S9". V3's body carries `report_path`. | High |
| X-005 | Is a longer idle wait in scope? V2 changes the wait to 3600000 ms; V1 and V3 keep the contract's 300000 ms. Out of Scope in the issue keeps only the re-arm. | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | Sweep JSON v1 as the only boundary with a schema-version gate, a `WAKE_RULES` table (add a kind with one row), quiet vs wake kinds, AST boundary tests, `print-cron` that never edits the crontab | High |
| U-002 | V2 | Root-cause table of which turns an outside task can and cannot remove; the owner's memory says the 10-minute prompt also does `ListAgents`, a PR check and `notify_when_idle` renewal, which no outside task can do | High |
| U-003 | V3 | Durable pending event, fail-closed state validation (unknown fields, wrong version, wrong Run, symlinks), outer `timeout`, report quota, "never ack externally" | High |

## Shared Assumptions

| A-NNN | Assumption | Source agreement | Class | Impact | Status |
|---|---|---|---|---|---|
| A-001 | An `orchestration send --to run:<id>` from a cron process with no terminal and no Run binding is accepted and wakes the coordinator's `check --wait` | All three use it | UNSTATED as verified (each marks it UNVERIFIED) | Design fails without it | Promoted |
| A-002 | A cron line added by this feature survives. The orchestrator found the crontab blocks are marked "managed: rewritten on every boot" | None says how the line is installed | UNSTATED | A hand-added line may vanish at boot; installation must follow the Coder template or the existing dispatcher | Promoted |
| A-003 | `orca-ide` (used by the sweep) works under cron. The issue watcher passes the shim path `--orca /home/coder/.config/orca/linux-orca-cli-shim/orca` instead | All assume `orca-ide` or `ORCA_CLI_COMMAND` | UNSTATED | Wrong binary means silent failure | Promoted |
| A-004 | The coordinator Run id is stable for the life of the watcher (#755 shows several Runs) | V1 run-file, V2/V3 explicit flag | UNSTATED | A stale Run id sends wakes to nobody | Promoted |
| A-005 | Sampling every 5 minutes is enough: a change that reverses between ticks is missed | V3 says so; V1 and V2 do not | STATED (V3) | Accepted | Not promoted |
| A-006 | The in-session liveness sweep (heartbeat records, `worktree ps --agent-wait`) stays in the session | All three | STATED | None | Not promoted |

## Summary

- Total structural differences: 4
- Total content differences: 11
- Total contradictions: 5
- Total unique contributions: 3
- Total shared assumptions surfaced: 6 (UNSTATED: 4, STATED: 2, CONTRADICTED: 0)
- Highest-severity items: C-005, C-008, C-009, C-010, X-002, X-003, X-004
