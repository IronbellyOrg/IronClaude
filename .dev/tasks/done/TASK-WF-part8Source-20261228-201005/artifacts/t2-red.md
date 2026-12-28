argv: uv run pytest tests/pr_submit/test_contract_setup_diagnosis.py tests/cli/reflect/test_contract_status_cli.py tests/pr_submit/test_gate_helper_differentials.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=30 of=61 truncated=no
raw: .dev/evidence/TASK-WF-part8Source-20261228-201005/t2-red-20261228T203540Z-e318eebb.log sha256=e318eebbf6093a8f6fdf28d935a35bce0ac911af326dfa2eb65dbf74f90023f3 bytes=6945 lines=61 redactions=0
@@ raw 2-25 sha256=213523b3aff71d6b2a4962888440d84a6eab56475a4e1101ff63e2cedf022585
=================================== FAILURES ===================================
__________________ test_tracked_override_is_missing_not_ready __________________
tests/pr_submit/test_contract_setup_diagnosis.py:487: in test_tracked_override_is_missing_not_ready
    assert d.state is ContractState.MISSING
E   AssertionError: assert <ContractState.READY: 'ready'> is <ContractState.MISSING: 'missing'>
E    +  where <ContractState.READY: 'ready'> = Diagnosis(state=<ContractState.READY: 'ready'>, checked_paths=[PosixPath('/tmp/pytest-of-coder/pytest-5992/test_tracke...idation-report.yaml'), validation_result='passed', blockers=[], next_command='/sc:pr-submit --monitor 3 --pr <number>').state
E    +  and   <ContractState.MISSING: 'missing'> = ContractState.MISSING
_________________ test_tracked_probe_files_are_not_evidence[] __________________
tests/pr_submit/test_contract_setup_diagnosis.py:500: in test_tracked_probe_files_are_not_evidence
    assert d.state is ContractState.EVIDENCE_MISSING
E   AssertionError: assert <ContractState.READY: 'ready'> is <ContractState.EVIDENCE_MISSING: 'evidence_missing'>
E    +  where <ContractState.READY: 'ready'> = Diagnosis(state=<ContractState.READY: 'ready'>, checked_paths=[PosixPath('/tmp/pytest-of-coder/pytest-5992/test_tracke...idation-report.yaml'), validation_result='passed', blockers=[], next_command='/sc:pr-submit --monitor 3 --pr <number>').state
E    +  and   <ContractState.EVIDENCE_MISSING: 'evidence_missing'> = ContractState.EVIDENCE_MISSING
______ test_tracked_probe_files_are_not_evidence[/validation-report.yaml] ______
tests/pr_submit/test_contract_setup_diagnosis.py:500: in test_tracked_probe_files_are_not_evidence
    assert d.state is ContractState.EVIDENCE_MISSING
E   AssertionError: assert <ContractState.READY: 'ready'> is <ContractState.EVIDENCE_MISSING: 'evidence_missing'>
E    +  where <ContractState.READY: 'ready'> = Diagnosis(state=<ContractState.READY: 'ready'>, checked_paths=[PosixPath('/tmp/pytest-of-coder/pytest-5992/test_tracke...idation-report.yaml'), validation_result='passed', blockers=[], next_command='/sc:pr-submit --monitor 3 --pr <number>').state
E    +  and   <ContractState.EVIDENCE_MISSING: 'evidence_missing'> = ContractState.EVIDENCE_MISSING
_________ test_contract_status_validate_leaves_tracked_evidence_alone __________
tests/cli/reflect/test_contract_status_cli.py:314: in test_contract_status_validate_leaves_tracked_evidence_alone
    assert "state: evidence_missing" in result.output
E   AssertionError: assert 'state: evidence_missing' in 'state: ready\noverride_present: True\noverride_locked: True\nshipped_locked: True\nchecked_paths:\n  - /tmp/tmpuj329u...ffc0c5cac0c08ce0\n  validated_surfaces=check_runs,comments,reviews\n  decline_validation=not_exercised\n  blockers=0\n'
E    +  where 'state: ready\noverride_present: True\noverride_locked: True\nshipped_locked: True\nchecked_paths:\n  - /tmp/tmpuj329u...ffc0c5cac0c08ce0\n  validated_surfaces=check_runs,comments,reviews\n  decline_validation=not_exercised\n  blockers=0\n' = <Result okay>.output
@@ raw 56-61 sha256=b0319f1356e4ee389ad72acfbd49bb210a829b7a3d7b253ce1e8e4a58a5b8fd0
=========================== short test summary info ============================
FAILED tests/pr_submit/test_contract_setup_diagnosis.py::test_tracked_override_is_missing_not_ready
FAILED tests/pr_submit/test_contract_setup_diagnosis.py::test_tracked_probe_files_are_not_evidence[]
FAILED tests/pr_submit/test_contract_setup_diagnosis.py::test_tracked_probe_files_are_not_evidence[/validation-report.yaml]
FAILED tests/cli/reflect/test_contract_status_cli.py::test_contract_status_validate_leaves_tracked_evidence_alone
4 failed, 51 passed, 7 warnings in 1.29s
