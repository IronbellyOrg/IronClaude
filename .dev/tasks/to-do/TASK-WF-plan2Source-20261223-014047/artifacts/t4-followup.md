# Follow-up fix to Task 4, found on 2026-12-23 after it was recorded complete

The wider test run made during Task 8 (`tests/review/decide tests/skills tests/agents`) failed two
tests in `tests/skills/test_release_testing_coverage.py`: every shipped agent must be in exactly
one row of the release-test catalogue, and the 13 `decide-*` agent files added by Task 4 were in
none. Task 4 ran only its own tests, so it was recorded complete with this failing.

Fix (outside the plan's task text, needed for the regression gate):

- `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md`: row G03 covers the
  13 agents and `src/*/agents/decide-*.md`.
- `docs/testing/release/G03-review-reflect.md`: the same `covers:` names and one read-only file
  check per agent in Tier A (no model call).

Verified: `tests/skills/test_release_testing_coverage.py` and
`tests/skills/test_model_alias_policy.py`, 207 passed.
