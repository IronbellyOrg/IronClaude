# Breaking each real helper makes its test fail

## _paths_resolve

- Test: `test_paths_resolve_differential_presence_not_observation_flips_gate`
- Exit code with the helper broken: 1
- First failure line: `E   AssertionError: assert 'paths_resolve' in {'classifier_matches', 'dest_under_pr_monitor', 'expected_not_polling', 'identity_observed', 'report_written'}`
- Summary: 1 failed, 1 warning in 0.91s

## _emission_shape_observed

- Test: `test_emission_shape_observed_differential_presence_not_observation_flips_gate`
- Exit code with the helper broken: 1
- First failure line: `E   AssertionError: assert 'emission_shape_observed' in {'classifier_matches', 'dest_under_pr_monitor', 'expected_not_polling', 'identity_observed', 'paths_resolve', 'report_written'}`
- Summary: 1 failed, 1 warning in 0.06s

## _resolve_optional_path

- Test: `test_resolve_optional_path_differential_dropping_guard_flips_empty`
- Exit code with the helper broken: 1
- First failure line: `E   AssertionError: assert <ContractState.VALIDATION_MISSING: 'validation_missing'> is <ContractState.EVIDENCE_MISSING: 'evidence_missing'>`
- Summary: 1 failed, 1 warning in 0.06s

## _stale_blockers

- Test: `test_stale_blockers_differential_dropping_hash_check_flips_mismatch`
- Exit code with the helper broken: 1
- First failure line: `E   AssertionError: assert <ContractState.READY: 'ready'> is <ContractState.STALE: 'stale'>`
- Summary: 1 failed, 1 warning in 0.08s

## _negative_control_checks

- Test: `test_negative_control_checks_differential_constant_true_flips`
- Exit code with the helper broken: 1
- First failure line: `E   assert True is False`
- Summary: 1 failed, 1 warning in 0.07s

The three product files were restored byte for byte after each run.
