# Group 11: Smaller CLI packages and the non-CLI Python packages (Pass 3)

**Status**: Complete
**Files in group**: 164 (133 under `src/superclaude/cli/{asks,issue_pipeline,estimate,issue_watch,sweep,recommend,engine,reflect,coord_watch,coord_standing,evidence}`, 22 `pr_submit`, 5 `pm_agent`, 4 `execution`)   **Profiled**: 4   **Sampled / directory-assessed**: 32 files read in whole or in part, 14 directories assessed
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Medium

## Directory-level assessments

All paths below are under `src/superclaude/`. "Reached" means a production line outside tests imports or registers it.

| Directory | Files | Reached from | Health | Cross-directory duplication |
|---|---|---|---|---|
| `cli/asks` | 17 | `cli/main.py:604-606` (`asks` command); `cli/engine/registry.py:15` (tick module); imported by `coord_watch/target.py:20`, `coord_standing/owned.py:19-20` | Live | Reuses `engine` and `sweep` helpers well. Own copies: origin read (`relay.py:307`), project-folder key (`relay.py:174`), `_fsync_dir` (`decision_store.py:241`), `_now` (`commands.py:57`) |
| `cli/coord_standing` | 7 | `cli/main.py:608-610` (`coordinator-standing`) | Live | Re-implements the sweep's Orca reply check and worker-list paging (`owned.py:78-137`), with one behaviour gap (see FLAG 3) |
| `cli/coord_watch` | 9 | No `main.py` command. Loaded by string at `cli/engine/registry.py:16`; also `asks/module.py:194`, `sweep/inbox_source.py:139` | Live (Pass 1 KEEP for all 9) | Origin read copied from `asks/relay.py` (`target.py:45-63`) |
| `cli/engine` | 12 | `cli/main.py:612-614` (`engine`); imported by asks, sweep, coord_watch, coord_standing, `estimate/record_time.py` | Live; the shared home for clock, lock, atomic write and the Orca runner | Canonical for `utc_now`, `iso_utc`, `parse_time`, `write_atomic`, `locked`, `orca_runner`. Not all packages use it |
| `cli/estimate` | 16 | `cli/main.py:625-627` (`estimate`); also loaded by stub files under `.dev/estimation/tools/` (hidden path, `importlib.import_module`) | Live, but the most self-contained: imports nothing shared except `engine` in `record_time.py` | Three near-identical subprocess wrappers inside one package; own origin parser; own bare-`orca` call |
| `cli/evidence` | 5 | `cli/main.py:629-631` (`evidence`); skills and hooks name the command | Live | Own `_fsync_dir` and atomic save (`spool.py:101`, `spool.py:300-311`) |
| `cli/issue_pipeline` | 16 | `cli/main.py:592-594` (`issue-pipeline`) | Live; depends on `issue_watch` for the runner | Own `_fsync_dir` (`approval_record.py:78`), own atomic rewrite (`handoff.py:513-528`) |
| `cli/issue_watch` | 15 | `cli/main.py:588-590` (`issue-watch`); imported by `issue_pipeline` (many), `asks/relay.py:29` | Live; has the one designed subprocess runner (`runner.py:67`) | Two `_fsync_dir` copies inside the same package (`audit.py:154`, `record.py:464`); two `_now` copies (`dispatch.py:141`, `first_run.py:79`); four hand-written atomic writes |
| `cli/recommend` | 12 | `cli/main.py:576-578` (`recommend`) | Live; `models.py` dead (already tracked in Pass 2) | Atomic write block in `cache.py:173-195` is the same pattern as `reflect/runner.py:92-111` |
| `cli/reflect` | 10 | `cli/main.py:584-586` (`reflect`) | Live; depends on `cli/swarm`, `cli/pipeline`, `pr_submit` | Own `_git` (`config.py:62`), own atomic write (`runner.py:92`) |
| `cli/sweep` | 14 | `cli/main.py:596-598` (`sweep`); `cli/engine/registry.py:14` | Live; `probes.py` is 3405 lines | Own Orca binary rule, own GitHub URL rule, own project-folder key, own `_utcnow` |
| `pr_submit` | 22 | No CLI command. `cli/reflect/commands.py:105,112,197` import `contract_setup`; the pull-request skill imports the rest (`skills/sc-pr-submit-protocol/SKILL.md:98`) | Live | Own atomic write without cleanup (`contract_setup/writer.py:184-190`); own `_redact` (`run_log.py:67`, not compared with `cli/evidence/secrets.py:238`) |
| `pm_agent` | 5 | Not tests-only: `src/superclaude/__init__.py:12-14` and `pytest_plugin.py:14-17`; the plugin is an entry point at `pyproject.toml:70-71` | Live as the shipped pytest plugin. No CLI, skill or hook uses it | Same purpose as two `execution/` modules (see matrix) |
| `execution` | 4 | Only `parallel.py`, by `cli/swarm/dispatch.py:116` | 1 of 4 files does real work | `reflection.py` and `self_correction.py` already tracked in Pass 2 as FLAG |

