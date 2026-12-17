# /sc:analyze src/superclaude/cli/sweep + asks (issue 1210), focus architecture, depth deep

Target: `src/superclaude/cli/sweep/`, `src/superclaude/cli/asks/`, `src/superclaude/cli/observe/sweepfile.py`, read from `origin/integration` at cfb2db633 with `git show` and `git grep` (the checkout is older than integration).

Codegraph: index_state=not used, checked_at=2026-12-11; degraded: graph:disabled (the index belongs to an older checkout than integration, so every lookup used git grep and git show instead).

## Size and shape on integration

| File | Lines | Role |
|---|---|---|
| `sweep/probes.py` | 2,306 | All input reads (Orca, git, transcripts, tab files, contracts), the budget and the read-only allowlists |
| `sweep/classify.py` | 1,170 | Eight-class session classification |
| `sweep/report.py` | 1,047 | Markdown and JSON rendering |
| `sweep/ledger.py` | 706 | Run ledger plus shared helpers (lock, atomic write, time, Orca runner) |
| `sweep/commands.py` | 622 | CLI, `latest.json` in-place publication, trim of old reports, `DEFAULT_WINDOW` |
| `sweep/models.py` | 393 | Typed records |
| `sweep/asks.py` | 373 | Open-ask detection over parsed transcripts (pure function) |
| `sweep/scope.py` | 134 | Project scope |
| `asks/relay.py` | 387 | Scan, check (precheck) and send |
| `asks/store.py` | 199 | Ask ledger |
| `asks/commands.py` | 144 | CLI and Run binding |
| `asks/net.py` | 121 | Orca automation (`*/5 * * * *`, precheck `superclaude asks relay --check`) |
| `observe/sweepfile.py` | 346 | Reader of `latest.json` |

Tests: about 559 test functions under `tests/sweep/` and 51 under `tests/asks/`.

## Findings (architecture)

Severity scale: High blocks Stage 1 if ignored, Medium should be settled in the design, Low is a note.

