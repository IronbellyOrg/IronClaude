# Batch 19 Audit (Pass 2)

**Status**: Complete
**Files audited**: 11 / 11 assigned
**Date**: 2026-12-25
**Agent**: audit-analyzer
**Batch**: 19

All greps below were run over the live tree (`src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `.github/`) unless a narrower path is named. `.dev/` hits are treated as history only.

## Profiles

### `tests/swarm/test_bare_review_golden_regen.py`

| Field | Value |
|-------|-------|
| **What it does** | A one-shot helper, written as a pytest test, that rebuilds the frozen "golden" reference files for the bare-review comparison test. It runs the old `t2_normalize.py` script on fixed inputs and writes the results under `tests/swarm/fixtures/bare_review_v1/golden/<scenario>/`. It is skipped unless the environment variable `SWARM_REGEN_GOLDEN=1` is set (lines 122-128). |
| **Nature** | test (in practice a one-time artifact: a regeneration script in test form) |
| **References** | Grep `test_bare_review_golden_regen\|SWARM_REGEN_GOLDEN`: `tests/swarm/fixtures/bare_review_v1/golden/README.md:70` and `:73` (the regenerate instruction), `tests/swarm/fixtures/bare_review_v1/golden/_review_target.py:5`, `tests/swarm/test_bare_review_parity.py:16` (says the golden "was captured once" by this file), `tests/ci_support/timings.json:3404` (a timing entry). No hits in `src/`, `docs/`, `scripts/`, `plugins/`, `.github/`. |
| **CI/CD usage** | Collected by pytest (path `tests/swarm/`, name `test_*.py`), and `.github/workflows/test.yml:201` runs `pytest tests/swarm/ -m <marker>`. It always skips there, because no workflow sets `SWARM_REGEN_GOLDEN` (grep `SWARM_` in `.github/`: 0 hits). |
| **Superseded by / duplicates** | No superseding file found. `tests/swarm/test_bare_review_parity.py` is the permanent check that reads the golden files; it does not regenerate them. No replacement that regenerates by driving the command-line tool exists (grep for `SWARM_REGEN_GOLDEN` found only this file and its README). |
| **Risk notes** | Removing it changes no CI result (it always skips). The golden files it wrote are already committed (13 files under `golden/`, Glob). What is lost is the only code record of how the golden was produced. Leaving it as is misleads: the README tells a maintainer to run it, and it will fail. |
| **Recommendation** | FLAG: BROKEN REFS + STALE. The script it loads, `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py` (lines 57-65), no longer exists (Glob `**/t2_normalize*` under `src/`: 0 files), so with the variable set the test fails at its own assert on line 263. Its own README (`golden/README.md:74-76`) already says that after the script is deleted, regeneration "must drive the live CLI instead". Action for a developer: either rewrite the regeneration to drive `superclaude swarm run --lens bare-review`, or delete this file and replace `golden/README.md:63-79` and the mention at `test_bare_review_parity.py:16` with a note that the golden is frozen and has no regenerator. Evidence that would settle it: whether anyone still intends to re-bless the golden. Not DELETE, because three live files still name it. |
| **Verification notes** | Read the whole file (315 lines). Glob for `t2_normalize*` in `src/`: 0 files. Grep `t2_normalize` in the live tree: 30 mentions in 10 files, all prose or docstrings, none a file. Confirmed its other import still exists: `_truncate_target` at `src/superclaude/cli/swarm/preflight.py:875` and `_target_checksum` at `:1379`. Read `golden/README.md` in full and the first 70 lines of `test_bare_review_parity.py`. Checked `.github/` for the env variable. |

### `tests/swarm/test_t2_env_contract.py`

| Field | Value |
|-------|-------|
| **What it does** | Thirteen tests of `read_env`, the function that reads the proxy address, key and model names from environment variables (`T2ProxyUrl`, `T2ProxyKey`, `T2Model01` to `09`). It pins the variable names, the order of models, whitespace handling and the error that lists missing variables. |
| **Nature** | test |
| **References** | Grep `test_t2_env_contract`: `docs/swarm/runbook.md:148` (listed as the verification command for the env contract), `tests/ci_support/timings.json:3804`, and its own docstring line 11. |
| **CI/CD usage** | Collected by pytest by convention; `.github/workflows/test.yml:201` runs `pytest tests/swarm/ -m <marker>`. Not named individually in any workflow. |
| **Superseded by / duplicates** | Partial overlap with `tests/swarm/test_openai_compat.py:359-416`, which has 6 `read_env` tests (happy path, whitespace strip, missing address, missing key, missing models, all missing). This file has 7 checks that file lacks: the exact variable-name strings and the 9-slot limit (lines 49-60), all 9 slots collected (95-107), whitespace-only values counted as missing (122-132), the config object being read-only (135-145), the exact `missing` tuple (157, 165), the error message text (185-192) and reading the real process environment by default (202-217). So it is not a duplicate. |
| **Risk notes** | Removing it drops those 7 checks and breaks the command in `docs/swarm/runbook.md:148`. |
| **Recommendation** | KEEP: VERIFIED OK. The Pass 1 doubt (possible duplicate) does not hold: about half the tests are unique, the target exists, and a runbook names the file. |
| **Verification notes** | Read the whole file (217 lines). Confirmed the import target: `def read_env` at `src/superclaude/cli/swarm/transports/openai_compat.py:240`. Read `test_openai_compat.py:352-419` and compared test by test. Read `docs/swarm/runbook.md:138-152`. Not checked: that the four constants imported from `superclaude.cli.swarm.config` still hold the asserted values (the tests would fail in CI if not). |

### `tests/sweep/fixtures/captured-tab-map-1.json`

| Field | Value |
|-------|-------|
| **What it does** | A cleaned-up copy of one ccsession "tab map" file (a 3-line text file that links an Orca terminal pane to a Claude session id, a launch folder and a terminal handle), wrapped in JSON. It belongs to worker `ctx_4e3237d227c3` of the 2026-11-11 capture. |
| **Nature** | data (reference capture; no test reads it) |
| **References** | Grep `captured-tab-map` in the live tree: only `tests/sweep/fixtures/SOURCES.md:37` (its row in the fixture list) plus `SOURCES.md:9` (the prose saying the join with the `captured-worker-show-<n>.json` files was "Checked for all 5 workers"). Grep `captured-` over `*.py`, `*.sh`, `*.yml`, `*.toml` in `src/`, `tests/`, `scripts/`, `plugins/`, `.github/`: every captured fixture that is read is read by exact name, and no tab-map file is among them. |
| **CI/CD usage** | None. No workflow, Makefile target or test opens it. No test lists the fixture folder (grep `glob(\|iterdir(\|rglob(` in `tests/sweep/`: all hits are on temporary folders, none on `fixtures/`). |
| **Superseded by / duplicates** | The tests build their tab-map entries in code instead: `tests/sweep/conftest.py:354` writes an `orca-tabs/<pane_key>` file, and `tests/sweep/conftest.py:220` states that none of those "is ever a file under `tests/sweep/fixtures/`". Files 1 to 5 share one shape and differ only in ids. |
| **Risk notes** | Removing it changes no test. It would leave `SOURCES.md:37` and the join claim in `SOURCES.md:9` pointing at a missing file. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE (unread fixture). Action: either add one small test that pins the join the notes describe (the `file_name` of tab-map `<n>` equals `dispatch.assigneePaneKey` of `captured-worker-show-<n>.json` with `:` replaced by `+`), which would make all five files live, or delete the five files together with rows 37-41 and the join sentence in `SOURCES.md`. Evidence that would settle it: whether the owner wants the real capture kept as shape evidence. Not DELETE: it is documented reference data and its raw source sits only in `.dev/` history. |
| **Verification notes** | Read the file (10 lines) and `SOURCES.md` in full. Three greps as stated above. Read the relevant `conftest.py` grep lines. Not checked: whether the join stated in `SOURCES.md:9` actually holds against `captured-worker-show-1.json`, and whether the `.dev/` source file still exists. |

### `tests/sweep/fixtures/captured-tab-map-2.json`

| Field | Value |
|-------|-------|
| **What it does** | Same kind of cleaned-up tab-map copy as file 1, for worker `ctx_6a0e3e3baaee`. |
| **Nature** | data (reference capture; no test reads it) |
| **References** | Grep `captured-tab-map`: only `tests/sweep/fixtures/SOURCES.md:38`. No `.py` file names it (grep `captured-` over code files, see file 1). |
| **CI/CD usage** | None; no loader by name or by folder listing (same greps as file 1). |
| **Superseded by / duplicates** | Same shape as files 1, 3, 4, 5 (only the three ids differ). Tests use entries built in `tests/sweep/conftest.py:354`. |
| **Risk notes** | Removal changes no test; leaves `SOURCES.md:38` dangling. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE (unread fixture). Same action as file 1: decide for all five at once (pin with a join test, or delete with their `SOURCES.md` rows). |
| **Verification notes** | Read the file (10 lines). Same greps as file 1. Pass 1's remark that `SOURCES.md:9` says the joins were checked once by hand is confirmed ("Checked for all 5 workers"). |

### `tests/sweep/fixtures/captured-tab-map-3.json`

| Field | Value |
|-------|-------|
| **What it does** | Same kind of cleaned-up tab-map copy, for worker `ctx_7c86fffa9716`. |
| **Nature** | data (reference capture; no test reads it) |
| **References** | Grep `captured-tab-map`: only `tests/sweep/fixtures/SOURCES.md:39`. |
| **CI/CD usage** | None; no loader by name or by folder listing (same greps as file 1). |
| **Superseded by / duplicates** | Same shape as files 1, 2, 4, 5. Tests use entries built in `tests/sweep/conftest.py:354`. |
| **Risk notes** | Removal changes no test; leaves `SOURCES.md:39` dangling. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE (unread fixture). Same group decision as file 1. |
| **Verification notes** | Read the file (10 lines). Same greps as file 1. |

### `tests/sweep/fixtures/captured-tab-map-4.json`

| Field | Value |
|-------|-------|
| **What it does** | Same kind of cleaned-up tab-map copy, for worker `ctx_9a3728b21883`. |
| **Nature** | data (reference capture; no test reads it) |
| **References** | Grep `captured-tab-map`: only `tests/sweep/fixtures/SOURCES.md:40`. |
| **CI/CD usage** | None; no loader by name or by folder listing (same greps as file 1). |
| **Superseded by / duplicates** | Same shape as files 1, 2, 3, 5. Tests use entries built in `tests/sweep/conftest.py:354`. |
| **Risk notes** | Removal changes no test; leaves `SOURCES.md:40` dangling. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE (unread fixture). Same group decision as file 1. |
| **Verification notes** | Read the file (10 lines). Same greps as file 1. |

### `tests/sweep/fixtures/captured-tab-map-5.json`

| Field | Value |
|-------|-------|
| **What it does** | Same kind of cleaned-up tab-map copy, for worker `ctx_dad78c5c1332`. |
| **Nature** | data (reference capture; no test reads it) |
| **References** | Grep `captured-tab-map`: only `tests/sweep/fixtures/SOURCES.md:41`. |
| **CI/CD usage** | None; no loader by name or by folder listing (same greps as file 1). |
| **Superseded by / duplicates** | Same shape as files 1 to 4. Tests use entries built in `tests/sweep/conftest.py:354`. |
| **Risk notes** | Removal changes no test; leaves `SOURCES.md:41` dangling. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE (unread fixture). Same group decision as file 1. |
| **Verification notes** | Read the file (10 lines). Same greps as file 1. |

### `tests/sweep/fixtures/captured-worktree-current.json`

| Field | Value |
|-------|-------|
| **What it does** | A cleaned-up copy of the reply of `orca-ide worktree current --json` (the Orca tool's description of the worktree it is run in) from the 2026-11-11 capture. |
| **Nature** | data (reference capture; no test reads it) |
| **References** | Grep `captured-worktree-current`: only `tests/sweep/fixtures/SOURCES.md:34`. No code file names it. By contrast `captured-worktree-ps.json` is read (`tests/lifecycle/conftest.py:568`, `tests/sweep/test_probes_allowlist.py:409`). |
| **CI/CD usage** | None; no loader by name or by folder listing (grep `glob(\|iterdir(\|rglob(` in `tests/sweep/`, and `sweep/fixtures` in `tests/**/*.py`: only named reads from `tests/lifecycle/conftest.py:36` and `tests/run_ledger/test_dating.py:21`). |
| **Superseded by / duplicates** | No superseding file found. Its single worktree record is the same record as the first entry of `captured-worktree-list.json` (same id, path, head and timestamps, lines 6-60 against lines 7-60 there). |
| **Risk notes** | Removal changes no test; leaves `SOURCES.md:34` dangling. Its `projectId` (line 14) is `github:superclaude-org/superclaude_framework`, the old project id that the project's own rules say was corrected on 2026-11-26, so as shape evidence it shows an out-of-date value. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE (unread fixture) + STALE (old project id). Action: delete it with its `SOURCES.md:34` row, or add a test that reads it. If kept as evidence, add a line in `SOURCES.md` saying the project id is the pre-override value. Not DELETE without the owner's word, since it is documented capture evidence. |
| **Verification notes** | Read the file (65 lines) and compared it with `captured-worktree-list.json`. Greps as stated. Not checked: whether any sweep code calls `worktree current` at all (I only checked which fixtures the tests read). |

### `tests/sweep/fixtures/captured-worktree-list.json`

| Field | Value |
|-------|-------|
| **What it does** | A cleaned-up copy of the reply of `orca-ide worktree list --json`, cut from 28 worktrees to 2, from the 2026-11-11 capture. |
| **Nature** | data (reference capture; no test reads it) |
| **References** | Grep `captured-worktree-list`: only `tests/sweep/fixtures/SOURCES.md:12` (the cut rule) and `:33` (its row). No code file names it. The other `worktree-list` hits in tests (`tests/skills/test_issue_orca_worktree.py`, `tests/hooks/test_require_orca_worktree_agent.py:111`) are fake replies built in code and do not open this file. |
| **CI/CD usage** | None; no loader by name or by folder listing (same greps as the previous file). |
| **Superseded by / duplicates** | No superseding file found. Its first entry repeats `captured-worktree-current.json`. The fixture the tests actually use for worktree data is `captured-worktree-ps.json`. |
| **Risk notes** | Removal changes no test; leaves two `SOURCES.md` mentions dangling. Line 15 carries the same old project id as the previous file. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE (unread fixture) + STALE (old project id). Same action as `captured-worktree-current.json`; decide the two together. |
| **Verification notes** | Read the file (123 lines). Greps as stated. Confirmed `totalCount` is 2 (line 117), matching the cut rule in `SOURCES.md:12`. |

### `tests/troubleshoot/backtest/conftest.py`

| Field | Value |
|-------|-------|
| **What it does** | A pytest shared-setup file for the backtest folder. It defines two helpers ("fixtures"): `replay_scratch_root` (a throwaway folder for old-commit checkouts) and `catch_rate_output_dir` (a temporary folder for report output). |
| **Nature** | test (support file, loaded by pytest by the `conftest.py` naming convention) |
| **References** | Grep `replay_scratch_root\|catch_rate_output_dir` in the live tree: 2 hits, both the definitions (`tests/troubleshoot/backtest/conftest.py:21` and `:41`). No test asks for either helper by parameter name or by `usefixtures` string. |
| **CI/CD usage** | Loaded automatically whenever pytest collects `tests/troubleshoot/backtest/`. Grep `tests/troubleshoot` in `.github/`: 0 hits, so it runs only as part of a whole-suite run. |
| **Superseded by / duplicates** | The tests use pytest's built-in `tmp_path` instead: `tests/troubleshoot/backtest/test_git_replay_integration.py:95-112` passes `scratch_root=tmp_path`, and `tests/troubleshoot/backtest/test_catch_rate_aggregation.py:111-121` writes the report to `tmp_path`. The checkout helper makes its own temporary folder when none is given (`tests/troubleshoot/backtest/git_replay.py:184`). |
| **Risk notes** | Removing the file changes no test result: neither helper is requested and the file has no autouse setup or hooks. |
| **Recommendation** | FLAG: STRUCTURAL ISSUE (two unused fixtures, which is the whole file). Action: delete the file, or switch `test_git_replay_integration.py` and `test_catch_rate_aggregation.py` to use the two helpers. Deleting is the smaller change. Evidence that settles it: a full run of `uv run pytest tests/troubleshoot/backtest/` with the file removed. Not DELETE here, because I did not run that. |
| **Verification notes** | Read the whole file (50 lines): no autouse fixture, no `pytest_*` hook, no import side effects. Grep for both fixture names across `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `.github/`. Grep `tmp_path\|tempfile\|mkdtemp` in the backtest modules to see what the tests use instead. |

### `tests/troubleshoot/e2e-backtest-scenarios.md`

| Field | Value |
|-------|-------|
| **What it does** | A prose list of six replay scenarios (E1 to E5, plus a "waiver re-green" case) for the troubleshoot hardening checks, each with steps, expected outcome and the requirement it covers. |
| **Nature** | doc |
| **References** | Grep `e2e-backtest-scenarios` in `src/`, `tests/`, `docs/`, `scripts/`, `plugins/`, `.github/`, `Makefile`, root `*.md` and `*.toml`: 0 hits. Only `.dev/` history and this audit's own files mention it. |
| **CI/CD usage** | None. It is Markdown under `tests/`, not collected by pytest and not named in any workflow. |
| **Superseded by / duplicates** | Superseded in substance by executable tests that did not exist when it was written: `tests/troubleshoot/backtest/test_backtest_e1.py` to `test_backtest_e5.py` and `tests/troubleshoot/backtest/test_waiver_regreen.py`. Their docstrings say they map "1:1 to RELEASE-SPEC §8.3" for the same scenarios (for example `test_backtest_e1.py:8`). |
| **Risk notes** | Removing it breaks nothing. Keeping it unchanged tells a reader that the replays are not automated, which is false. |
| **Recommendation** | FLAG: STALE. Claims checked: (1) FALSE: "the NFR-1 replay suite that executes them is deferred to milestone M5" and "not pytest-collected" (lines 4-5, 8): the six replay test files above exist and are collected. (2) FALSE: "The 13 unit + 5 integration tests in this directory" (line 7): the directory now holds 30 test files at the top level and 13 more in `backtest/` (Glob). (3) OUT OF DATE: E4 speaks of "PRD `_evaluate_gate`" (lines 33-34), but `src/superclaude/cli/prd/` no longer exists (Glob: 0 files); the only source file matching `_evaluate_gate\|def gate_passed` is `src/superclaude/cli/pipeline/gates.py`. (4) TRUE: the four hardening checks H1 to H4 it names exist as reference files under `src/superclaude/skills/sc-troubleshoot-protocol/refs/` (Glob: 4 files). (5) TRUE: the scenario-to-check mapping (E1 to H1, E2 and E3 to H3, E4 to H2, E5 to H4) matches the test docstrings. Action: rewrite the opening paragraph to point at `tests/troubleshoot/backtest/`, or delete the file since the test docstrings now carry the same content. Not DELETE without that choice, because the scenario text itself is still accurate. |
| **Verification notes** | Read the whole file (50 lines). Grep for its name. Glob of `tests/troubleshoot/**` to count test files. Read `test_backtest_e1.py:1-90` and the docstring lines of `e2` to `e5` and `test_waiver_regreen.py`. Note: the old-commit half of each replay test is skipped on a shallow clone (`test_backtest_e1.py:26-33`), so on default CI checkouts those halves do not run. Not checked: the location or current text of "RELEASE-SPEC v1.1.0 §8.3". |

## Broken References Found
- [ ] `tests/swarm/test_bare_review_golden_regen.py:57` -> `src/superclaude/skills/sc-bare-review/scripts/t2_normalize.py` : the script the regenerator loads is gone, so the command documented at `tests/swarm/fixtures/bare_review_v1/golden/README.md:70` cannot succeed.

## Remaining / Not Audited
- (none)

## Summary
- KEEP: 1 | MOVE: 0 | DELETE: 0 | FLAG: 10 | Broken references: 1

Skipped or not checked: I ran no tests (read-only audit, no shell), so "removal changes no test" for the conftest and the seven unread fixtures rests on greps, not on a run. I also did not open the `.dev/` capture source to confirm the fixtures can be recreated.
