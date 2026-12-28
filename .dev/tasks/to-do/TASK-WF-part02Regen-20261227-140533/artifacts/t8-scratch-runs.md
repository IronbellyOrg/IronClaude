argv: cat /tmp/r1442-t7/t8b-record.log
exit code: 0
result: fail
complete: yes
summary: kind=command kept=42 of=42 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/t8-scratch-runs-20261228T114735Z-9a5afa2b.log sha256=9a5afa2b9040a436e62b40548adf350ca420bdeb8f163aca39b821074584c714 bytes=5694 lines=42 redactions=0
@@ raw 1-42 sha256=9a5afa2b9040a436e62b40548adf350ca420bdeb8f163aca39b821074584c714
Command per clone: pytest <every file that mentions .dev, plus test_gh_calls.py and test_issue_research_jev.py, without test_verify_sync_hooks.py> -q -rfs -n 16; then, without workers, tests/cli/test_verify_sync_hooks.py and tests/skills/test_api_error_recovery_run.py.
== .dev fetched, 16 workers
3 failed, 25981 passed, 49 skipped, 3 xfailed, 50 warnings in 435.33s (0:07:15)
failures:
  tests/sweep/test_cli_contract.py::test_a_failing_json_publish_is_one_stderr_line_and_changes_nothing_else
  tests/unit/test_dev_submodule_readers.py::test_the_release_scope_accepts_the_dev_entry
  tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
== .dev fetched, without workers (test_verify_sync_hooks.py and test_api_error_recovery_run.py)
24 passed, 1 warning in 27.35s
== .dev fetched, rerun without workers of test_dev_submodule_readers.py and test_cli_contract.py
157 passed, 1 warning in 22.98s
== .dev unfetched, 16 workers
2 failed, 25391 passed, 225 skipped, 3 xfailed, 50 warnings in 417.46s (0:06:57)
failures:
  tests/unit/test_dev_submodule_readers.py::test_the_release_scope_accepts_the_dev_entry
  tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
== .dev unfetched, without workers (test_verify_sync_hooks.py and test_api_error_recovery_run.py)
24 passed, 1 warning in 26.62s
== .dev unfetched, rerun without workers of test_dev_submodule_readers.py and test_cli_contract.py
157 passed, 1 warning in 5.10s
The release-scope test failed on a missing key in the test itself (fixed, rerun above); test_cli_contract compares two reports' timestamps and test_api_error_recovery_run drives a live screen, and both pass without workers.
== entries left in the unfetched clone's .dev after all runs: 0
== .dev unfetched: skips that name the fetch command, per file (tests/conftest.py stands for modules skipped through require_dev)
2 tests/cli/eval/test_containment.py; 1 tests/cli/reflect/test_grader_yaml_root.py; 30 tests/cli/reflect/test_panel_slots.py; 3 tests/cli/reflect/test_reviewer_finding_parity.py; 1 tests/cli/reflect/test_shadow_exit_script.py; 1 tests/cli/reflect/test_verdict_replay_script.py; 1 tests/cli/test_estimate_registered.py; 1 tests/cli/test_install_codegraph.py; 25 tests/conftest.py; 1 tests/dev_archive/test_core.py; 3 tests/docs/test_branch_protection_rulesets.py; 21 tests/estimate/test_acquire.py; 1 tests/estimate/test_active_time.py; 1 tests/estimate/test_build_dataset.py; 1 tests/estimate/test_classify_paths.py; 1 tests/estimate/test_committed_privacy.py; 18 tests/estimate/test_estimate_table.py; 8 tests/estimate/test_estimator_status.py; 2 tests/estimate/test_gh_calls.py; 2 tests/estimate/test_raw_manifest.py; 1 tests/estimate/test_rebuild.py; 1 tests/estimate/test_records.py; 14 tests/estimate/test_survey.py; 1 tests/estimate/test_table.py; 7 tests/hooks/test_launch_level_observations.py; 1 tests/observe/test_commands.py; 1 tests/org_rulesets/test_page.py; 2 tests/review/decide/eval/test_report.py; 1 tests/review/test_reflect_cluster_pairs.py; 3 tests/review/test_review_manifest.py; 2 tests/skills/test_issue_estimate_apply.py; 3 tests/skills/test_issue_estimate_lookup.py; 1 tests/skills/test_issue_estimate_record.py; 1 tests/skills/test_issue_jev_forms.py; 1 tests/skills/test_issue_jev_forms_equal_terms.py; 1 tests/skills/test_issue_jev_forms_run.py; 1 tests/skills/test_issue_jev_forms_score.py; 1 tests/skills/test_issue_precedent.py; 1 tests/skills/test_issue_research_jev.py; 1 tests/skills/test_issue_research_runner.py; 1 tests/skills/test_review_severity_rule.py; 9 tests/skills/test_screen_injection_fixture.py; 6 tests/skills/test_screen_injection_session_record.py; 
== .dev unfetched: skips that do not name it (none reads this checkout's .dev)
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 2: needs a real governed session and
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 3: needs a real governed session and
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 4: needs a real governed session and
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 6: needs a real governed session and
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 7: needs a real governed session and
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 8: needs a real governed session and
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 9: needs a real governed session and
SKIPPED [7] tests/paid/test_terminal_asks_real.py: paid_real tests start real model sessions that cost money: 
SKIPPED [1] tests/pipeline/test_release_gate_validation.py:133: Artifact base directory not present in this en
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:752: T-16c second uid: needs root and setpriv to push as
SKIPPED [5] tests/skills/test_implement_unattended.py:910: the unattended feature is already in the merge base
SKIPPED [4] tests/skills/test_implement_unattended.py:928: the unattended feature is already in the merge base
SKIPPED [2] tests/skills/test_implement_unattended.py:935: the unattended feature is already in the merge base
SKIPPED [1] tests/skills/test_implement_unattended.py:953: the unattended feature is already in the merge base
SKIPPED [1] tests/swarm/test_tmux_detached.py:117: this branch only fires when tmux is absent
SKIPPED [1] tests/swarm/test_tmux_detached.py:130: patched-tmux path covers monkeypatched absence
SKIPPED [10] tests/vcs/test_check_message.py:341: conventional-pre-commit is not installed
