# [FEATURE] Sweep Engine: one engine for run frequency and central functions, with the sweep and the ask net as modules

## Issue body

## What was tried
Issue #757 (run the coordinator sweep outside the session) needed the sweep to take new consumers: the ask net, a planned change watcher, and later a merged-pull-request check. On 2026-12-04 the owner asked for an evaluation of the sweep's modularity, and for a sub-issue named Sweep Engine if a refactor is needed. The evaluation (eight code checks against `origin/integration` 55fb2a574) found 2 pass, 2 partial and 4 fail, and recommends a refactor:

- M3 fail: every input source is read inside `src/superclaude/cli/sweep/probes.py` (2,107 lines) behind one package-wide read-only allowlist (`ALLOWED_ORCA`, `ALLOWED_GIT`), so a new source such as a GitHub read widens the boundary for all.
- M4 fail: consumers attach by editing a neighbour (`asks/relay.py` runs `superclaude sweep run` as a subprocess; the watcher needs a new parameter inside `asks.relay.check`).
- M5 fail: sweep frequency is set in three places (the Orca automation in `asks/net.py`, the coordinator's own pass, a person typing `/sc:sweep`), with a fourth planned.
- M6 fail: `asks/` imports its lock, atomic-write, time and Orca-runner helpers from `sweep/ledger.py`.
- M1 and M2 pass: the sweep's collect, classify and render stages are already separate, typed and well tested, so this is an extraction, not a rewrite.

The owner's direction: an engine owns run frequency and the other central functions; modules (the current sweep, the ask net, and later ones) own how input is gathered, ingested, processed and output.

## Relevant files and links
- Parent: #757. Its decisions D11 (`latest.json` backed up and overwritten in place) and D12 (ask coverage in the sweep JSON) go ahead in #757 now and move with the sweep module later; its watcher work packages WP5 and WP6 wait for this engine's module interface.
- `src/superclaude/cli/sweep/` (`probes.py`, `classify.py`, `report.py`, `ledger.py`, `commands.py`, `models.py`), `src/superclaude/cli/asks/` (`net.py`, `relay.py`, `store.py`, `commands.py`), `src/superclaude/cli/observe/sweepfile.py`
- Proposed boundary: the engine owns schedule, overlap lock, last-run and health stamps, per-module state with one atomic writer and one lock, read budgets and timeouts (including every terminal read), the one Orca wake send, change-detection primitives, publication policy and the module registry; a module owns gather (with its own read-only allowlist), ingest, process and output.
- The full evaluation is `sweep-modularity-evaluation.md` in the #757 brainstorm folder `.dev/brainstorms/20261204-issue-757-sweep-outside-session/` (it lands on GitHub when #757's files are pushed).

## Done when
- Stage 1: an engine skeleton exists; the shared helpers move out of `sweep/ledger.py`; the current sweep and the ask net run as modules with no behavior change, proven by every existing test in `tests/sweep/` and `tests/asks/` passing unchanged.
- The engine owns run frequency: one place sets how often each module runs, and the three current schedule sources are replaced or point at it.
- Each module declares its own read-only allowlist with its own test, replacing the single package-wide pin.
- The design answers the open questions: how one module reads another module's output; the process model (one scheduler, an Orca automation precheck, or cron); module configuration, registration and state location; whether `issue_watch` ever becomes a module.
- Later stages (the change watcher as module 3, publication policy for quiet ticks, splitting `probes.py` by source when GitHub reads arrive) are tracked as follow-ups or tasks here.

## Who it is for
A worker launched by the IronClaude coordinator through `/sc:issue --claim`, starting with a design stage. The ask relay is the safety path for worker questions, so Stage 1 must change no behavior.

## Comments

(none)

## Merged pull requests

- #1274 | fix(asks): find the project's Run when no Run is bound (issue 1263) | 2026-12-10T21:06:25Z | src/superclaude/cli/asks/commands.py, src/superclaude/cli/asks/relay.py, tests/asks/test_run_discovery.py
- #1211 | feat(sweep): write latest.json in place and put ask coverage in the sweep JSON (issue 757) | 2026-12-05T00:11:17Z | src/superclaude/cli/asks/relay.py, src/superclaude/cli/observe/sweepfile.py, src/superclaude/cli/sweep/commands.py, src/superclaude/cli/sweep/report.py
- #1207 | feat(sweep): keep each worker's return contract before its worktree is removed | 2026-12-04T16:15:29Z | src/superclaude/cli/sweep/classify.py, models.py, probes.py

## Commits

- 2bd8c1d3f | src/superclaude/cli/asks/commands.py, tests/asks/test_run_discovery.py
- 9701f1c15 | src/superclaude/cli/asks/commands.py, src/superclaude/cli/asks/relay.py, tests/asks/test_run_discovery.py
- 2459f63fb | src/superclaude/cli/asks/commands.py, src/superclaude/cli/asks/relay.py, tests/asks/test_run_discovery.py
- 7fe2e84dc | src/superclaude/cli/sweep/probes.py, tests/sweep/test_probes_allowlist.py
- 21f661224 | src/superclaude/cli/asks/relay.py, src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py, tests/asks/test_asks.py, tests/sweep/test_asks.py, tests/sweep/test_probes_allowlist.py
- 27931c3a1 | src/superclaude/cli/sweep/commands.py, tests/sweep/test_cli_contract.py
- 6544e37dc | src/superclaude/cli/asks/relay.py, src/superclaude/cli/observe/sweepfile.py, src/superclaude/cli/sweep/commands.py, src/superclaude/cli/sweep/report.py, tests/asks/test_asks.py, tests/sweep/test_cli_contract.py, tests/sweep/test_readonly.py, tests/sweep/test_report.py
