model: claude-opus-5-6 family: claude rung: top launch: sonnet

outcome: ready

Paths below are relative to `/home/coder/workspaces/worktrees/IronClaude/issue-1442/`. "Unfetched" means `.dev` is declared as a submodule (a separate repository shown as a folder) but has not been downloaded.

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | Not missed: `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:11`. | Keep attempt 2's changes to the two tests and the shared skip helper. |
| T8.AC2 | The run record has wrong counts and leaves the failed test unnamed (`.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:21`). Files were picked by the text `.dev`, so tests that read it only through an import were left out (`tests/estimate/test_gh_calls.py:46`, `tests/skills/test_issue_research_jev.py:19`). One test creates folders in the real `.dev` (`tests/cli/eval/test_containment.py:125-126`). | Run those files too, skip the folder-creating fixture when unfetched, check `.dev` is still empty after the run, and correct the record. |
| T8.AC3 | Two files were missing (`.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:16`) and two were described with the wrong skip method (`.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:17`). | Use the file list in step 6. Take each file's skip method from the printed skip reasons, not from its folder. |
| T8.AC4 | Not missed: `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:14`. | Keep attempt 2's copy guard. Add the two new git commands to the module's description (`.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:20`). |
| T8.AC5 | The guard was added one writer at a time (`.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/attempt-2.md:10-29`), so some ran too late and others were never added (`.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:18`, `.dev/tasks/to-do/TASK-WF-part02Regen-20261227-140533/artifacts/retries/T8/review-2.md:19`). Release preparation's git checks were not found either (`scripts/release_prep.py:579`, `scripts/release_prep_write.py:180-181`). | One guard for all package writes, plus fixes for the git checks in steps 3 and 4. |

differs-by: refuse unfetched `.dev` writes in one place for the whole package process, using Python's audit hook (a function Python calls before it opens a file or makes a folder), instead of adding a check before each writer.

steps:

1. **Restore from attempt 2.**
   - Restore `tests/conftest.py`, the test edits, and both artifact files.
   - Restore `cli/dev_submodule.py`, and the changes to `evidence/spool.py`, `evidence/cli.py`, `review/decide/invoke/shadow.py`, `sweep/commands.py` and `orca_worktree.py`.
   - Do not restore the one-line `require_fetched` calls in the other writers. Delete the test that only checks their source text.

2. **Add the guard** to `src/superclaude/cli/dev_submodule.py`, and install it once from `src/superclaude/cli/__init__.py` and `src/superclaude/pr_submit/__init__.py`. The repo already uses this Python feature at `src/superclaude/cli/review/decide/eval/decide_arm.py:204-218`.
   ```python
   _WRITE = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND

   def _check(event, args):
       if event == "open" and (args[2] or 0) & _WRITE:
           target = args[0]
       elif event in ("os.mkdir", "sqlite3.connect"):
           target = args[0]
       elif event in ("os.rename", "os.link", "os.symlink"):
           target = args[1]
       else:
           return
       if isinstance(target, (str, bytes, os.PathLike)):
           require_fetched(os.fsdecode(target))
   ```
   - Reading `.gitmodules` inside the check is a read, so it does not loop.
   - Add a `shortcut:` comment: names given relative to an open folder handle are resolved against the current folder.

   Test it in `tests/unit/test_dev_submodule_readers.py` by running real commands in a separate process:
   - The commands are decide build, `eval run`, `review telemetry append` and a foreground `swarm run`.
   - Assert that the fetch instruction is printed and that `.dev` is unchanged. The printed instruction proves the command reached the guard.
   - Decide build needs a plain ledger file in `.dev` to get as far as its write.

3. **Fix reflect (the post-work review command) asking the wrong repository.**
   - `src/superclaude/cli/reflect/config.py` runs git from the task file's folder. Under a fetched `.dev`, git then answers for the `.dev` repository, so the review would compare records instead of code.
   - Add one helper that returns the main checkout for a folder inside `.dev`. Use it in `_audit_tree_dirty`'s caller, `tree_unchanged_since_head`, `create_review_snapshot` and the config builder.
   - In the two "has anything changed" checks, ignore the `.dev` entry itself.
   - In `tree_unchanged_since_head`, rebuild the excluded paths relative to the new folder.
   - Test that with the task file inside the submodule, the base and current commits are the main repository's.

