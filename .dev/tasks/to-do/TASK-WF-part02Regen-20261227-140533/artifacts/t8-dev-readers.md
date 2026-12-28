# Task 8: tests and product code that read `.dev`

Method: a text search, then a run of every test file that mentions `.dev` (279 files) in two scratch clones with `.dev` as a submodule, fetched and not fetched (`t8-scratch-runs.md`).

## Shared helpers (`tests/conftest.py`)

- `require_dev(root)`: skips with `.dev is not fetched; run: git submodule update --init .dev`.
- `dev_ignore_target(root, path)`: asks `git check-ignore` inside `.dev` when it is a submodule.
- `dev_unfetched(root)`: true for a declared, unfetched submodule.
- Two report hooks, active only when `.dev` is a declared, unfetched submodule: a test or module import that raised `FileNotFoundError` for a path under `.dev` is reported as skipped with that message, and a test's own "absent" or "not in this checkout" skip gets the fetch command appended. A plain `.dev` folder is never affected.

## Tests of kind 1: need files under `.dev/`

Unfetched, each passes or skips with the fetch command, by one of three routes.

**Route A, the missing-file hook (not changed themselves):** `tests/estimate/test_acquire.py`, `test_active_time.py`, `test_build_dataset.py`, `test_classify_paths.py`, `test_rebuild.py`, `test_records.py`, `test_survey.py`, `test_table.py` (all in `tests/estimate/`); `tests/skills/test_issue_jev_forms.py`, `_run.py`, `_score.py`, `_equal_terms.py`; `tests/skills/test_issue_research_runner.py`; `tests/cli/reflect/test_panel_slots.py`, `test_grader_yaml_root.py`; `tests/skills/test_screen_injection_fixture.py`, `test_screen_injection_session_record.py`; `tests/hooks/test_launch_level_observations.py`; `tests/cli/test_install_codegraph.py`; `tests/skills/test_issue_precedent.py`.

**Route B, their own skip with the command appended by the hook (not changed themselves):** `tests/estimate/test_estimator_status.py`, `test_estimate_table.py`, `test_committed_privacy.py`, `test_raw_manifest.py`; `tests/cli/test_estimate_registered.py`; `tests/skills/test_issue_estimate_apply.py`, `test_issue_estimate_lookup.py`; `tests/org_rulesets/test_page.py`; `tests/docs/test_branch_protection_rulesets.py`; `tests/review/decide/eval/test_report.py`; `tests/review/test_reflect_cluster_pairs.py`; `tests/cli/reflect/test_shadow_exit_script.py`, `test_verdict_replay_script.py`; `tests/review/test_review_manifest.py`; `tests/dev_archive/test_core.py`; `tests/skills/test_issue_estimate_record.py`.

**Route C, changed to call `require_dev`** (they assert a file exists, or run a script under `.dev`):

| File | What |
|---|---|
| `tests/test_precommit_evidence_exclusions.py` | before the `is_file` assert |
| `tests/complexity_facts/test_rescore_scripts.py` | whole module |
| `tests/cli/reflect/test_reviewer_finding_parity.py` | the fixture-presence test |
| `tests/recommend/test_routing_refresh.py` | two tests |
| `tests/audit/test_invariant_preservation_NFR_6_through_10.py` | four tests |
| `tests/observe/test_commands.py` | the owner-record test, when the record is under `.dev` |
| `tests/cli/eval/test_containment.py` | the fixture that creates a folder under `.dev/eval-runs` |

**Read `.dev` through an import, or only when it is there (not changed):** `tests/estimate/test_gh_calls.py`, `tests/skills/test_issue_research_jev.py`, `tests/cli/eval/test_eval_run.py` and `test_validation_commands.py` (a path named, never read), `tests/docs/test_post_release_docs.py`, `tests/review/test_review_handoff_no_secret_files.py`, `tests/lifecycle/conftest.py`.

`tests/pipeline/test_release_gate_validation.py` is not listed: it looks for a fixed path outside this checkout and skips the same way with `.dev` fetched.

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
| `tests/skills/test_issue_estimate_filter.py` | reads this repository's `.gitignore` for a `.dev/` rule; passes until the move (Task 10) removes the rule. Unchanged |
| `tests/evidence/test_gitignore_evidence.py`, `tests/sweep/test_readonly.py`, `tests/cli/test_contract_keep.py` | they read this repository's `.gitignore`, which still holds the `.dev/` rules; they pass in both runs. Unchanged; the move (Task 10) is what removes those rules |

## Product code a submodule would make wrong

Tests are in `tests/unit/test_dev_submodule_readers.py` unless said otherwise.

### Writes: one guard

`guard()` in `cli/dev_submodule.py` refuses, at the moment of the file operation, every folder or file a `superclaude` process would create in an unfetched `.dev` (a Python audit hook: open for writing, make folder, rename, link, SQLite open). It is switched on by the command's entry point, not on import: the `superclaude` command (`cli/main.py`), the engine worker, and the `__main__` blocks of `estimate/{acquire,build_dataset,rebuild,survey,table,transcripts}.py` and `review/decide/eval/canary.py`. No list of writers has to be kept complete for code reached through these. Not covered: child programs (git, claude, tmux), and the `ic` command, which only starts a shell script. Tested: five ways of creating a file; the real commands `review telemetry append`, `eval run` and `swarm run`.

Writers found, all covered: `cli/asks/{decide_commands,decision_store}.py`, `cli/contract.py`, `cli/init_lite.py`, `cli/estimate/{collect,visibility,table,estimate_table,record_time}.py`, `cli/eval/{artifact_layout,commands}.py`, `cli/issue_pipeline/{approval_record,handoff}.py`, `cli/reflect/{commands,config}.py`, `cli/review/{telemetry,cluster_cmd,ledger,manifest,merge_cmd,verify_cmd,handoff_cmd}.py`, `cli/review/grader_eval/runner.py`, `cli/review/decide/{eval/freeze,pipeline/models,pipeline/quick}.py`, `cli/review/handoff/{engine,runstate}.py`, `cli/swarm/{commands,state,config,preflight,normalize,reduce}.py`, `cli/engine/{state,schedule}.py`, `cli/observe/export.py`, `cli/recommend/cache.py`, `cli/evidence/spool.py`, `cli/sweep/commands.py`.

Library writers called without the command check for themselves (`require_fetched`): `pr_submit/run_log.py`, `pr_submit/contract_setup/writer.py` (report and lock).

Installed scripts cannot import the package, so those that choose a `.dev` place themselves carry their own check: `sc-issue-protocol/scripts/{estimate_filter,jev_trial}.py`, `sc-implement-protocol/scripts/unattended_report.py`.

### Git reads and writes

| Site | What was done |
|---|---|
| `cli/evidence/spool.py` (`check-ignore`) | asks the `.dev` repository |
| `cli/evidence/cli.py` `--files`, a deleted file | asks the `.dev` repository for a path inside a fetched submodule |
| `sc-issue-protocol/scripts/orca_worktree.py` | lists tracked files inside `.dev`; writes nothing into an unfetched `.dev`; both new git calls are in its command list |
| `cli/review/decide/invoke/shadow.py` | reads the `.dev` commit the ref records; refuses when unfetched |
| `cli/sweep/commands.py` | refuses when unfetched |
| `cli/reflect/config.py` | a task file inside `.dev` is reviewed against the main repository, and the `.dev` entry does not count as changed code |
| `scripts/release_prep.py`, `scripts/release_prep_write.py` | the `.dev` entry is not a dirty tree and is never committed by the release commit |

### Found and not changed

| Site | Why |
|---|---|
| `sc-git-protocol/scripts/vcs_plan.py` and the fixed `git add -- .dev/tasks` steps | the staging rule: Task 9 |
| `sc-issue-protocol/scripts/precedent_lookup.py` (`ls-tree` for earlier work) | a lookup only; finds nothing under `.dev`, writes nothing |
| `sc-issue-protocol/scripts/{issue_prepare,issue_criteria,precedent_lookup,fetch_candidates,build_shortlist,merge_related_issues,estimate_lookup}.py`, `sc-post-release-protocol/scripts/resolve.py`, `sc-spec-panel-stoprule-protocol/scripts/stoprule.py` | write only where their caller points |
| `sc-implement-protocol/scripts/archive_workspace.py`, `sc-workflow-protocol/scripts/remediate.py` (writes), the record writes in `orca_worktree.py` | need a package or folder that already exists |
| `scripts/reflect_{cluster_pairs,consumer_inventory,shadow_exit,stage0a_replay}.py` | write to a given path, or into a package folder that already exists |
| hooks and skills that write with file tools | they run in a worktree the issue launcher prepared, which now stops when `.dev` is unfetched. A hand-made worktree stays exposed: the move's guide (Task 10) must say to fetch `.dev` first, and the cleanup script keeps a worktree holding such files (Task 2) |

## Run notes

`tests/cli/test_verify_sync_hooks.py` must run without parallel workers: it errors in the parallel runs and is run on its own in each clone.
