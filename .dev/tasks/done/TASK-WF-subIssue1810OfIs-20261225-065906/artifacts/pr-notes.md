# Notes for the pull request (sub-issue 1810)

## Stated limits

These four limits are accepted on purpose. Each is shown by a test or stated here only.

1. A close marker formed at the join of custom template text and the start or end of the target is not broken, because the guard looks at the target text alone. Shown by `tests/swarm/test_prompt_injection_neutralization.py::test_stated_limit_marker_formed_at_start_join_survives` and `tests/swarm/test_prompt_injection_neutralization.py::test_stated_limit_marker_formed_at_end_join_survives`.
2. A job with the guard off and a template without markers is not checked by the early template check. Shown by `tests/swarm/test_preflight.py::test_template_close_marker_not_checked_when_guard_is_off`.
3. An old job record without saved markers resumes with only the default close marker guarded. Shown by `tests/swarm/test_resume_context.py::test_resume_of_record_without_saved_markers_guards_default_only`.
4. A model may still read a broken marker as a marker. Sentence only.

## Tests that pinned the old behaviour and were changed

- `EXPECTED_TOP_LEVEL_FIELDS` in `tests/swarm/test_manifest.py`: the name `accepted_delimiters` was added at the end, because the job record has one new optional field that holds the job's marker pair. No other name changed.
- The expected set of `test_public_surface` in `tests/swarm/test_preflight.py`: the names `neutralize_target_markers`, `RULE_TEMPLATE_CLOSE_MARKER` and `ResumeDelimitersError` were added, because the module lists three new public names. This makes the test stricter; nothing was removed.

## Failing and passing logs of Tasks 1 to 6

All under `./artifacts/` of this package.

- `t1-fail.log`, `t1-pass.log`
- `t2-fail.log`, `t2-pass.log`
- `t3-fail.log`, `t3-pass.log`
- `t4-fail.log`, `t4-pass.log`
- `t5-fail.log`, `t5-pass.log`
- `t6-fail.log`, `t6-pass.log`
