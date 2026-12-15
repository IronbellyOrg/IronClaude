306a5ef20d39d35b9e21371bbad4c033511fd5f8
family=extra-test
defect form: a test function added by the task beyond the one the task names
search: grep -n -E "^def test_.*size_ceiling" tests/skills/test_release_testing_protocol.py
before:
337:def test_release_and_prep_tests_assert_no_size_ceiling() -> None:
345:def test_size_ceiling_detector_flags_each_shape_and_only_those() -> None:
coupled sites: none (the second test calls size_ceiling_offenders, which the first test also calls; the helper stays)
after:
337:def test_release_and_prep_tests_assert_no_size_ceiling() -> None:
