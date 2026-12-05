# Sweep modularity evaluation (issue 757, owner decision C)

Date: 2026-12-04. Base: origin/integration 55fb2a574 (this worktree). Question from the owner: is the sweep modular enough to take decisions A and B of this issue and future extensions, or does it need a refactor, and if so as a new sub-issue named "Sweep Engine" (the engine owns run frequency and other central functions; modules such as the current sweep and the ask net own how input is gathered, ingested, processed and output)?

Grounding: codegraph `index_state: fresh`, `checked_at` 2026-12-04T06:34:50Z (readiness check of the design step; no file under `src/` changed since, only files under `.dev/`). Codegraph rows located code; every quoted fact was read as source. No Orca command ran (the launch-level guard blocks them), so no runtime behavior is claimed here.

## 1. Verdict

**Refactor: YES.** Build a Sweep Engine around the existing sweep, and move the sweep, the ask net and the planned change watcher onto it as modules. This is an extraction, not a rewrite: the sweep's own stages (collect, classify, render) stay as they are, because they are already separated and well tested.

What the verdict does not mean:

- Decisions A (publish `latest.json` in place) and B (ask coverage in the sweep JSON) do not need the refactor. Both are local changes inside the sweep and the ask relay. They go ahead in issue 757 now and move with the sweep module later.
- The watcher's scheduler hookup (work packages WP5 and WP6 of the design) should wait for the engine's module interface, or the watcher is built twice.

## 2. How I decided

I wrote eight checks that can each be answered from the code, ran them, and asked which failures block work this issue already has. A "fail" only counts toward the verdict when it blocks a named item.