### A1 (High): the shared helpers live in `sweep/ledger.py`, and `asks/` depends on three sweep files, not one
- `asks/store.py:27` imports `iso_utc, locked, parse_time, write_atomic` from `sweep/ledger.py`.
- `asks/relay.py:24-26` imports `ledger`, `LockTimeout`, `orca_runner` and `ASK_SOURCE_PREFIXES` (from `sweep/report.py:84`).
- `asks/commands.py:13-15,49-50` imports `ledger`, `orca_runner` and `sweep.probes` (`bind_run`, `Budget`, `BindingError`).
- Effect: moving only the ledger helpers (as the issue's Stage 1 says) leaves two other dependencies from `asks/` into the sweep. The engine's shared-helper package must also take `ASK_SOURCE_PREFIXES` (a constant of a data format, better in the ask module or `sweep/asks.py`) and the Run binding (`bind_run`), or the ask module must call the sweep through its public command only.
- No reverse dependency exists: `sweep/` and `observe/` do not import `asks` (only a comment at `sweep/report.py:83`). The module graph is one-way, so the extraction is a move, not a cycle break.

### A2 (High): the ask net's safety path depends on the sweep's JSON shape
- `asks/relay.py:42-58` runs `superclaude sweep run` as a subprocess and parses stdout JSON; `_scan` decides "ask coverage unknown" from fields that PR #1211 put in the sweep JSON.
- `check` (`relay.py:326`) fails open: any error returns 0 so the relay agent runs. Exit 1 happens only when a complete scan finds nothing pending.
- Effect: the sweep JSON is the contract between the two modules. Stage 1 must pin it (a contract test) before moving files, because a rename in the move would fail open silently (relay would run more, not less) and no test would notice unless it asserts the field names. Existing tests cover part of this (`tests/asks/test_asks.py`, `tests/sweep/test_asks.py`); the design should name a test that fails when the fields move.

### A3 (Medium): one allowlist for every read source
- `probes.py:61` `ALLOWED_ORCA` (12 templates, 7 verbs) and `:94` `ALLOWED_GIT` (4 entries), checked at `:305-321`, pinned by `tests/sweep/test_probes_allowlist.py:422-448`.
- The Orca pin test asserts the whole tuple, so any new read verb (a GitHub read, the planned watcher) changes the one pinned list for every consumer.
- Effect: per-module allowlists, as the issue asks, mean the sweep module keeps these two tuples and the pin test, and each later module adds its own tuple and its own test. The engine owns only the check function, not the lists.

### A4 (Medium): the schedule is spread over four places, one of them switched off
- `asks/net.py:22` `TRIGGER = "*/5 * * * *"` (disabled 2026-12-10, per the job context and issue 1285), `commands/sweep.md:22` and `core/HOW-WE-WORK.md:376` (coordinator, at most once every 5 minutes, WC-16), `/sc:sweep` by a person, and the relay's own `run_sweep` (`relay.py:42`, called from `check` and `send`), which starts a sweep each time the precheck runs.
- Effect: the relay precheck also runs the sweep, so with the automation on, the sweep runs every 5 minutes from the net and again from the coordinator pass. The engine's overlap lock must make a second start a no-op, not a second run. `sweep/commands.py:313` already has an advisory lock helper with a 50 ms poll that can be the base.
- Open point for the design: the process model (one scheduler, Orca precheck, or cron) cannot be settled from code; the net has proven unstable under Orca (issue 1285), which argues for a design that does not depend on one Orca automation.

### A5 (Medium): `latest.json` publication belongs to the sweep module, but its policy is engine-level
- `sweep/commands.py:44-50` (`LATEST_NAME`, `LATEST_BACKUP_NAME`), `:376-388` (in-place rewrite under `flock`, backup first), `:441` (trim of old reports), `:602` (only the default folder gets `latest.json`); reader at `observe/sweepfile.py:28-33`.
- Effect: "publication policy for quiet ticks" (later stage) needs the engine to decide whether to publish; today the sweep always publishes. Keep publication inside the sweep module for Stage 1 and expose the decision point only in a later stage.

### A6 (Low): `probes.py` has grown to 2,306 lines
- It grew by about 200 lines since the evaluation (PR #1207 and commit 21f661224). Splitting by source (Orca, git, transcripts, contracts) is a separate stage in the issue and is still correct; do not mix it with Stage 1 (it would break "no behaviour change" review).

### A7 (Low): the issue's file list omits `sweep/asks.py` and `sweep/scope.py`
- `sweep/asks.py` is a pure function over parsed records (no file, no Orca call); it is the best existing example of a "process" step and can move into the ask module's side of the boundary or stay with the sweep as its ask-coverage processor. The design should say which.

## Evidence for "extraction, not rewrite"
- Collect, classify and render are in separate files with typed models (`sweep/models.py`), and `sweep/asks.py` is pure. This supports the issue's M1 and M2 pass.
- The one-way import graph (A1) means the shared helpers can move to a new package and the old names can be re-exported from `sweep/ledger.py` during Stage 1, so every existing import and test continues to work unchanged. That matches the "existing tests pass unchanged" gate.

## Recommendations for the design stage
1. Start with a contract test over the sweep JSON fields the relay reads (A2), then move helpers.
2. Move `iso_utc`, `locked`, `parse_time`, `write_atomic`, `LockTimeout`, `orca_runner`, `utc_now` into the engine's shared package; keep re-exports in `sweep/ledger.py`; decide where `ASK_SOURCE_PREFIXES` and `bind_run` live (A1).
3. Keep the two allowlist tuples with the sweep module and its pin test; add the per-module declaration as a registry field (A3).
4. Have the engine own one schedule setting and an overlap lock, and make the relay's `run_sweep` go through it (A4).
5. Leave publication and the `probes.py` split to later stages (A5, A6).
6. Sequence Stage 1 after the paused ask-coverage plan (package `TASK-WF-remediationSourc-20261210-214456`, issue 1285), or fold in its changes, because both edit `asks/relay.py` and `sweep/` ask code.

## Not checked
- No test was run; all findings are static reads of `origin/integration`.
- The line numbers above were read on 2026-12-11 from cfb2db633; re-read before citing them after integration moves.