**Answer to "do sweep, coord_watch, observe and engine overlap in what they read?"**
- `cli/engine` holds the shared Orca runner and the Run-list reader (`engine/orca.py:31-143`).
- `cli/sweep` is the main reader of worker lists, task lists, `worktree ps` and saved conversations (`sweep/probes.py:2487,2554,2904,3330`).
- `cli/coord_watch` does not re-read them. It takes the sweep's result from the tick hand-off and adds one Run-list read through `engine.orca` (`coord_watch/target.py:76`). That is a clean layering.
- The overlap is elsewhere. `orca worktree list --json` is read independently at `sweep/ledger.py:485`, `coord_standing/owned.py:141` and `estimate/collect.py:108`. The worker list is paged independently at `sweep/ledger.py:287` and `coord_standing/owned.py:104`.
- The `~/.claude/projects` folder is located in five places: `asks/module.py:144`, `coord_standing/evidence.py:102`, `estimate/transcripts.py:35`, `sweep/commands.py:173`, `sweep/probes.py:3338`.
- `cli/observe` belongs to Group 10. I only saw that `observe/adapter.py:29` holds its own worker-list command line; I did not read it.

## Profiles

### `src/superclaude/cli/estimate/collect.py`
| Field | Value |
|---|---|
| What it does | Copies each claim's estimate record from every checkout and Orca worktree into a shadow folder, and adds merged paths from read-only GitHub calls. |
| Nature | Python module of the `superclaude estimate` command. |
| References | Package registered at `cli/main.py:625-627`. I did not grep the importer of this single module. Test: `tests/estimate/test_collect.py`. |
| Similar files | `parse_origin_url` (`:38-67`) is about 95% the same as `issue_watch/launch.py:376-400` (estimated by reading). `_run_git` (`:70-76`) has the same body as `estimate/visibility.py:38-44`. `_orca_paths` (`:105-120`) is a third reader of `orca worktree list`. |
| Superseded? | Not as a file. Its helpers have shared versions: `issue_watch/launch.parse_origin`, `engine/orca.orca_runner`. |
| Currently used? | Yes, by the registered command group. |
| Recommendation | FLAG. It runs the bare name `orca` (`:108`) and ignores `ORCA_CLI_COMMAND`, while `sweep/probes.py:68` says "never bare orca" and `install_user_setup.py:291-294` says a bare `orca` on Linux is usually the GNOME screen reader. It also does not check the reply's `truncated` flag (grep `truncated` in the file: 0 hits), which `coord_standing/owned.py:145` does. Action: call `engine.orca.orca_runner` and reuse `launch.parse_origin`. |

### `src/superclaude/cli/coord_standing/owned.py`
| Field | Value |
|---|---|
| What it does | Reports which worktrees of the project have a worker under the coordinator's Run. Read-only. |
| Nature | Python module of the `superclaude coordinator-standing` command. |
| References | `coord_standing/commands.py:26`. |
| Similar files | `_call` (`:78-101`) is about 85% the same as `sweep/ledger.py:249-271`; `read_workers` (`:104-137`) is about 80% the same as `sweep/ledger.py:287-320` (both estimated by reading). |
| Superseded? | No. |
| Currently used? | Yes. |
| Recommendation | FLAG. The sweep's copy handles a worker-list reply that has no `page` object (`sweep/ledger.py:308-312`, comment cites Orca 1.4.295 and issue 1599). This copy does not: at `:128-130` a reply without `page` returns after the first 100 rows. A Run with more than 100 workers would then be reported with workers missing. Action: reuse the sweep's pager or port the branch. What settles it: one live `orchestration worker-list --limit 100 --json` reply from the installed Orca showing whether `page` is present. |

### `src/superclaude/cli/estimate/visibility.py` and `survey.py` (one finding)
| Field | Value |
|---|---|
| What it does | `visibility.py` decides whether a repository is public and routes output; `survey.py` counts claim comments across repositories. |
| Nature | Python modules of the `superclaude estimate` command. |
| References | `estimate/collect.py:31`, `estimate/transcripts.py:29-30`. |
| Similar files | `visibility._run_gh` (`:38-44`), `survey._run_gh` (`:48-55`) and `collect._run_git` (`:70-76`) are three copies of one wrapper in one package. They differ only in timeout (60, 120, 60 seconds) and in what a failure returns (empty text, or the error text in `survey`). |
| Superseded? | By `issue_watch/runner.py:67-130` in design, though that one returns a richer result. |
| Currently used? | Yes. |
| Recommendation | FLAG (low). Keep one wrapper in the package with a timeout argument. |

### `src/superclaude/execution/__init__.py`
| Field | Value |
|---|---|
| What it does | Exposes the thread-pool executor and defines `intelligent_execute`, `quick_execute`, `safe_execute`. |
| Nature | Python package file, 227 lines. |
| References | Package imported at `cli/swarm/dispatch.py:116` (for `parallel` only). Pass 1 found 0 callers of `intelligent_execute`. |
| Similar files | Its two unused engines do the job `pm_agent` does: see matrix. |
| Superseded? | The confidence and error-learning parts, by `pm_agent` (the copy that has tests and a shipped entry point). |
| Currently used? | Only as the package that holds `parallel.py`. |
| Recommendation | KEEP the file. The trim is already tracked in Pass 2 (FLAG on `reflection.py` and `self_correction.py`). New relation: `pm_agent` is the live twin, which supports that Pass 2 action. |

Files of this group already in `pass2/index.tsv`, auto-KEEP with no new relation unless noted:
- `cli/asks/relay.py` (KEEP). New: its origin read is copied in `coord_watch/target.py`.
- `cli/engine/contract.py`, `cli/engine/discover.py`, `cli/engine/workspace.py` (KEEP).
- `cli/issue_pipeline/brief.py`, `claim_status.py`, `cli.py` (KEEP).
- `cli/issue_watch/github.py` (KEEP).
- `cli/recommend/models.py` (FLAG, dead data class).
- `cli/reflect/ensemble.py` (KEEP).
- `execution/reflection.py`, `execution/self_correction.py` (FLAG).

## Duplication Matrix

