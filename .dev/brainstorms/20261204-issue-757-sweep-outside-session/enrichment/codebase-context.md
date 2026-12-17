# Codebase context for issue 757 (read 2026-12-04 at origin/integration 55fb2a574)

Tier: fallback_1 (native Read/Grep/Bash). The augment search and codegraph were not called; the checkout is at the tip of `origin/integration`, so the working tree is current. Orca CLI help could not be read: the launch-level guard blocks any Bash command that names `orca`. Every claim about live Orca behaviour below is taken from `.dev/issues/757/worker-brainstorm/risk-tests/results.md` (2026-11-24 live tests) and marked as such.

## Facts read from code (paths are installed-neutral repo paths; line numbers drift, use the quoted names)

| Fact | Where | Consequence for the design |
|---|---|---|
| The ask net is ONE Orca automation `ironclaude-ask-net`, trigger `*/5 * * * *`, `--precheck "superclaude asks relay --check"`, `--precheck-timeout 120`, `--provider claude --fresh-session --extra-agent-args=--model sonnet`, prompt "Run: superclaude asks relay --send ...". | `src/superclaude/cli/asks/net.py` | Orca owns the schedule. The paid agent runs only when the precheck exits 0. |
| Precheck contract: exit 0 = run the paid agent (something to relay, coverage unknown, or any error), exit 1 = a complete scan found nothing. Every error fails open. | `asks/relay.py` `check()` | A "nothing changed" tick can cost zero model tokens ONLY on a complete scan. Same rule is needed for any new check. |
| The wake itself (`orchestration send --to run:<id> --type status`) is done by `relay --send`, which the PAID agent runs, not the precheck. | `asks/relay.py` `send()`, `orca_send()`; `net.py` PROMPT | The ask net spends one sonnet run per relayed ask. A model-free wake needs the send to happen inside the precheck or in cron. |
| `relay.check()` and `send()` both call `run_sweep()` = subprocess `superclaude sweep run`, which publishes a new report file every run (`_publish`, JSON pair, `latest.json` swap, history trim). | `asks/relay.py` `run_sweep`; `sweep/commands.py` `run` | Every 5-minute ask-net tick already writes a report and refreshes `latest.json`. A second watcher doing the same doubles the sweeps (14 to 20 s and 54 read-only Orca calls each, measured 2026-11-24). |
| The sweep package has three writing functions: `_publish`, `_publish_latest`, `_trim_history`. `latest.json` is swapped by rename after each run in the default folder `<root>/.dev/sweeps/`; history of timestamped reports is kept 3600 s (`HISTORY_RETENTION_SECONDS`). | `sweep/commands.py` docstring, constants | `latest.json` is an existing machine-readable snapshot a checker could compare; it is rewritten by rename so readers see whole files. |
| `to_json` row fields: `row_id`, `class`, `waiting_kind`, `rule`, `evidence`, `notes`, `policy`, `person_started`, `safe_to_close{terminal,worktree,reason}`, `detail`; top-level `observed_at`, `collected`, `scope{runs,root,worktrees}`, `sources[{name,coverage,age_seconds,unscanned}]`, `worktrees[...]`, `waiting{a,b}`, `asks[...]`, `summary{counts,bound_reached,visible,historical,total,...}`, `safety_net{last_scan_at,limit_seconds,lapsed}`. | `sweep/report.py` `to_json` | Fields that change every tick (`observed_at`, `collected`, `age_seconds`, `evidence`, `notes`, `summary.bound_reached`, `safe_to_close.*`, per-source names) must stay out of any change fingerprint. |
| Sweep Orca reads go through `ALLOWED_ORCA`, now 12 templates (two `worker-list` paging forms added); pinned by `tests/sweep/test_probes_allowlist.py`. `orchestration send` is not in the list. Git reads go through `ALLOWED_GIT`. | `sweep/probes.py` | A wake cannot live in the sweep package. No merged-PR or claim-without-worktree probe exists. |
| Ask state store: `$XDG_STATE_HOME/superclaude/asks.json` + sidecar `asks.lock`; delivery states open/relaying/delivered/uncertain; same id with different payload is quarantined (`conflict`); written atomically through `sweep.ledger.write_atomic` and `locked`. | `asks/store.py` | A ready-made pattern (atomic write, lock, at-least-once with uncertain state) for a change-detection store outside the repo. |
| Run ledger (`sweep.ledger`) holds Run ids and `last_scan_at`; `sweep run` without `--run` binds the terminal's Run, else falls back to the ledger's Runs. | `sweep/commands.py` `run`, `sweep/ledger.py` | A headless job has no bound terminal, so it uses the ledger or an explicit `--run`. |
| Issue-watch cron pattern: one cron entry, absolute paths (cron has no PATH), `fcntl.flock` loop lock, `LOOP_CAP_S = 270`. | `cli/issue_watch/dispatch.py` header | The system-cron alternative to an Orca automation. |
| Observer reader of `latest.json`: `SWEEP_FILE_MAX_BYTES` 2 MiB, fixed name, sanitised fields. | `cli/observe/sweepfile.py` | Another reader of the same file; any state we add must not break its size limit. |

