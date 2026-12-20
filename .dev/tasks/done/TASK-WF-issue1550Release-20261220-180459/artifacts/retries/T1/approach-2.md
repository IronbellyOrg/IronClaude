Implementer claims (attempt 2, not verified by review):
1. Built: `--tests fast|full` in parse_flags (TESTS_ARG), TESTS_MODE=full and MODE_LINE in the State block, tests_mode and select_rows appended after expand_rows in common.sh, header token and reuse lists updated.
2. Why: one shared selection rule that file-tests.sh (Task 2) and record.sh (Task 3) call after expand_rows and read_subs; the guard refuses mode_conflict before ROWS_JSON changes; jq reads SUBS from $WORK as build_rows does.
3. Fix pass (A2): docs/testing/release/a6-baseline.md line numbers 278, 282, 288 moved to 289, 293, 299 (coordinator decision msg_208750bca033, line numbers only).
4. Believed met: T1.AC1 (common.sh:155, 176), T1.AC2 (common.sh:483), T1.AC3 (common.sh:487-495), T1.AC5 (no runtime id read).
5. Believed unmet and not fixable inside Task 1: the part of T1.AC4 that needs tests/skills/test_release_testing_protocol.py to pass. Its test at line 829 needs `mode_conflict` named in the skill text; plan Task 4 owns that SKILL.md error-table row and lists this test as its own criterion, so editing SKILL.md now would do Task 4's reserved edit.
