# Group 12: Tests (Pass 3)

**Status**: Complete (sampling below the 10 to 15 files per directory that the medium tier asks for; see "Remaining / Not Audited")
**Files in group**: about 1500 (orchestrator's figure; I found 39 top-level folder names under `tests/`, not 45)   **Profiled**: 5   **Sampled / directory-assessed**: 12 directories, 24 files read in full or in the relevant part, plus grep over all of `tests/`
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Medium

## Directory-level assessments

| Directory | Purpose | Health | Cross-directory duplication | Files I actually read |
|---|---|---|---|---|
| `tests/` (root: 4 files) | Global pytest setup, two loose tests | Mostly healthy. `conftest.py` carries 5 fixtures that only `tests/unit` uses, and a comment about a folder that does not exist. | None | `conftest.py` (all 318 lines), `test_progress.py` (lines 1-40) |
| `tests/unit` (13 test files) | Catch-all. Its targets are four unrelated areas: `superclaude.pm_agent` (4 files plus the pollution guard), the ccsession scripts (3 files), `superclaude.cli.doctor` / `install_*` (3 files), and core text rules (2 files). | Tests are live: every import target exists. The folder name says nothing about the target. | Overlaps in purpose with `tests/cli`, which already holds 10 `test_install_*.py` files. No file content is duplicated. | `test_cli_install.py` (lines 1-60); import lines of all 13 by grep |
| `tests/integration` (1 test file) | Tests the pytest plugin `superclaude.pytest_plugin` | Healthy. Single-file folder. | None | Import lines by grep only |
| `tests/pipeline` (33 test files) | Tests `src/superclaude/cli/pipeline/` (28 modules) | All import targets exist. Production code outside the package imports only 3 of those modules (`process`, `frontmatter`, `models`), so about 26 test files cover modules that no code outside `cli/pipeline` imports. One test can never run here (see FLAG 1). | None | `conftest.py`, `test_release_gate_validation.py` (lines 1-140); import lines of all 33 by grep |
| `tests/audit` (102 files) | Tests `src/superclaude/cli/audit/` | 46 of the test files import `superclaude.cli.audit`. `src/superclaude/cli/main.py` registers no audit command (grep `audit\|pipeline` in `main.py`: only the `issue_pipeline` lines 592 and 594). Already tracked in Pass 1/2 (20 `tests/audit` rows in `pass2/index.tsv`). | None with `tests/audit-trail` | None read; grep counts only |
| `tests/audit-trail` (4 files) | A helper for recording audit lines, plus its own self-test | Already tracked in Pass 2 as a four-file island (FLAG). | Shares only a name with `tests/audit`. `tests/asks/conftest.py` vs `tests/audit-trail/conftest.py`: 14% (computed). | None (Pass 2 profiled all four) |
| `tests/cli` (206 files; `eval/` 76 tests, `reflect/` 40 tests) | `tests/cli/eval` tests `cli/eval`, `tests/cli/reflect` tests `cli/reflect`, the top level tests installers and commands | No overlap between `tests/cli/eval` and the rest of `tests/cli`: different targets. | Same-name files in other folders are unrelated (computed overlaps 11% to 24%). | None read; file lists and the computed table |
| `tests/commands` (25 test files) | Text checks on command files | Live. Heavy copy and paste of one small parser (FLAG 7). | 13 private copies of a frontmatter parser | The parser in all 13 files (grep with 9 lines of context) |
| `tests/skills` (230 files) | Tests skill scripts and skill text | Live. Script-loading and git helper boilerplate is repeated per file (FLAG 5, 6). | Same helper families as `tests/vcs`, `tests/worktree_cleanup`, `tests/sweep` | `test_plan_gate.py` and `test_plan_gate_head.py` (lines 1-75 each); the loader in 8 `test_issue_*.py` files |
| `tests/swarm` (153 files) | Tests `cli/swarm` | Live. Two skip branches can no longer trigger (see Notes). Golden fixtures are copied per scenario on purpose. | 2 groups of 3 byte-identical golden files | `test_reduce.py` (465-504), `test_inv012_tui_opt_in.py` (425-464) |
| `tests/troubleshoot` (186 files) | Text checks on the troubleshoot skill, plus `backtest/`, which replays old commits | Live. The skip guard in `backtest/_impl_guard.py` no longer triggers: all three reference files it looks for exist. | None found | `backtest/_impl_guard.py` (all) |
| Folders with a `conftest.py` (25 of them) | Per-package fakes and guards | Each is self-contained. Five small helpers are re-written in two or three places (FLAG 3 to 6). | See matrix | `asks`, `run_ledger`, `pipeline` and root in full; `observe` 1-100, `worktree_cleanup` 1-180, `org_rulesets` 1-100, `sweep` 1-52, `vcs` 28-117, `issue_watch` 50-124; function names of all 25 by grep |

## Profiles

### `tests/pipeline/test_release_gate_validation.py`
| Field | Value |
|---|---|
| What it does | Four tests of the planning pipeline's release-gate rule, plus one "exit criteria" test that checks 18 artifact folders exist. |
| Nature | pytest module |
| References | Found by pytest convention (`pyproject.toml:103`, `testpaths = ["tests"]`). I did not grep its file name elsewhere. |
| Similar files | None |
| Superseded? | No |
| Currently used? | Four tests run. `test_all_deliverable_types_present` (lines 126-139) is always skipped: line 130 hard-codes `/config/workspace/SuperClaude_Framework/.dev/releases/complete/v.2.11-roadmap-v4/tasklist/artifacts`, a path on another machine in another repository, and line 132 skips when it is absent. |
| Recommendation | FLAG: delete the one test method (lines 123-139). Evidence that settles it: the skip reason in any CI run of this file. |

### `tests/conftest.py`
| Field | Value |
|---|---|
| What it does | Global options (`--paid-run`, `--ci-record`), the paid-test skip, and two guards against writes to `docs/memory`. Also 5 data fixtures. |
| Nature | pytest configuration |
| References | Loaded by convention. Imports `tests/ci_support/lanes.py`, `tests/ci_support/record.py`, `tests/paid/budget.py` (lines 13-15). |
| Similar files | 24 other `conftest.py` files; computed overlap with `tests/asks/conftest.py` is 11%. |
| Superseded? | No |
| Currently used? | Yes. The fixtures `sample_context`, `low_confidence_context`, `sample_implementation`, `failing_implementation`, `temp_memory_dir` (lines 213-318) are used only by `tests/unit/test_confidence.py` (10 hits), `test_self_check.py` (6) and `test_reflexion.py` (2); grep over `tests/**/*.py` and `src/**/*.py`. |
| Recommendation | FLAG (low): move those 5 fixtures to a `tests/unit/conftest.py`, and correct the comment at lines 17-18, which names `sprint/test_property_based.py`. |

### `tests/ci_support/lanes.yaml`
| Field | Value |
|---|---|
| What it does | The CI lane table and the list of test paths excluded from shared runs. |
| Nature | YAML data read by `tests/ci_support/lanes.py` |
| References | `tests/conftest.py:13,21-23` |
| Similar files | None |
| Superseded? | No |
| Currently used? | Yes. Lines 14-15 exclude `tests/sprint/test_property_based.py`; the folder `tests/sprint/` does not exist (Glob `tests/sprint/**`: 0 files). The file's own comment at line 13 says the entry is stale. |
| Recommendation | KEEP the file; the stale entry is listed under Broken References. |

### `tests/run_ledger/conftest.py` and `tests/sweep/conftest.py` (the guard `no_subprocess`)
| Field | Value |
|---|---|
| What it does | An automatic fixture that makes `subprocess.run`, `subprocess.Popen` and `os.system` raise unless the test's own decorator is `integration`. |
| Nature | pytest fixture |
| References | Loaded by convention in each folder |
| Similar files | `tests/run_ledger/conftest.py:12-26` and `tests/sweep/conftest.py:22-42` are the same function apart from the message and docstring (about 90%, estimated by reading). The run_ledger docstring says "same idea as `tests/sweep/conftest.py`". `tests/observe/conftest.py:38-49` is a third variant: different marker name, no `os.system`. |
| Superseded? | No |
| Currently used? | Yes, both |
| Recommendation | FLAG: extract one shared guard (FLAG 4). |

### `tests/unit/test_cli_install.py`, `test_cli_doctor.py`, `test_install_ccsession.py`
| Field | Value |
|---|---|
| What it does | Tests of `superclaude.cli.install_*` and `superclaude.cli.doctor`. |
| Nature | pytest modules |
| References | `docs/developer-guide/agent-dispositions.md` lines 19-47 name `tests/unit/test_cli_install.py` 9 times; `docs/developer-guide/codegraph-integration.md:126` names `tests/unit/test_cli_doctor.py`. |
| Similar files | `tests/cli/test_install_*.py` (10 files) test the same `install_*` modules. No name clash: `tests/cli` has no `test_cli_install.py`, `test_cli_doctor.py` or `test_install_ccsession.py` (Glob). |
| Superseded? | No |
| Currently used? | Yes; import targets exist. |
| Recommendation | MOVE to `tests/cli/` (optional, low priority). References to update: the two documents above, and `tests/ci_support/timings.json` if it keys on paths (not checked). |

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| `tests/swarm/fixtures/bare_review_v1/golden/all-success/bare-review-01-m.md` | same name in `partial-with-timeout/` and `salvage-promoted/` | 100% (computed, sha `1487a0b9ea88`) | None | KEEP: the parity test reads one folder per scenario (Pass 1 note cites `test_bare_review_parity.py:297`; I did not re-read it) |
| `.../all-success/bare-review-02-m.md` | same name in the other two scenario folders | 100% (computed, sha `2fbbc389fbd1`) | None | KEEP, same reason |
| `.../all-success/bare-review-03-m.md` | `.../salvage-promoted/bare-review-03-m.md` | 82% (computed) | 10 differing lines | KEEP |
| 31 empty `tests/**/__init__.py` | each other | 100% (computed, empty files) | None | KEEP: package markers |
| `tests/review/grader_eval/analysis-plan.md` | `tests/review/grader_eval/record-grader-eval-1438-1/analysis-plan.md` | 92% (computed) | 25 differing lines | KEEP: frozen record, already profiled in Pass 2 |
| `tests/review/grader_eval/arms.json` | `.../record-grader-eval-1438-1/arms.json` | 85% (computed) | 414 differing lines | KEEP: Pass 2 |
| `tests/review/grader_eval/freeze.json` | `.../studies/grader-eval-1438-2/freeze.json` | 85% (computed) | 14 differing lines | KEEP: Pass 2 |
| `tests/skills/iteration_clickup/fixtures/planning/iteration4-shape.json` | `tests/skills/iteration_plan/fixtures/recorded/iteration4-shape.json` | 33% (computed) | Same name, mostly different content | KEEP |
| `tests/asks/conftest.py:19-26` (`_state_home`) | `tests/observe/conftest.py:52-59`, `tests/worktree_cleanup/conftest.py:40-47` | Function: 100% of the code line, docstrings differ (estimated by reading). Files: 8% and 14% (computed) | Only the docstring | FLAG 3: extract shared |
| `tests/run_ledger/conftest.py:12-26` (`no_subprocess`) | `tests/sweep/conftest.py:22-42` | Function: about 90% (estimated by reading) | Message text | FLAG 4: extract shared |
| `tests/vcs/conftest.py:42-78` (git identity fixture and `git_in`) | `tests/worktree_cleanup/conftest.py:50-174` | Functions: about 75% (estimated by reading) | vcs adds `GIT_TERMINAL_PROMPT`, a `config` option and `check=False`; worktree_cleanup adds `maintenance.auto=false` | FLAG 5: extract shared |
| `tests/skills/test_plan_gate.py:30-46` (`_ENV`, `git`) | `tests/skills/test_plan_gate_head.py:30-46` | Those 17 lines: 100% (read both). Whole files not computed | The repository builder that follows shares its first 6 git calls | FLAG 5 |
| `tests/org_rulesets/conftest.py:23-28` (`load_script`) | `tests/worktree_cleanup/conftest.py:26-31` | Function: 100% apart from the module name (read both) | Script name | FLAG 6 |
| `_load` in `tests/skills/test_issue_build_shortlist.py:23`, `test_issue_create_kinds.py:47`, `test_issue_post_guards.py:22` | each other | 100% (read all three) | None | FLAG 6 |
| `_frontmatter` in 9 `tests/commands` files (closeout :22, coordinator :32, git :54, issue :48, iteration_plan :46, post_release :36, release :35, release_testing :33, worktrees :71) | each other | 100% of the body (read all nine) | Takes text or calls `_text()` | FLAG 7 |
| `_frontmatter` in `tests/commands/test_graph_command.py:97` | `test_impact_command.py:129`, `test_sweep_command.py:72` | 100% (read all three) | None | FLAG 7 |
| `fake_gh` fixture `tests/pr_submit/test_merge_guard_scenarios.py:47-51` | `tests/pr_submit/test_set_draft_state.py:219-223` | 100% (read both) | None | FLAG 7 (same decision: one copy in `tests/pr_submit/conftest.py`) |
| `FakeClock` `tests/issue_watch/conftest.py:57` | `tests/observe/conftest.py:65` | about 30% (estimated by reading) | Different methods: `now()` returns a datetime in one, `wall()` returns a float and there is a time zone in the other | KEEP separate |
| `FakeRunner` `tests/issue_watch/conftest.py:80` | `tests/observe/conftest.py:130`, `tests/org_rulesets/conftest.py:49` | Under 20% (estimated by reading) | Each wraps a different production runner | KEEP separate |
| `tests/audit/test_budget.py` | `tests/paid/test_budget.py` | 6% (computed) | Unrelated targets | KEEP |
| `tests/cli/test_cli_registration.py` | same name in `tests/recommend`, `tests/swarm`, `tests/sweep` | 23%, 19%, 16% (computed) | Each checks a different command group | KEEP |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- **FLAG 1** `tests/pipeline/test_release_gate_validation.py:123-139`: a test that is always skipped because it looks for a folder on another machine. Action: delete the method. Evidence: lines 130-135.
- **FLAG 2** `tests/pipeline/**` (33 test files): decide together with Group 10's verdict on `src/superclaude/cli/pipeline/`. Evidence: grep `superclaude\.cli\.pipeline|from \.+pipeline` in `src/` gives importers outside the package for only `process` (`cli/eval/claude_process.py:84`, `cli/reflect/ensemble.py:38`, `cli/reflect/runner.py:31`, `cli/review/decide/eval/runner_env.py:37`), `frontmatter` (`cli/reflect/config.py:25`) and `models` (`cli/audit/reachability.py:700`, `cli/audit/wiring_gate.py:1022`). If Group 10 finds the other 25 modules unused, their tests go with them. What settles it: whether any command reaches `executor`, `gates`, `trailing_gate` or the analysis passes through the package's own imports (I did not trace those).
- **FLAG 3** `_state_home` written three times (`tests/asks/conftest.py:19`, `tests/observe/conftest.py:52`, `tests/worktree_cleanup/conftest.py:40`). Action: one shared fixture in a helper module that the three folders import, or in `tests/conftest.py` if redirecting `XDG_STATE_HOME` for every test is acceptable.
- **FLAG 4** `no_subprocess` written twice, with a third variant in `tests/observe/conftest.py:38`. Action: one shared guard that takes the marker name.
- **FLAG 5** Git test helpers: `git_in` and the identity fixture twice (`tests/vcs/conftest.py:42-78`, `tests/worktree_cleanup/conftest.py:50-174`), plus 29 private `git` / `_git` functions in test modules (grep `^def _?git\(` in `tests/`: 16 in `tests/skills`, 4 in `tests/review`, 2 each in `tests/sweep` and `tests/paid`, 1 each in `asks`, `cli`, `cli/reflect`, `hooks`, `unit`). Action: one shared `git_in` in a test-support module.
- **FLAG 6** Script loading by file path is written out in 79 test files (92 hits for `spec_from_file_location` in `tests/`), with identical `_load` / `load_script` bodies. Action: one shared loader.
- **FLAG 7** `tests/commands`: 13 private frontmatter parsers in 3 variants; `tests/pr_submit`: one fixture written twice. Action: one helper per folder `conftest.py` (neither `tests/commands` nor a shared helper exists today).
- **FLAG 8** `tests/conftest.py:213-318`: 5 fixtures used only by `tests/unit`; move them beside their users and fix the comment at lines 17-18.
- **MOVE** (3 files, optional) `tests/unit/test_cli_install.py`, `tests/unit/test_cli_doctor.py`, `tests/unit/test_install_ccsession.py` to `tests/cli/`, where the other 10 installer tests are. References to update are in the profile above.
- **DELETE**: none. **CONSOLIDATE**: none (no pair of whole test files is close enough to merge).
- Unread fixture families: already tracked in Pass 1/2, not re-flagged. Family count from `pass1/classification.tsv`: 26 fixture or record files in 7 families (swarm golden contracts 3, pr_submit 5, sweep 7, audit 5 loose plus 3 in `project_with_providers`, run_ledger 1, issue_pipeline 1, review/grader_eval 8 records of which Pass 2 kept 7).

## Broken References Found

- `tests/ci_support/lanes.yaml:14` -> `tests/sprint/test_property_based.py` (folder `tests/sprint/` does not exist; also named in the comment at `tests/conftest.py:18`).
- `tests/pipeline/test_release_gate_validation.py:130` -> `/config/workspace/SuperClaude_Framework/.dev/releases/complete/v.2.11-roadmap-v4/tasklist/artifacts` (absolute path outside this repository).

## Remaining / Not Audited

- I did not read 10 to 15 files in each directory. The directories with no file read at all: `adversarial`, `agents`, `audit`, `ci_support` (except `lanes.yaml`), `cli`, `complexity_facts`, `contracts`, `coord_watch`, `core`, `docs`, `engine`, `estimate`, `evidence`, `hooks`, `identity`, `integration`, `issue_pipeline`, `lifecycle`, `merged_pr_log`, `paid`, `pr_submit`, `recommend`, `release_prep`, `review`, `unit` (one head only). For those I have only file lists, import lines and grep counts.
- Classes that share a name across folders but that I did not compare: `World` (14 definitions), `FakeGh` (7), `FakeOrca` (4), `Repo` (3).
- I could not run pytest, so "always skipped" rests on reading the code. 124 skip calls in 71 files were listed; I read the context of about 50 of them.
- Environment switches: `SWARM_REAL_E2E` is set by `scripts/run_swarm_real_e2e.sh:41`; `IRONCLAUDE_PAID_RUN` is a documented manual switch (`docs/developer-guide/paid-tests.md:74`); `SWARM_REGEN_GOLDEN` is set by nothing in `Makefile`, `.github/workflows`, `scripts/` or `pyproject.toml` (already tracked in Pass 1 for `tests/swarm/test_bare_review_golden_regen.py`). I did not check `RECORD_PROGRESS_GOLDEN`, `ITERCLICK_WRITE_GOLDEN`, `LL_SPEED_RESULTS` beyond that same grep (0 hits): they look like manual record switches, not skips.
- Whether the mix of folders with and without `__init__.py` (32 with, at least 7 without: `adversarial`, `agents`, `cli`, `commands`, `core`, `docs`, `review`) causes module-name clashes: not checked.
- `tests/ci_support/timings.json` was not opened.

## Summary
- DELETE: 0 | CONSOLIDATE: 0 | MOVE: 3 | FLAG: 8 | KEEP: 12 | Broken references: 2

## Notes

- Three skip branches can no longer trigger and only carry outdated comments: `tests/swarm/test_reduce.py:493-495` ("merge module not yet implemented"; `src/superclaude/cli/swarm/merge.py` exists), `tests/swarm/test_inv012_tui_opt_in.py:452-457` ("--tui not yet wired"; the option is at `src/superclaude/cli/swarm/commands.py:1593`), and `tests/troubleshoot/backtest/_impl_guard.py:30-40` (all three reference files it waits for exist). Harmless; not counted as findings.
- `tests/troubleshoot/backtest/test_backtest_e1.py:41`, `test_backtest_e2.py`, `test_backtest_e4.py` and `replay_executor.py` name `superclaude.cli.prd`, a package that is not in this tree (Glob `src/superclaude/cli/prd*`: 0 files). The name sits inside code strings that the backtest runs against old commits, so it is not a broken import here; the tests do depend on git history being present. I did not check how they behave on a shallow clone.
- Outside this group: `src/superclaude/agents/reuse-auditor.md:115` says "prd already imports from `cli.pipeline`", which is no longer true for the same reason. For Group 14.
- `tests/audit` and `tests/audit-trail` share nothing but the word "audit".
