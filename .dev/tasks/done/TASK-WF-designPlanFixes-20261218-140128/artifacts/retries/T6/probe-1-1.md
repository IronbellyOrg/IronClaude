06226c9dca8027322801cc0a46dbc056f752fb8e
family: test10-bound-numbers (a number typed in a test that the script defines)
command: grep -nE '3600|600|120|\{30' tests/skills/test_release_testing_build_template.py
before:
  1321:    numbers = {30, 3600, 120, 600, 20}
coupled sites: the header-constants test of the same file reads the six assignments from the script (test_guard_the_bounds_of_the_header_are_assignments_of_the_script)
after: 1340:    numbers = bound_numbers(SCRIPT.read_text(encoding="utf-8"))