| # | Check | Result | Evidence |
|---|---|---|---|
| M1 | Are the stages separate with typed hand-offs? | PASS | `sweep/commands.py` `run` calls `probes.collect(...)`, then `classify_all(...)`, then `render(...)` and `to_json(...)`, each taking and returning the typed models of `sweep/models.py` (`SweepInput`, `SweepResult`) |
| M2 | Is each stage tested on its own? | PASS | `tests/sweep/test_classify.py` (2,354 lines), `test_report.py` (2,103), `test_probes_allowlist.py` (3,459), `test_cli_contract.py` (1,969), `test_readonly.py` (606) |
| M3 | Can a new input source be added without editing existing source code? | FAIL | Every source is read inside `probes.collect` (one 2,107-line module, 121 symbols). The read-only boundary is two module-level tuples for all sources together: `ALLOWED_ORCA` (12 templates) and `ALLOWED_GIT` (4 forms). Neither allows a GitHub read, so the owner's merged-PR check cannot be added without widening the boundary for every source |
| M4 | Can a new consumer attach without editing the producer or another consumer? | FAIL | The ask net reaches the sweep by running `superclaude sweep run` as a subprocess and parsing its output (`asks/relay.py` `run_sweep`). The change watcher needs a new optional `step` parameter inside `asks.relay.check` (design section 10.1). Each consumer so far edits a neighbour |
| M5 | Does one component own run frequency, last-run state and health? | FAIL | The frequency of a sweep is set in three places: the Orca automation `*/5 * * * *` (`asks/net.py` `TRIGGER`), the coordinator's own pass "at most once every 5 minutes" (contract, "The sweep." and WC-16), and a person typing `/sc:sweep` ("Nothing starts it automatically", `commands/sweep.md`). The watcher would add a fourth (a cron line or the ask-net precheck). The only last-run record is `last_scan_at` in the Run ledger, written by the asks package |
| M6 | Is shared infrastructure outside domain modules? | FAIL | `asks/commands.py`, `asks/relay.py` and `asks/store.py` import `locked`, `write_atomic`, `iso_utc`, `parse_time`, `orca_runner` and `LockTimeout` from `sweep/ledger.py` (5 import statements). That module is the Run ledger plus its CLI plus generic lock, atomic-write and Orca-runner helpers, and it imports `RUN_ID_RE` and `parse_time` back from `probes.py` |
| M7 | Is the output one typed, versioned interface rather than text and copied constants? | PARTIAL | JSON v1 with `schema_version` and additive keys is good. But ask coverage is re-derived from report text (`asks/relay.py` `COVERAGE_MARK` repeats a string that `sweep/report.py` prints), `LATEST_NAME` exists in two modules with a pinning test, and the observer's cache comment relies on the rename swap (`observe/collector.py` `_read_sweep`: "a new run gives it a new inode") |
| M8 | Are gather and ingest separate (the owner's four stages)? | PARTIAL | Parsers (`parse_worker_show`, `parse_status`, `_contract_from_text`, `_tail_from_bytes`, `parse_time`) sit in `probes.py` beside the subprocess readers. Ask detection (`sweep/asks.py`, 373 lines) is called from `probes.py` during ingest |

Tally: 2 pass, 2 partial, 4 fail. The two passes are the reason the answer is "extract an engine", not "rewrite the sweep".

## 3. What the missing engine already cost in this issue

These are defects the debate found. The attribution to a missing engine is mine: the debate did not name one.

| Defect (debate id) | What happened | Missing central function |
|---|---|---|
| The ask net's sweep is not pinned to one Run (N1) | `run_sweep()` passes `--run` only "when given", so a precheck may scan several Runs and `single_run()` then refuses to relay. It blocks Phase A (LC10) | Someone must own the run parameters of a scheduled sweep |
| A watcher-owned fallback sweep (D3) | A fallback either moves `latest.json` to another scope or leaves untrimmed reports; rejected as a second producer | Someone must own "one producer per project" |
| The precheck time margin (INV-009) | The change step must fit inside a 120 s precheck whose sweep alone may take 110 s | Someone must own the time budget of a tick |
| Two ticks reading one observation (C-N2) | Hysteresis counted the same `latest.json` twice | Someone must own observation identity and last-run state |
| A second state file with its own lock and writer (F3, F4) | `locked` waits by default and `write_atomic` does not sync the folder, so `coord_watch` writes its own | One shared state layer |
| Ask coverage read from report text (decision B) | The relay re-reads Markdown to learn if coverage is complete | A typed output contract |
| A 3-way host gate (D1: LC1, LC2, LC10) | The design could not say where the watcher runs without live measurements | An engine that hosts modules |
| A timeout on every `orca terminal` read (owner addition) | A central function with no home: reads are scattered across `probes.py` and the coordinator's own commands | Engine-enforced timeouts |

## 4. What is already modular (so the refactor stays small)

- The pipeline inside `sweep run` is gather, process, output, with typed models between the stages (M1).
- The classifier is a pure function of its input; reports render from the result only.
- The ask net is already a separate package (`asks/`: `net.py` schedule, `relay.py` policy, `store.py` state, 661 lines) with its own state file and lock.
- The observer reads one file and nothing else (`observe/sweepfile.py`), through a validating parser.

## 5. Options

| Option | What it does | Covers | Cost and risk |
|---|---|---|---|
| 0. No refactor | Build the watcher as designed, one scheduler and one state layer per consumer | M1, M2 only | Each later extension adds a scheduler, a state file and a hook in a neighbour. Phase B (merged PRs) widens the single read-only boundary |
| 1. Move shared helpers only | Lift `locked`, `write_atomic` (fixed), `iso_utc`, `parse_time`, the Orca runner out of `sweep/ledger.py` | M6 | Small. Leaves M3, M4, M5 |
| 2. Engine plus modules (owner's proposal) | Engine owns frequency, locking, state, budgets and timeouts, wake transport, change primitives, publication policy. Modules own gather, ingest, process, output | M3 to M6, M8; helps M7 | Medium. Touches the S14 safety path, so it needs a no-behavior-change gate |
| 3. Option 2 plus splitting `probes.py` by source now | Orca, git, filesystem sources become separate files | M3 fully | Large, and premature: do it when the second input source (GitHub) arrives |

**Recommendation: Option 2, with the `probes.py` split deferred (Option 3 later).**

## 6. Proposed boundary (a starting point for the sub-issue, not a design)

| Owner | Responsibilities |
|---|---|
| Engine | Run frequency and schedule; overlap lock; last-run and health stamps; per-module state folder with one atomic writer and one lock; read budgets and timeouts (including every terminal read); the one Orca wake send and sender identity (`--from`); change-detection primitives (fingerprint, hysteresis, pending event, at-least-once); publication policy (when and how files are written, including `latest.json` in place); module registry and config |
| Module | Gather: how input is read, with its own declared read-only allowlist. Ingest: parse into typed rows. Process: classify or compare. Output: its formats and wake payload kinds |

How today's code maps:

| Today | Becomes |
|---|---|
| `sweep/probes.py` (readers, `Budget`, allowlists) | Sweep module: gather and ingest. Generic parts (`Budget`, argv checks, timeouts) move to the engine |
| `sweep/classify.py`, `sweep/scope.py`, `sweep/asks.py` | Sweep module: process |
| `sweep/report.py`, `_publish`, `_publish_latest`, `_trim_history` | Sweep module: output formats; the write policy moves to the engine |
| `sweep/ledger.py` Run ledger rules and `sweep ledger` command | Sweep module (its own state); generic helpers move to the engine |
| `asks/net.py`, `relay.py`, `store.py` | Ask net module: consumes the sweep module's output, relays asks. Its schedule moves to the engine |
| `coord_watch` (planned) | Module 3: consumes the sweep module's output, compares, wakes |
| `observe/sweepfile.py` | Reader of the sweep module's output contract; unchanged apart from decision A |

Questions the sub-issue must answer (I did not settle them):

1. The ask net and the watcher consume another module's output. How does a module read the output of another (a typed hand-off, or a file read as today)?
2. Process model: one process run by a scheduler on each tick, an Orca automation precheck, or cron. The host gate of design D1 moves into this decision.
3. Whether `issue_watch` (its own cron loop, `dispatch.py` with `LOOP_CAP_S`) should ever become a module. It is a precedent for cron plus lock, not part of this evaluation.
4. Module configuration and registration, and where module state lives.
5. The read-only boundary: per-module allowlists with a per-module test, replacing the single package-wide pin.

## 7. Suggested order

| Stage | Content | Gate |
|---|---|---|
| 0 (issue 757, now) | Decision A (`_publish_latest` in place) and decision B (`ask_coverage` in the JSON, relay prefers it). Both are local | The existing sweep and asks suites pass with their pins updated |
| 1 | Engine skeleton. Move the shared helpers (with the F3 and F4 fixes) out of `sweep/ledger.py`. Wrap the current sweep and the ask net as modules with no behavior change | Every existing test in `tests/sweep/` (about 12,900 lines) and `tests/asks/` (623) passes unchanged |
| 2 | The change watcher as module 3; schedule and health owned by the engine | The live checks of issue 757 |
| 3 | Publication policy: write the timestamped report pair only when something changed (phase A2 of issue 757) | Consumers of `report_path` checked |
| 4 | Split `probes.py` by source when GitHub reads are needed (merged-PR, claim-without-worktree) | Per-module read-only tests |

## 8. Effect on issue 757

| Item | If the sub-issue is filed | If it is not |
|---|---|---|
| D11 `latest.json` in place; D12 ask coverage in the JSON | Proceed in 757 now; they move with the sweep module | Same |
| D1 host gate and design packages WP5, WP6 | Wait for the engine's module interface; the watcher becomes module 3 | Build as designed |
| Phase A2 (publication policy) | Engine output policy (Stage 3) | A flag on `sweep run` in 757 |
| Phase B detectors | Modules on the engine | Extra code in `coord_watch` with its own GitHub read seam |
| Phase C terminal-read timeouts | Engine-enforced | Contract text plus a test |

## 9. Risks of the refactor

- The ask relay is the safety path for worker questions (S14). Stage 1 must change no behavior; the gate is the existing suites passing without edits.
- Stage 1 touches code with about 6,300 source lines (`sweep/`) and 661 (`asks/`). Moving helpers changes import lines in the files that use them and in their tests.
- The engine could grow into a framework with one user. The check against that: Stage 2 (the watcher) and Stage 1 (two existing modules) are three real modules before anything speculative is added.

## 10. Not checked

- Runtime cost or timing of any module (no live run).
- `issue_watch` beyond its scheduling pattern.
- Whether an Orca UI tab follows an in-place file change (decision A depends on it; live check LC11 in the requirements).
- Any test outside `tests/sweep/`, `tests/asks/` and `tests/observe/` that pins the current behavior.
