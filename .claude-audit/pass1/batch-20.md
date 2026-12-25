# Batch 20 Audit (Pass 1)

**Status**: Complete
**Files audited**: 50 / 50 assigned
**Date**: 2026-12-25

## Safe to Delete

(none)

## Need Decision

- [ ] `src/superclaude/cli/engine/contract.py` — [wiring] Module contract of the sweep engine; `check_orca`, `check_git`, `check_gh` are `Callable | None = None` fields (lines 38-41). Otherwise KEEP (imported at src/superclaude/cli/engine/registry.py:11); wiring path needs verification.
- [ ] `src/superclaude/cli/engine/discover.py` — [wiring] Finds ready checkouts of a workspace; `runner: Callable | None = None` parameter (line 99). Otherwise KEEP (imported at src/superclaude/cli/engine/workspace.py:32); wiring path needs verification.
- [ ] `src/superclaude/cli/engine/workspace.py` — [wiring] Scans every project of a workspace; `find` and `log` are `Callable | None = None` parameters (lines 251-252). Otherwise KEEP (imported at src/superclaude/cli/engine/cli.py:46); wiring path needs verification.
- [ ] `src/superclaude/cli/eval/capabilities.py` — [wiring] Capability dataclasses of the eval harness; `mcp_probe: Optional[Callable] = None` parameter (line 281). Otherwise KEEP (imported at src/superclaude/cli/eval/__init__.py:3); wiring path needs verification.
- [ ] `src/superclaude/cli/eval/claude_process.py` — [wiring] Adapter that runs the real `claude` binary; `on_spawn`, `on_signal`, `on_exit` are `Callable | None = None` parameters (lines 185-187). Otherwise KEEP (imported at src/superclaude/cli/eval/__init__.py:9); wiring path needs verification.

## Keep (verified legitimate)

