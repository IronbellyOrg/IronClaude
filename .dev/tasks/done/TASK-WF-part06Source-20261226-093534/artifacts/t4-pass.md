argv: uv run pytest -p no:cacheprovider -q -rA tests/swarm/test_t2_env_contract.py
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=23 of=31 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t4-pass-20261226T095932Z-4544032f.log sha256=4544032f79bdc4f3625d8ed77137e71bd79c45f27bc07420393762a1151c7c03 bytes=2713 lines=31 redactions=0
@@ raw 9-31 sha256=05efbd2c51ad26d30febab24057b47f891985c573f72ab6b4b30a3b659c7d069
=========================== short test summary info ============================
PASSED tests/swarm/test_t2_env_contract.py::test_env_var_names_match_spec
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_returns_transport_config
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_models_dense_and_ordered_by_slot
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_collects_up_to_max_slots
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_strips_whitespace
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_whitespace_only_treated_as_missing
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_immutable_transport_config
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_missing_url
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_missing_key
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_missing_all_models
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_missing_everything
PASSED tests/swarm/test_t2_env_contract.py::test_transport_env_error_message_lists_missing_names
PASSED tests/swarm/test_t2_env_contract.py::test_read_env_default_reads_os_environ
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[blank-credentials]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[enough-models]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[missing-address]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[skipped-models-only]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[sparse-slots]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_matches_read_env[white-space-slots]
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_fails_when_package_cannot_be_imported
PASSED tests/swarm/test_t2_env_contract.py::test_readiness_script_falls_back_to_plain_python
21 passed, 1 warning in 9.45s
