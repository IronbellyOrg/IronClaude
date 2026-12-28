argv: cat /tmp/r1442-t7/t8-summary.log
exit code: 0
result: fail
complete: yes
summary: kind=command kept=60 of=70 truncated=no
raw: .dev/evidence/TASK-WF-part02Regen-20261227-140533/t8-scratch-runs-20261228T104341Z-8a052208.log sha256=8a052208f8466fa98ee431631def43cc58d3eddf15de74ad1261aa99d3523612 bytes=4699 lines=70 redactions=0
@@ raw 1-20 sha256=5eb12194d6cc8b05f26458c19d1d27213cbff90a620482911a2c08a2a4d8e5e6
Command per clone: pytest <279 files that mention .dev> -q -rs -n 16; then, without workers, tests/cli/test_verify_sync_hooks.py and tests/skills/test_api_error_recovery_run.py.
== .dev fetched, 16 workers
0 errors, all tests/cli/test_verify_sync_hooks.py (refuses to run under workers)
1 failed, 25877 passed, 49 skipped, 3 xfailed, 50 warnings, 16 errors in 428.93s (0:07:08)
== .dev fetched, without workers: test_verify_sync_hooks.py and test_api_error_recovery_run.py
24 passed, 1 warning in 29.83s
== .dev not fetched, 16 workers
0 errors, all tests/cli/test_verify_sync_hooks.py (refuses to run under workers)
1 failed, 25360 passed, 220 skipped, 3 xfailed, 50 warnings, 16 errors in 439.41s (0:07:19)
== .dev not fetched, without workers: test_verify_sync_hooks.py and test_api_error_recovery_run.py
24 passed, 1 warning in 28.23s
== .dev not fetched: skips that name the fetch command, per file
   1 tests/cli/reflect/test_grader_yaml_root.py
  30 tests/cli/reflect/test_panel_slots.py
   3 tests/cli/reflect/test_reviewer_finding_parity.py
   1 tests/cli/reflect/test_shadow_exit_script.py
   1 tests/cli/reflect/test_verdict_replay_script.py
   1 tests/cli/test_estimate_registered.py
   1 tests/cli/test_install_codegraph.py
  25 tests/conftest.py
@@ raw 31-70 sha256=400c0aac9508fd3e4b712f1ea379a155405a17d3a7344ddb9a0c5782fcd08f8a
   1 tests/estimate/test_rebuild.py
   1 tests/estimate/test_records.py
  14 tests/estimate/test_survey.py
   1 tests/estimate/test_table.py
   7 tests/hooks/test_launch_level_observations.py
   1 tests/observe/test_commands.py
   1 tests/org_rulesets/test_page.py
   1 tests/pipeline/test_release_gate_validation.py
   2 tests/review/decide/eval/test_report.py
   1 tests/review/test_reflect_cluster_pairs.py
   3 tests/review/test_review_manifest.py
   2 tests/skills/test_issue_estimate_apply.py
   3 tests/skills/test_issue_estimate_lookup.py
   1 tests/skills/test_issue_estimate_record.py
   1 tests/skills/test_issue_jev_forms.py
   1 tests/skills/test_issue_jev_forms_equal_terms.py
   1 tests/skills/test_issue_jev_forms_run.py
   1 tests/skills/test_issue_jev_forms_score.py
   1 tests/skills/test_issue_precedent.py
   1 tests/skills/test_issue_research_runner.py
   1 tests/skills/test_review_severity_rule.py
   9 tests/skills/test_screen_injection_fixture.py
   6 tests/skills/test_screen_injection_session_record.py
   1 tests/swarm/test_tmux_detached.py
== .dev not fetched: every skip that does not name it (none is about .dev)
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 2: needs a real governed session and has not been run
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 3: needs a real governed session and has not been run
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 4: needs a real governed session and has not been run
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 6: needs a real governed session and has not been run
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 7: needs a real governed session and has not been run
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 8: needs a real governed session and has not been run
SKIPPED [1] tests/hooks/test_launch_level_observations.py:453: OB-H1 item 9: needs a real governed session and has not been run
SKIPPED [7] tests/paid/test_terminal_asks_real.py: paid_real tests start real model sessions that cost money: they need BOTH the --paid-run option and the environment var
SKIPPED [5] tests/skills/test_implement_unattended.py:910: the unattended feature is already in the merge base
SKIPPED [4] tests/skills/test_implement_unattended.py:928: the unattended feature is already in the merge base
SKIPPED [2] tests/skills/test_implement_unattended.py:935: the unattended feature is already in the merge base
SKIPPED [1] tests/skills/test_implement_unattended.py:953: the unattended feature is already in the merge base
SKIPPED [1] tests/swarm/test_tmux_detached.py:130: patched-tmux path covers monkeypatched absence
SKIPPED [10] tests/vcs/test_check_message.py:341: conventional-pre-commit is not installed
SKIPPED [1] tests/hooks/test_launch_level_pre_push.py:752: T-16c second uid: needs root and setpriv to push as another uid; the group-writable record above is the stand-i
