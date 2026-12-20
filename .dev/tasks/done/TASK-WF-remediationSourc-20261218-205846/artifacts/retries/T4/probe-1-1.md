379203806c7558caa452738c47b438af488e8b1a
family ac3-test-location
defect: the tenth test named in Task 4 sits in tests/sweep/test_relay_contract.py, not in tests/asks/test_asks.py as T4.AC3 says
command: grep -n -F "stale_transcript_older_than_72_hours" tests/sweep/test_relay_contract.py tests/asks/test_asks.py
before: tests/sweep/test_relay_contract.py:230:def test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed(
coupled sites: tests/sweep/test_relay_contract.py:49 and :54 (`_run_sweep`, the helper the test calls); the fixtures sweep_root, patch_orca, patch_git, fixed_now, sweep_home of tests/sweep/conftest.py
after: tests/asks/test_asks.py:1020:def test_stale_transcript_older_than_72_hours_from_a_real_sweep_payload_is_not_relayed(  (no hit in tests/sweep/test_relay_contract.py)
