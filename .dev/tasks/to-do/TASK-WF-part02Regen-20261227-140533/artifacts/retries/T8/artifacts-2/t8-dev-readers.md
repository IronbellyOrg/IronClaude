# Task 8: tests and product code that read `.dev`

Method: a text search, then a run of every test file that mentions `.dev` (279 files) in two scratch clones with `.dev` as a submodule, fetched and not fetched (`t8-scratch-runs.md`).

## Shared helpers (`tests/conftest.py`)

- `require_dev(root)`: skips with `.dev is not fetched; run: git submodule update --init .dev`.
- `dev_ignore_target(root, path)`: asks `git check-ignore` inside `.dev` when it is a submodule.
- `dev_unfetched(root)`: true for a declared, unfetched submodule.
- Two report hooks, active only when `.dev` is a declared, unfetched submodule: a test or module import that raised `FileNotFoundError` for a path under `.dev` is reported as skipped with that message, and a test's own "absent" or "not in this checkout" skip gets the fetch command appended. A plain `.dev` folder is never affected.

## Tests of kind 1: need files under `.dev/`

Unfetched, each passes or skips with the fetch command, by one of three routes.

**Route A, the missing-file hook (not changed themselves):** `tests/estimate/test_acquire.py`, `test_active_time.py`, `test_build_dataset.py`, `test_classify_paths.py`, `test_rebuild.py`, `test_records.py`, `test_survey.py`, `test_table.py` (all in `tests/estimate/`); `tests/skills/test_issue_jev_forms.py`, `_run.py`, `_score.py`, `_equal_terms.py`; `tests/skills/test_issue_research_runner.py`; `tests/cli/reflect/test_panel_slots.py`, `test_grader_yaml_root.py`; `tests/skills/test_screen_injection_fixture.py`, `test_screen_injection_session_record.py`; `tests/hooks/test_launch_level_observations.py`; `tests/cli/test_install_codegraph.py`; `tests/skills/test_issue_precedent.py`; `tests/review/test_review_manifest.py`; `tests/dev_archive/test_core.py`.

**Route B, their own skip with the command appended by the hook (not changed themselves):** `tests/estimate/test_estimator_status.py`, `test_estimate_table.py`, `test_committed_privacy.py`, `test_raw_manifest.py`; `tests/cli/test_estimate_registered.py`; `tests/skills/test_issue_estimate_apply.py`, `test_issue_estimate_lookup.py`; `tests/org_rulesets/test_page.py`; `tests/docs/test_branch_protection_rulesets.py`; `tests/review/decide/eval/test_report.py`; `tests/review/test_reflect_cluster_pairs.py`; `tests/cli/reflect/test_shadow_exit_script.py`, `test_verdict_replay_script.py`.

**Route C, changed to call `require_dev`** (they assert a file exists, or run a script under `.dev`):

| File | What |
|---|---|
| `tests/test_precommit_evidence_exclusions.py` | before the `is_file` assert |
| `tests/complexity_facts/test_rescore_scripts.py` | whole module |
| `tests/cli/reflect/test_reviewer_finding_parity.py` | the fixture-presence test |
| `tests/recommend/test_routing_refresh.py` | two tests |
| `tests/audit/test_invariant_preservation_NFR_6_through_10.py` | four tests |
| `tests/observe/test_commands.py` | the owner-record test, when the record is under `.dev` |

## Tests of kind 2: run git on a path under `.dev/`

| File | What was done |
|---|---|
| `tests/unit/test_shadow_results_rules.py` | `check-ignore` runs inside `.dev` |
| `tests/dev_archive/test_ignore_rules.py` | the archive path is asked inside `.dev` |
| `tests/estimate/test_classify_paths.py` | builds its own repository for the question; unfetched it is covered by route A. Unchanged |

## Tests of kind 3: read ignore rules or tracked-file lists for `.dev/`

| File | What was done |
|---|---|
| `tests/skills/test_review_severity_rule.py` | the tracked search also searches a fetched `.dev`; `.dev` keys are not called stale when it is unfetched |
| `tests/evidence/test_gitignore_evidence.py`, `tests/sweep/test_readonly.py`, `tests/cli/test_contract_keep.py` | they read this repository's `.gitignore`, which still holds the `.dev/` rules; they pass in both runs. Unchanged; the move (Task 10) is what removes those rules |

## Product code a submodule would make wrong

| Site | What was done | Test (`tests/unit/test_dev_submodule_readers.py`) |
|---|---|---|
| `cli/evidence/spool.py` (`check-ignore`, spool writes) | asks the `.dev` repository; refuses before any write when unfetched | yes, behaviour |
| `cli/evidence/cli.py` `--files`, a deleted file (`ls-files --error-unmatch`) | asks the `.dev` repository for a path inside a fetched submodule | yes, behaviour |
| `skills/sc-issue-protocol/scripts/orca_worktree.py` (`tracked_under`, copy of the issue folder) | lists tracked files inside `.dev`; writes nothing into an unfetched `.dev` and says how to fetch it | yes, behaviour |
| `cli/review/decide/invoke/shadow.py` (`ls-tree`, `show`) | reads the `.dev` commit the ref records; refuses when unfetched | yes, behaviour |
| `cli/sweep/commands.py` (report in `.dev/sweeps/`) | refuses when unfetched | yes, behaviour |
| Folder creation in `cli/contract.py`, `asks/decide_commands.py` (two), `asks/decision_store.py`, `review/handoff_cmd.py` (two), `init_lite.py`, `swarm/commands.py` (two), `swarm/state.py`, `eval/artifact_layout.py`, `review/grader_eval/runner.py`, `reflect/config.py`, `reflect/commands.py` (two), `estimate/visibility.py` (two), `estimate/collect.py`, `issue_pipeline/approval_record.py` | `require_fetched(<folder>)` (`cli/dev_submodule.py`) refuses before the folder is created, only when the target lies in an unfetched `.dev` | the helper by behaviour; each call site by a source check, not by running the command |

## Product code found and not changed

| Site | Why |
|---|---|
| `skills/sc-git-protocol/scripts/vcs_plan.py` and the fixed `git add -- .dev/tasks` steps | the staging rule: Task 9 |
| `skills/sc-issue-protocol/scripts/precedent_lookup.py` (`ls-tree` for earlier work) | a lookup only; it finds nothing under `.dev` and writes nothing |
| `pr_submit/run_log.py`, `pr_submit/contract_setup/writer.py`, installed skill scripts (`jev_trial.py`, `estimate_filter.py`, `unattended_report.py`, `archive_workspace.py`), hooks and skills that write with file tools | they run inside a worktree that the issue launcher prepared, and it now stops when `.dev` is unfetched; the installed scripts cannot import the package. A hand-made worktree stays exposed: the move's guide (Task 10) must say to fetch `.dev` before working, and the cleanup script keeps a worktree that holds such files (Task 2) |

## Run notes

`tests/cli/test_verify_sync_hooks.py` must run without parallel workers: it errors in the parallel runs and is run on its own in each clone.
