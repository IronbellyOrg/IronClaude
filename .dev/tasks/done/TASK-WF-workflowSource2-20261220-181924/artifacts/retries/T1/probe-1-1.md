e559f8fe4ef0b9a7a6ac8cdd7df65d0442d3dbba
family: vacuous-behaviour-test
defect form: a rows test that changes a step file but checks only the FILED id list, which after the one-row-per-group change depends only on the catalogue, so it cannot see how the step file was read.
command: grep -n -F 'row_lines(res, "FILED")] == DEFAULT_IDS' tests/skills/test_release_testing_file_tests.py
before:
1230:    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
1257:    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
1834:    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
1931:    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
coupled sites: 1230 (test_rows_expansion_group_with_and_without_tier_c, also checks the Runner lines and the G02 body, not vacuous); 1834 (test_rows_a_third_brace_cannot_rebuild_a_slot_from_step_text, also checks the body); 1931 (test_rows_helper_and_gh_text_never_forge_a_line, changes no step file); only 1257 (test_rows_a_heading_inside_a_fenced_block_is_not_a_step) needs the body check.
after:
1230:    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
1257:    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
1836:    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
1933:    assert [line.split()[1] for line in row_lines(res, "FILED")] == DEFAULT_IDS
1259:    assert g02.startswith("Runner: agent\n") and "cmd: fake" not in g02
mutant check: removing the fence line of step_entries in common.sh makes the test fail (1 failed), restored after