## Contract text (WORKER-CONTRACT.md; cite by heading and phrase, not by line)

- `### Run rule` (decided by the owner 2026-12-01, after issue 755): a project uses ONE Orca Run; coordinator runs `run-current`, rebinds with `run-use` after restart, never makes a new Run to get past `consumer_fenced`. Consequence: the earlier design's `set-run` and "new binding re-baselines" logic is mostly unnecessary; the watcher can resolve the single Run from the Run ledger.
- `### Liveness supervision`: wait command `orca orchestration check --wait --types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000`; batch handled whole and acked after run-notes lines; `status` rules: `[ASK-RELAY]` first line shown to the person word for word; a `status` carrying an ack line goes to ack rules; one naming a report path or saying the work is complete sets S9 (when the brief has no later `Command:` line); any other `status` is logged.
- `### WC-16. Coordinator loop`: "On every coordinator wake or wait timeout, at most once every 5 minutes, the coordinator runs 'The sweep.' ... and, in the same pass, runs `/sc:sweep` ... Phase 1 adds this duty, not a scheduler. The one exception is the ask safety net under 'Terminal asks (S14)' ..." plus WC-10 (only Orca stall proofs make a worker stalled) and WC-19 (project scope of every listing).
- `docs/designs/orchestrator-mode.md` still repeats "Phase 1 adds this duty, not a scheduler." without the ask-net exception.

## Live facts recorded by the earlier brainstorm (2026-11-24, NOT re-run; treat as evidence with an age)

- A send woke a waiting `check --wait` in 0.4 s when `status` was in `--types` (3/3); a wait without `status` missed it (3/3); an unacked delivery replays and a new wait returns at once (3/3).
- A real cron job sending with no sender terminal FAILED 6/6 (`no_active_sender_terminal`); with `--from <coordinator terminal handle>` it succeeded 3/3.
- A headless sweep collection worked 6/6 with both the shim and `orca-ide` (14 to 20 s, 54 Orca calls); with 70+ dispatches the 50-`worker-show` read budget left about a third of the workers unscanned.
- Fingerprint test: with `safe_to_close.*`, `bound_reached` and per-dispatch source names removed, the fingerprint was identical in 6 of 6 quiet runs.
- An empty in-session tick costs 126 to 203 output tokens but 330,000 to 470,000 tokens re-read from the cache, so the saving comes from not taking a model turn at all, not from shorter text.

## Not found / not verified

- No `coord_watch` package, no `coord-watch` verb (grep on the tree).
- Whether `ironclaude-ask-net` is installed on this host: UNVERIFIED (needs an Orca call; guard-blocked).
- Whether an Orca automation's precheck process has an Orca-bound sender identity for `orchestration send`: UNVERIFIED.
- `orca_worktree.py` `"CronCreate"` entry: role (allowlist or block list) not re-read.