4. **Fix release preparation**, with one test each.
   - `scripts/release_prep.py:579`: a changed submodule shows as `.dev`, with no slash, and is wrongly reported as a dirty tree. Allow it.
   - `scripts/release_prep.py:1059`: count `.dev` with the task paths.
   - `scripts/release_prep_write.py:180-181`: exclude `.dev` too, or the release commit takes the submodule pointer.

5. **Guard the installed skill scripts that choose a `.dev` location themselves.** They cannot import the package, so each needs a few lines of its own and a test.
   - `skills/sc-issue-protocol/scripts/estimate_filter.py:509-512`
   - `skills/sc-issue-protocol/scripts/jev_trial.py:283-306` (make `store_dir` return `None`)
   - `skills/sc-implement-protocol/scripts/unattended_report.py:1185`

   Then run `make sync-dev` and `make verify-sync`.

6. **Write the lists into `t8-dev-readers.md`.**

   **Product writers covered by the guard**, all under `src/superclaude/`:
   - Changed by attempt 2, so named without line numbers:
     - `cli/asks/decide_commands.py`, `cli/asks/decision_store.py`
     - `cli/contract.py`, `cli/init_lite.py`
     - `cli/estimate/collect.py`, `cli/estimate/visibility.py`
     - `cli/eval/artifact_layout.py`
     - `cli/issue_pipeline/approval_record.py`
     - `cli/reflect/commands.py`, `cli/reflect/config.py`
     - `cli/review/grader_eval/runner.py`, `cli/review/handoff_cmd.py`
     - `cli/swarm/commands.py`, `cli/swarm/state.py`
     - `cli/evidence/spool.py`, `cli/sweep/commands.py`
   - `cli/eval/commands.py:1872`
   - `cli/review/telemetry.py:450-451,544` (default folder at `cli/review/telemetry_cmd.py:12`)
   - `cli/swarm/config.py:48` (default folder)
   - `cli/engine/state.py:46,68`, `cli/engine/schedule.py:43`
   - `cli/estimate/table.py:693`, `cli/estimate/estimate_table.py:179`, `cli/estimate/record_time.py:757`
   - `cli/issue_pipeline/handoff.py:517,574`
   - `cli/observe/export.py:288`, `cli/recommend/cache.py:174`
   - `cli/review/cluster_cmd.py:181`, `ledger.py:81`, `manifest.py:546`, `merge_cmd.py:113`, `verify_cmd.py:135`
   - `cli/review/decide/eval/freeze.py:296`, `cli/review/decide/pipeline/models.py:174`, `quick.py:142`
   - `cli/review/handoff/engine.py:207`, `runstate.py:103`
   - `pr_submit/run_log.py:87,435`, `pr_submit/contract_setup/writer.py:38,100`
   - Any other Python write in these two packages is covered by the same guard.

   **Scripts listed but not guarded**, with the reason:
   - They write only where the caller points, all under `src/superclaude/skills/`:
     - In `sc-issue-protocol/scripts/`: `issue_prepare.py:1481`, `issue_criteria.py:470`, `precedent_lookup.py:662`, `fetch_candidates.py:177`, `build_shortlist.py:139`, `merge_related_issues.py:207`, `estimate_lookup.py:1690`
     - `sc-post-release-protocol/scripts/resolve.py:767`
     - `sc-spec-panel-stoprule-protocol/scripts/stoprule.py:185`
   - They need a folder that already exists:
     - `sc-implement-protocol/scripts/archive_workspace.py:498`
     - The record writes in `orca_worktree.py`
   - Covered by the plan-gate task (Task 3): `sc-workflow-protocol/scripts/remediate.py`.
   - Repo scripts:
     - `scripts/reflect_cluster_pairs.py:491,504`
     - `scripts/reflect_consumer_inventory.py:486`
     - `scripts/reflect_shadow_exit.py:404`
     - `scripts/reflect_stage0a_replay.py:885` (its default at lines 858-864 uses `.dev` only if the package folder exists)

   **Tests, skipped by the shared report hook** (all under `tests/`):
   - `estimate/test_{acquire,active_time,build_dataset,classify_paths,rebuild,records,survey,table,raw_manifest}.py`
   - `skills/test_issue_jev_forms{,_run,_score,_equal_terms}.py`
   - `skills/test_issue_{research_runner,precedent}.py`
   - `skills/test_screen_injection_{fixture,session_record}.py`
   - `cli/reflect/test_{grader_yaml_root,panel_slots}.py`
   - `cli/test_install_codegraph.py`, `hooks/test_launch_level_observations.py`

   **Tests with their own skip, to which the hook adds the fetch command:**
   - `dev_archive/test_core.py`, `review/test_review_manifest.py` (move both here)
   - `estimate/test_{estimator_status,estimate_table,committed_privacy,raw_manifest}.py`
   - `skills/test_issue_estimate_{apply,lookup,record}.py`
   - `cli/test_estimate_registered.py`
   - `cli/reflect/test_{shadow_exit_script,verdict_replay_script}.py`
   - `org_rulesets/test_page.py`, `docs/test_branch_protection_rulesets.py`
   - `review/decide/eval/test_report.py`, `review/test_reflect_cluster_pairs.py`
   - `skills/test_review_severity_rule.py:308-310`

   **Tests that call the shared skip directly:**
   - `test_precommit_evidence_exclusions.py`
   - `complexity_facts/test_rescore_scripts.py`
   - `cli/reflect/test_reviewer_finding_parity.py`
   - `recommend/test_routing_refresh.py`
   - `audit/test_invariant_preservation_NFR_6_through_10.py`
   - `observe/test_commands.py`
   - Add `cli/eval/test_containment.py:115-130`: call `require_dev` in that fixture.

   **Tests that run git on `.dev`:** `unit/test_shadow_results_rules.py`, `dev_archive/test_ignore_rules.py`, `estimate/test_classify_paths.py`.

   **Tests that read ignore rules or tracked-file lists:**
   - `skills/test_review_severity_rule.py:543-544`
   - `skills/test_issue_estimate_filter.py:739-740`
   - `evidence/test_gitignore_evidence.py:11`
   - `sweep/test_readonly.py:602`
   - `cli/test_contract_keep.py:462`

   **Tests to add to the list, no code change:**
   - `estimate/test_gh_calls.py:40-46` and `skills/test_issue_research_jev.py:19` (read `.dev` through an import)
   - `pipeline/test_release_gate_validation.py:130-133` (a fixed path outside this checkout)
   - `cli/eval/test_eval_run.py:109` and `cli/eval/test_validation_commands.py:27-29` (path defined, never read)
   - `docs/test_post_release_docs.py:40-46` (returns early when absent)
   - `review/test_review_handoff_no_secret_files.py:17-22` (finds nothing and passes)
   - `lifecycle/conftest.py:744` (reads only if present)

7. **Rerun both scratch copies.**
   - Run the files that mention `.dev`, plus the two import-only files, with `-rs` so skip reasons are printed.
   - Run `test_verify_sync_hooks.py` and `test_api_error_recovery_run.py` without parallel workers.
   - In the unfetched copy, record that `find .dev -mindepth 1` prints nothing.
   - In `t8-scratch-runs.md`, write 16 errors (not 0) and name the one failed test.

Not checked: I ran nothing, did not check whether reflect's review copy needs `.dev` fetched, and did not search tests that write to `.dev` by a default path without naming it (the full suite is left to the hosted checks, as the plan says). Risk: the "writes only where the caller points" scripts stay unguarded, and a reviewer could ask for guards there too.
