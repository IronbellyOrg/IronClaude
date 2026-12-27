not run: a worker cannot restart or resume a coordinator session.
issue: pending coordinator
Static check instead: `check_run_rule_step` in `tests/skills/test_coordinator_startup_contract.py` passes (see `./t2-tests.log`); it pins the resume sentence and runs no Orca command.