All percentages are estimated by reading; none of these pairs is in the computed tables. The computed table `same-name-pairs.md` lists same-named files in this group (for example `asks/policy.py` vs `coord_watch/policy.py` at 35%, all others 16% or less); I read none as duplicates, the shared names are generic (`commands.py`, `module.py`, `state.py`, `cli.py`).

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| `cli/issue_watch/launch.py:376-400` (`parse_origin`) | `cli/estimate/collect.py:38-67` (`parse_origin_url`) | ~95% of the fragment | Type check on input only. Both say they copy `skills/sc-issue-protocol/scripts/origin_repo.py:86` | FLAG: `collect.py` imports `launch.parse_origin`, as `asks/relay.py:29` already does |
| `cli/issue_watch/launch.py:379-382` | `cli/sweep/probes.py:1641-1661` (`_origin_repo`) | Same purpose, different rule | The sweep also accepts `ssh://git@github.com/` and `https://user@github.com/`, and lower-cases the result | FLAG: the same checkout can be a GitHub project for the sweep and not for the watcher and the ask relay. Decide one accepted set |
| `cli/sweep/ledger.py:249-271` (`_call`) | `cli/coord_standing/owned.py:78-101` (`_call`) | ~85% | Error class and wording; `owned` also catches `OSError` | FLAG: one shared reply check in `engine/orca.py` |
| `cli/sweep/ledger.py:287-320` (worker paging) | `cli/coord_standing/owned.py:104-137` | ~80% | Only the sweep handles a reply with no `page` object | FLAG: behaviour gap, see profile |
| `cli/asks/relay.py:307-324` (`origin_repo_name`) | `cli/coord_watch/target.py:45-63` (`_origin_name`) | ~85% | The watcher adds `-C <root>` and a policy check; a third variant at `asks/decision_store.py:657-663` | FLAG (low): one function with an optional root |
| `cli/engine/orca.py:97-115` (binary lookup) | `cli/sweep/probes.py:339-341`; `cli/issue_watch/launch.py:333-373`; `cli/estimate/collect.py:108` | Same purpose, four rules | engine: env var, else `orca-ide`, else `orca`, absolute path. sweep: env var, else `orca-ide`, never `orca`. issue_watch: `orca-ide` then `orca`, each probed with `skills list`. estimate: bare `orca` only | FLAG: conflicting rules; `estimate` is the outlier |
| `cli/asks/relay.py:174-175` (`_project_key`) | `cli/sweep/probes.py:2215-2217` | 100% of the fragment | Argument type only | FLAG (low): import one. `coord_standing/evidence.py:105-110` holds a third form that also tries `/` to `-` only |
| `cli/asks/module.py:139-158` (`_transcripts`) | `cli/sweep/probes.py:3330-3367` (`_read_transcripts`) | ~40% | Both locate a project's saved conversations with the same symlink guard; the docstring at `asks/module.py:142` says "as in `probes._read_transcripts`" | KEEP both; note the guard is written twice |
| `_fsync_dir` at `cli/issue_pipeline/approval_record.py:78` | `cli/issue_watch/audit.py:154`, `cli/issue_watch/record.py:464`, `cli/evidence/spool.py:101`, `cli/asks/decision_store.py:241` | 100% for the first three; ~90% for the last two (no `O_DIRECTORY` flag) | Flag only | FLAG: one helper next to `engine/state.write_atomic` |
| `cli/engine/state.py:65-79` (`write_atomic`) | `cli/reflect/runner.py:92-111`; `cli/recommend/cache.py:173-195`; `pr_submit/contract_setup/writer.py:184-190`; `cli/issue_watch/cycle.py:574-589`; `cli/issue_watch/dispatch.py:190-200`; `cli/issue_watch/first_run.py:167-184`; `cli/evidence/spool.py:300-311`; `cli/issue_pipeline/handoff.py:513-528` | Same pattern, 9 copies in this group | Durability differs: only `engine`, `cycle`, `spool`, `handoff` sync to disk. `writer.py` leaves its temp file behind if the rename fails. `dispatch.py` uses a fixed temp name | FLAG: see finding 4 |
| `cli/engine/clock.py:50` (`utc_now`) | `cli/asks/commands.py:57`, `cli/issue_watch/dispatch.py:141`, `cli/issue_watch/first_run.py:79`, `cli/sweep/probes.py:2207` | 100% (one line) for the three I read; `asks/commands.py:57` seen by signature only | None | FLAG (low): import `utc_now` |
| `execution/reflection.py` (`ReflectionEngine`, proceed at 70%) | `pm_agent/confidence.py` (`ConfidenceChecker`, 70% and 90% bands) | ~0% shared code, same purpose | Different checks and weights | Already tracked in Pass 2 (FLAG on `reflection.py`); `pm_agent` is the live one |
| `execution/self_correction.py` (writes `docs/memory/reflexion.json`) | `pm_agent/reflexion.py` (writes `docs/memory/solutions_learned.jsonl`) | ~0% shared code, same purpose | Two error-memory stores in one folder | Already tracked in Pass 2 (FLAG on `self_correction.py`) |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

No whole file is a copy of another, so there is no CONSOLIDATE, MOVE or DELETE. All findings are FLAG (code change by a developer).