- `src/superclaude/cli/contract.py` — `superclaude contract keep` command (referenced by: src/superclaude/cli/main.py:600)
- `src/superclaude/cli/coord_standing/__init__.py` — package entry of `superclaude coordinator-standing` (referenced by: src/superclaude/cli/main.py:608)
- `src/superclaude/cli/coord_standing/commands.py` — Click commands of coordinator-standing (referenced by: src/superclaude/cli/coord_standing/__init__.py:3)
- `src/superclaude/cli/coord_standing/decide.py` — the answer logic of `decide` (referenced by: src/superclaude/cli/coord_standing/commands.py:25)
- `src/superclaude/cli/coord_standing/evidence.py` — read-only evidence readers (referenced by: src/superclaude/cli/coord_standing/commands.py:28)
- `src/superclaude/cli/coord_standing/owned.py` — report of worktrees with a worker (referenced by: src/superclaude/cli/coord_standing/commands.py:26)
- `src/superclaude/cli/coord_standing/store.py` — record, marker and state files (referenced by: src/superclaude/cli/coord_standing/commands.py:27)
- `src/superclaude/cli/coord_standing/waiting.py` — waiting state and alert flag (referenced by: src/superclaude/cli/coord_standing/commands.py:27)
- `src/superclaude/cli/coord_watch/__init__.py` — package marker of the change watcher (Python package convention; package named at src/superclaude/cli/engine/registry.py:16)
- `src/superclaude/cli/coord_watch/changes.py` — change detector (referenced by: src/superclaude/cli/coord_watch/module.py:48)
- `src/superclaude/cli/coord_watch/module.py` — watcher as engine module, loaded by importlib from a string (referenced by: src/superclaude/cli/engine/registry.py:16)
- `src/superclaude/cli/coord_watch/observation.py` — validates the sweep payload (referenced by: src/superclaude/cli/coord_watch/module.py:49)
- `src/superclaude/cli/coord_watch/pending.py` — pending wake slot and delivery (referenced by: src/superclaude/cli/coord_watch/module.py:47)
- `src/superclaude/cli/coord_watch/policy.py` — allowed command lines of the watcher (referenced by: src/superclaude/cli/coord_watch/module.py:50)
- `src/superclaude/cli/coord_watch/send.py` — the wake send (referenced by: src/superclaude/cli/coord_watch/module.py:51)
- `src/superclaude/cli/coord_watch/state.py` — the `watch.json` state file (referenced by: src/superclaude/cli/coord_watch/module.py:47)
- `src/superclaude/cli/coord_watch/target.py` — finds the coordinator Run (referenced by: src/superclaude/cli/coord_watch/module.py:52)
- `src/superclaude/cli/doctor.py` — `superclaude doctor` health check (referenced by: src/superclaude/cli/main.py:529)
- `src/superclaude/cli/engine/__init__.py` — package marker of the sweep engine (Python package convention; package imported at src/superclaude/cli/main.py:612)
- `src/superclaude/cli/engine/allowlist.py` — command-line check of the engine (referenced by: src/superclaude/cli/coord_watch/policy.py:21)
- `src/superclaude/cli/engine/cli.py` — `superclaude engine tick/status` (referenced by: src/superclaude/cli/main.py:612)
- `src/superclaude/cli/engine/clock.py` — shared time helpers (referenced by: src/superclaude/cli/engine/cli.py:21)
- `src/superclaude/cli/engine/orca.py` — shared Orca CLI runner (referenced by: src/superclaude/cli/engine/allowlist.py:20)
- `src/superclaude/cli/engine/registry.py` — list of engine modules (referenced by: src/superclaude/cli/engine/cli.py:45)
- `src/superclaude/cli/engine/schedule.py` — tick lock and due rule (referenced by: src/superclaude/cli/engine/worker.py:41)
- `src/superclaude/cli/engine/state.py` — lock, atomic write, module state (referenced by: src/superclaude/cli/engine/cli.py:22)
- `src/superclaude/cli/engine/worker.py` — tick controller and worker process (referenced by: src/superclaude/cli/engine/cli.py:106)
- `src/superclaude/cli/estimate/__init__.py` — package marker of the claim estimator (Python package convention; package imported at src/superclaude/cli/main.py:625)
- `src/superclaude/cli/estimate/acquire.py` — fetches raw issue and pull request data (referenced by: src/superclaude/cli/estimate/cli.py:14)
- `src/superclaude/cli/estimate/active_time.py` — computes active working time (referenced by: src/superclaude/cli/estimate/build_dataset.py:18)
- `src/superclaude/cli/estimate/adapters.py` — interval records and the `ADAPTERS` table of time sources (referenced by: src/superclaude/cli/estimate/active_time.py:35)
- `src/superclaude/cli/estimate/build_dataset.py` — builds the dataset files (referenced by: src/superclaude/cli/estimate/cli.py:15)
- `src/superclaude/cli/estimate/classify_paths.py` — maps changed paths to subsystems (referenced by: src/superclaude/cli/estimate/rebuild.py:24)
- `src/superclaude/cli/estimate/cli.py` — `superclaude estimate` command group (referenced by: src/superclaude/cli/main.py:625)
- `src/superclaude/cli/estimate/collect.py` — collects shadow estimate records (referenced by: src/superclaude/cli/estimate/cli.py:16)
- `src/superclaude/cli/estimate/estimate_table.py` — builds the shipped reference table (referenced by: src/superclaude/cli/estimate/cli.py:17)
- `src/superclaude/cli/estimate/rebuild.py` — rebuilds a snapshot with the registry (referenced by: src/superclaude/cli/estimate/cli.py:18)
- `src/superclaude/cli/estimate/record_time.py` — `estimate record-time` private time record (referenced by: src/superclaude/cli/estimate/cli.py:19)
- `src/superclaude/cli/estimate/records.py` — one dataset record per closed issue (referenced by: src/superclaude/cli/estimate/build_dataset.py:18)
- `src/superclaude/cli/estimate/survey.py` — surveys repositories for claim data (referenced by: src/superclaude/cli/estimate/cli.py:20)
- `src/superclaude/cli/estimate/table.py` — writes `table.json` and its report (referenced by: src/superclaude/cli/estimate/cli.py:21)
- `src/superclaude/cli/estimate/transcripts.py` — reads session timestamps into intervals (referenced by: src/superclaude/cli/estimate/cli.py:22)
- `src/superclaude/cli/estimate/visibility.py` — public/private gate and output router (referenced by: src/superclaude/cli/estimate/cli.py:23)
- `src/superclaude/cli/eval/__init__.py` — package entry of the eval harness (Python package convention; submodule imported at src/superclaude/cli/main.py:568)
- `src/superclaude/cli/eval/artifact_layout.py` — single source of the eval run folder layout (referenced by: src/superclaude/cli/eval/commands.py:45)

## Add to .gitignore

(none)

## Remaining / Not Audited

- (none) Method note: the first 25 lines of all 50 files were read. References were searched with import-pattern greps in `src/superclaude/` only; `tests/`, `docs/` and `.dev/` were not searched, because every file already had an active import in `src/`.

## Summary
- DELETE: 0 | REVIEW: 5 | KEEP: 45 | .gitignore: 0
