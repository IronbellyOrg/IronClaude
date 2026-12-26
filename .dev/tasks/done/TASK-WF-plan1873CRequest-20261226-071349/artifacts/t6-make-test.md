argv: make test
exit code: 2
result: fail
complete: yes
summary: kind=command kept=129 of=2032 truncated=no
raw: .dev/evidence/TASK-WF-plan1873CRequest-20261226-071349/t6-make-test-20261226T093442Z-6675a62f.log sha256=6675a62f2cffa1071c98f12cbf289d988727ad3ffecd7a1013611a83ca3ddf07 bytes=165641 lines=2032 redactions=0
@@ raw 1-20 sha256=92074a25c7274d92c646f6bc7b7e6a71ca1b3858c332e8f8d513e86731aca73e
Running tests...
uv run pytest
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1671
configfile: pyproject.toml
testpaths: tests
plugins: superclaude-6.5.0, anyio-4.16.0
collected 54816 items / 1 skipped

tests/hooks/test_launch_level_guard_speed.py .                           [  0%]
tests/adversarial/test_scoring_contract_376.py ......................... [  0%]
........................................................................ [  0%]
........................................................................ [  0%]
............                                                             [  0%]
tests/agents/test_agent_frontmatter_policy.py ....s...s................. [  0%]
........................................................................ [  0%]
........................................................................ [  0%]
........................................................................ [  0%]
@@ raw 63-67 sha256=3ec0597971496969614275ed785dafc223ec609a88840fed4d6115b9534991e9
tests/asks/test_decision_view.py ....................................... [  3%]
.................................................                        [  3%]
tests/asks/test_failclosed_sentinels.py .............                    [  3%]
tests/asks/test_module_check.py ..........                               [  3%]
tests/asks/test_module_relay.py .............................            [  3%]
@@ raw 95-99 sha256=19a472f2db813544d828ba3e57140aa6714829b0a9c67ec2248b078cb44c8a7f
tests/audit/test_dependency_graph.py ..........                          [  4%]
tests/audit/test_dir_assessment.py ............                          [  4%]
tests/audit/test_dnsp_all_agents_fail_bypass.py ........................ [  4%]
........................                                                 [  4%]
tests/audit/test_dnsp_dedup_collapse.py ......................           [  4%]
@@ raw 132-136 sha256=d477c823416d082c47475f5eed3af107861609cde178df0d10c43feefca38752
tests/audit/test_profile_generator.py .................                  [  5%]
tests/audit/test_profiler.py .............................               [  5%]
tests/audit/test_regression_halt_pass1_fail2.py ...............          [  5%]
tests/audit/test_report_completeness.py ...........                      [  5%]
tests/audit/test_report_depth.py ..................                      [  5%]
@@ raw 201-205 sha256=7e37013a0edcb29dd77dcd44ed5b891b0bc986fdefb0be3555c3c559fbe381ce
tests/cli/eval/test_expect_duration.py ...................               [  7%]
tests/cli/eval/test_expect_exit_code.py ....................             [  7%]
tests/cli/eval/test_expect_failure.py .............                      [  7%]
tests/cli/eval/test_expect_file.py ..................                    [  8%]
tests/cli/eval/test_expect_jsonl.py ...................                  [  8%]
@@ raw 331-335 sha256=1f4f9ecca36b04911c3182f5c120a4ed200866c6112b05225aa92ce58103fb21
tests/cli/test_install_codegraph.py .................................... [ 11%]
......................                                                   [ 11%]
tests/cli/test_install_failures.py ......                                [ 11%]
tests/cli/test_install_hooks.py ........................................ [ 11%]
.................                                                        [ 11%]
@@ raw 1237-1250 sha256=998728a63d37371188bd5b1bcaff5db2658ec72bdb4423a3fd117ef6cbcc1a6d
tests/skills/test_allowed_files_eval.py ................................ [ 63%]
...........................................................              [ 63%]
tests/skills/test_api_error_detection_run.py ..
detected at +10 min after the error (first sweep at or after W=10; sweeps every 5 min; transcript age 10 min >= 5)
......................... [ 63%]
...............                                                          [ 63%]
tests/skills/test_api_error_recovery_run.py ......
  +0 min sweep: not-due send_allowed=False (last transcript entry is 0:00:00 old, needs 5 min; 0:00:00.139000 since last semantic progress, needs W=10 min)
  +5 min sweep: not-due send_allowed=False (0:05:00.139000 since last semantic progress, needs W=10 min)
  +10 min sweep: S12 send_allowed=True (terminal API error, idle at an empty prompt, W and transcript age reached)
  +10 min sent the retry message once for incident cdd68c50
  +15 min sweep: not-due send_allowed=False (no terminal API error in the latest completed turn: the generic S3 path, not this message)
  +15 min substantive resumed work seen (a new assistant turn)
  detect +10 min -> record intent in run notes -> send once (+10 min) -> observe progress +15 min | gateway message requests: 2 | simulated coordinator, scripted gateway
