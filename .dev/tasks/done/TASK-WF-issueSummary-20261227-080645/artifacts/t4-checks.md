# Final checks of part 1

Each line names the summary that holds the command and its output.

- `uv run pytest tests/skills tests/docs -q -k 'release or post_release or testing'`: pass, 2039 passed (`./t4-test-1.md`)
- `uv run pytest tests/skills/test_model_alias_policy.py -q`: pass, 229 passed (`./t4-alias-1.md`)
- `make lint`: pass (`./t4-lint-1.md`)
- `make sync-dev && make verify-sync`: pass (`./t4-sync-1.md`)

No local run of the full test suite (coordinator's instruction of 2026-12-27: the hosted checks are the full gate).

Changed files outside `.dev/`: `.gitignore`, `docs/designs/sc-release-testing.md`, files under `docs/testing/`, `tests/skills/test_model_alias_policy.py` and `tests/skills/test_release_testing_step_files.py`. `docs/testing/release/G18-installer-doctor.md` is an exception to the listed files.
