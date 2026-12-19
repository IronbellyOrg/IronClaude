# T15 notes

- The command now has `## Options` and `## Examples` after Usage; the prose flag line after the Usage block moved into the Options table.
- Expected failure until Task 16: `tests/commands/test_iteration_plan_command.py::test_the_sections_are_in_the_order_of_the_coordinator_command` fails because `SECTIONS` still lists the old seven sections. Task 16 changes `SECTIONS`. Every other test in that file, the worker-contract test and the turn-end test pass (1290 passed, 1 failed).
- Wording kept to what the code shows: the run id is the run folder name, which a start creates under the team file's `run_root` (`lib/intake.py` line 633, `lib/state.py` line 122). How `--resume` finds a run started with another team file is not stated in the skill; it is recorded as an open item in `t12-open-items.md`.
