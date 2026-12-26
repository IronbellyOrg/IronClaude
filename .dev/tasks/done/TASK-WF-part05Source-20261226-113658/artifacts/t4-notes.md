# Task 4 notes (issue 1766, part 05)

- Failing-first run (`./artifacts/t4-failing.md:20-22`): `test_commands_run_without_a_shell` and `test_program_that_cannot_start_is_a_failed_result` failed on the code before the fix. `test_missing_program_is_a_failed_result_not_an_exception` passed already, as the plan expected, because the shell used before the fix also answers a missing program with exit code 127. The test was not changed to force a failure.
- `test_commands_run_without_a_shell` gives its script a second argument, the path of the file to write, so that the script needs no fixed path.
- By-hand check: the script was started twice with a mistake of its own before the run on record; `./artifacts/t4-byhand.md` says so.
- The log of `tests/cli/test_install_hooks.py` from the coordinator has not arrived; `./artifacts/t4-earlier-parts.md` names the command that was sent.