@@ raw 1633-1637 sha256=5b03865ccb01889686e28cfb172e8c7b4ae124357538e2dee27cc28cef907204
tests/swarm/test_outputspec.py ....................                      [ 85%]
tests/swarm/test_parallel_executor_routing.py .........                  [ 85%]
tests/swarm/test_parse_error_salvage.py ......................           [ 85%]
tests/swarm/test_per_lens_templates.py ..........................        [ 85%]
tests/swarm/test_preflight.py .......................................... [ 85%]
@@ raw 1907-1915 sha256=88f9509beeffd0fb0b9a2796346c243e0843e22065d363bed20e49020155a69a
................                                                         [100%]

=================================== FAILURES ===================================
__ test_a_kill_before_the_final_state_commit_is_interrupted_on_the_next_tick ___
tests/engine/test_worker.py:325: in test_a_kill_before_the_final_state_commit_is_interrupted_on_the_next_tick
    assert result.status == "ran" and result.modules[0]["status"] == "running"
E   AssertionError: assert ('ran' == 'ran'
E     
E       ran and None == 'running')
@@ raw 1970-1982 sha256=817d295edc32709def7125fbbed4ec98bdfb312bdae951a1c2ce4aa1ee922cdd
    candidate = {f"shard-{i}": {} for i in range(cli.lanes.load_lanes()["shards"])}

tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[first shard-tests/b/test_b.py::test_b1\ntests/b/test_moved.py::test_b1\n-None]
tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[first shard-tests/b/test_b.py::test_b1\ntests/b/test_moved.py\n-None]
tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[first shard-tests/b/test_b.py::test_b1 -> tests/b/test_moved.py::test_b1\n-rows2]
tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[last shard-tests/b/test_b.py::test_b1\ntests/b/test_moved.py::test_b1\n-None]
tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[last shard-tests/b/test_b.py::test_b1\ntests/b/test_moved.py\n-None]
tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[last shard-tests/b/test_b.py::test_b1 -> tests/b/test_moved.py::test_b1\n-rows2]
tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[lint-serial-tests/b/test_b.py::test_b1\ntests/b/test_moved.py::test_b1\n-None]
tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[lint-serial-tests/b/test_b.py::test_b1\ntests/b/test_moved.py\n-None]
tests/ci_support/test_selection_check.py::test_a_test_renamed_into_a_file_that_is_skipped_as_a_whole_fails[lint-serial-tests/b/test_b.py::test_b1 -> tests/b/test_moved.py::test_b1\n-rows2]
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/ci_support/test_selection_check.py:1303: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1671
    last = f"shard-{cli.lanes.load_lanes()['shards'] - 1}"
@@ raw 1990-2032 sha256=5c8edd73ac30994be6ba8193603a2943383d1b6d513da5711306b415d7ca82ef
    count = cli.lanes.load_lanes()["shards"]

tests/ci_support/test_selection_lane.py::test_a_shard_lane_without_an_assignment_is_an_error
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/ci_support/test_selection_lane.py:48: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1671
    table = cli.lanes.load_lanes()

tests/cli/reflect/test_contract_status_cli.py::test_contract_status_runs_without_tasklist
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/cli/reflect/test_contract_status_cli.py:90: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
    with cli_runner.isolated_filesystem():

tests/cli/reflect/test_contract_status_cli.py::test_contract_status_does_not_launch_reflect_audit_machinery
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/cli/reflect/test_contract_status_cli.py:109: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
    with cli_runner.isolated_filesystem():

tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_does_not_write_lock_by_default
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/cli/reflect/test_contract_status_cli.py:133: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
    with cli_runner.isolated_filesystem() as fs:

tests/cli/reflect/test_contract_status_cli.py::test_contract_status_output_is_metadata_only
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/cli/reflect/test_contract_status_cli.py:157: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
    with cli_runner.isolated_filesystem():

tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_output_redacts_raw_payload_body
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/cli/reflect/test_contract_status_cli.py:259: DeprecationWarning: 'isolated_filesystem' is deprecated and will be removed in Click 9.0. Use 'tempfile.TemporaryDirectory' or pytest's 'tmp_path' fixture with absolute paths instead.
    with cli_runner.isolated_filesystem() as fs:

tests/identity/test_workflow_aggregators.py::test_the_edited_workflow_passes_every_rule
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/identity/test_workflow_aggregators.py:308: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1671/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1671
    return lanes.load_lanes()

tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_wrong_operand_state_mutation_detected
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_loaded_start_index' in scope 'class-level' (occurrence #2)
    warnings = check_duplicate_variables(entries)

tests/pipeline/test_release_gate_validation.py::TestKnownBugPatterns::test_sentinel_ambiguity_detected
  /home/coder/workspaces/worktrees/IronClaude/issue-1671/src/superclaude/cli/pipeline/invariant_pass.py:107: UserWarning: Duplicate variable_name '_replayed_event_offset' in scope 'class-level' (occurrence #2)
    warnings = check_duplicate_variables(entries)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/engine/test_worker.py::test_a_kill_before_the_final_state_commit_is_interrupted_on_the_next_tick
= 1 failed, 54713 passed, 93 skipped, 10 xfailed, 45 warnings in 4578.59s (1:16:18) =
make: *** [Makefile:16: test] Error 1
