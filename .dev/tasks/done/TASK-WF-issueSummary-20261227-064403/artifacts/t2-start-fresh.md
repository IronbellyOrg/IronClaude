not run: a worker cannot open a coordinator session.
issue: pending coordinator
Static check instead: `check_run_rule_step` in `tests/skills/test_coordinator_startup_contract.py` passes (see `./t2-tests.log`); it reads the step text and runs no Orca command.