1. **FLAG `cli/estimate/collect.py:108`**: runs bare `orca`, against the rule in `sweep/probes.py:68` and the warning in `install_user_setup.py:291-294`. Action: use `engine.orca.orca_runner`. Settled by: running `superclaude estimate` collection on a host where only `orca-ide` is on the path. The failure is my reasoning from the code; I did not run it.
2. **FLAG origin URL rule**: `issue_watch/launch.py:379-382` and `estimate/collect.py:41-44` accept two URL forms; `sweep/probes.py:1641-1644` accepts four. Action: one parser, one accepted set. Settled by: an owner decision on whether `ssh://` and credential-bearing URLs count.
3. **FLAG `cli/coord_standing/owned.py:128-130`**: worker paging stops after page one on a reply without a `page` object; the sweep's copy handles it (`sweep/ledger.py:308-312`). Settled by: one live reply from the installed Orca.
4. **FLAG atomic-write family**: nine copies in this group (listed in the matrix), eight more outside it found by grep (`cli/contract.py:45`, `cli/init_lite.py:221`, `cli/install_hooks.py:516`, `cli/observe/export.py:276`, `cli/review/decide/contract.py:604`, `cli/review/decide/eval/runner_env.py:159`, `cli/swarm/normalize.py:264`, `cli/swarm/reduce.py:333`). Action: one text/bytes helper beside `engine/state.write_atomic`. Smallest first step: `pr_submit/contract_setup/writer.py:184-190`, the only one with no cleanup.
5. **FLAG `_fsync_dir`**: five copies, two of them in `cli/issue_watch` itself.
6. **FLAG subprocess wrappers in `cli/estimate`**: three copies (`visibility.py:38`, `survey.py:48`, `collect.py:70`).
7. **FLAG project-folder key and location**: `_project_key` twice, a third form in `coord_standing/evidence.py:105`, and `~/.claude/projects` spelled in five files.
8. **FLAG (low) origin read**: `asks/relay.py:307`, `coord_watch/target.py:45`, `asks/decision_store.py:657`.
9. **FLAG (low) `_now` copies**: four one-line copies of `engine/clock.utc_now`.

Already tracked in Pass 1/2, not re-flagged: `cli/recommend/models.py` (dead), `execution/reflection.py`, `execution/self_correction.py` (never called).

## Broken References Found

None. I checked the five docstrings in `cli/estimate` that say to run `.dev/estimation/tools/<name>.py` (`acquire.py:6`, `build_dataset.py:3`, `survey.py:8`, `table.py:3`, `transcripts.py:3`): the targets exist and are stub files that load the `cli/estimate` module.

## Remaining / Not Audited

- I did not read 10 to 15 files per directory. I read 32 files across 14 directories, chosen by grep for duplicate helpers. Thinnest coverage: `cli/reflect` (1 fragment), `cli/recommend` (1 fragment), `cli/evidence` (1 fragment), `cli/issue_pipeline` (1 fragment), `pr_submit` (1 fragment plus `__init__` grep), `cli/coord_watch` (1 file).
- Not opened at all: `sweep/classify.py`, `sweep/report.py`, `sweep/models.py`, `sweep/commands.py`, every `asks/decision_*.py` except `decision_store.py`, `issue_watch/record.py`, `issue_watch/github.py`, `estimate/acquire.py`, `rebuild.py`, `records.py`, `table.py`, `pr_submit/fsm.py`, `reviewers.py`, `merge_guard.py`.
- Not compared: `pr_submit/run_log.py:67` (`_redact`) with `cli/evidence/secrets.py:238` (`redact`); `issue_watch/predicates.py:38,53` (`parse_utc`, `format_utc`) with `engine/clock.py`; the append-and-sync log writers (`issue_watch/audit.py`, `record.py`, `pr_submit/run_log.py:137`, `sweep/commands.py:202`).
- `cli/observe` and `cli/pipeline` belong to Group 10 and were not read.
- No code was run. Every behaviour claim is from reading.

## Summary
- DELETE: 0 | CONSOLIDATE: 0 | MOVE: 0 | FLAG: 9 | KEEP: 14 (directory level) | Broken references: 0

## Notes
- Every package in the group is reached from production. `coord_watch`, `pr_submit`, `pm_agent` and `execution` have no CLI command but each has a real importer (cited in the table).
- `pm_agent` is not tests-only: it is the shipped pytest plugin. Nothing else in the product uses it.
- The engine package was created to hold shared helpers (its docstrings say "moved here from `cli/sweep`"). The newer packages (`asks`, `coord_watch`, `coord_standing`) use it; the older ones (`issue_watch`, `issue_pipeline`, `estimate`, `reflect`, `recommend`, `pr_submit`) do not. That split explains most of the duplicate families.
- Several copies are deliberate and pinned by tests rather than imports (comments at `sweep/ledger.py:281-283`, `sweep/inbox_source.py:39`, `asks/policy.py:25-26`; test names `tests/issue_watch/test_origin_parity.py`, `tests/issue_watch/test_find_orca_parity.py`, `tests/engine/test_orca_identity.py`). I did not open those tests. A developer removing a copy must check the import-boundary tests (`tests/engine/test_import_boundaries.py`, `tests/run_ledger/test_imports.py`) first.
