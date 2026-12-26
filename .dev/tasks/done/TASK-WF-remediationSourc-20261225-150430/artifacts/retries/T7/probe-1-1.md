8c5eeb30f7dcc89e2998dd725ec932669a364da3
family: speed-test-evidence
defect form: t7-test.log states a test result (a run that passed) with no saved output file under ./artifacts/ that shows it.
command (run in the package folder): grep -n -e 'speed' -- artifacts/t7-test.log artifacts/pr-notes.md artifacts/t7-version-hits.md
before:
artifacts/t7-test.log:32:  tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[backslash-lines-64KB]
artifacts/t7-test.log:59:  and the speed case): 893 passed on the base copy and 893 passed in the changed tree.
coupled sites (same file, same defect form, no saved output behind the claim):
- artifacts/t7-test.log:34-36: "load 16 to 19", "6506 passed" for tests/hooks, "alone on both the base copy and the changed tree".
- artifacts/t7-test.log:58-59: "893 passed" on both trees without the first file.
- artifacts/t7-test.log:61-62: the whole-suite collection run with -k ("2 passed, 1 skipped, 54145 deselected").
- artifacts/t7-test.log:39-46: the watcher sentence; its output was saved outside the package only.
after:
artifacts/t7-test.log:33:  tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[backslash-lines-64KB]
artifacts/t7-test.log:39:    all four speed cases alone, changed tree: 4 passed, rc=0 -> ./artifacts/t7-speed-changed.log (18 lines)
artifacts/t7-test.log:40:    all four speed cases alone, base copy:    4 passed, rc=0 -> ./artifacts/t7-speed-base.log (18 lines)
