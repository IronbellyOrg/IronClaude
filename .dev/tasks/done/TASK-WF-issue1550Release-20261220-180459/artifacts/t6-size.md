# Size of the change for issue 1550 (Task 6)

Measured with `git add .dev/tasks && git diff --numstat HEAD` on the working tree, where HEAD is the merge base with `origin/integration` (13d0aa6de; the two newer integration commits touch only review-panel files, none of mine). Product code is every `src/` or `plugins/` file that is not Markdown, tests are `tests/`, prose is every Markdown file outside `.dev/tasks/`.

| Category | Files | Lines added | Lines removed |
|---|---|---|---|
| Product code (3 bash scripts: `common.sh`, `file-tests.sh`, `record.sh`) | 3 | 95 | 12 |
| Tests (3 existing test files, no new file) | 3 | 71 | 4 |
| Prose (command and skill text, the result template, the user guide, the release test steps, the changelog, the routing guide with its byte copy) | 13 | 50 | 36 |
| `.dev/tasks` Markdown (plan, ledger, notes, review files: counted as prose by `git diff --numstat`, kept apart here) | 43 | 3262 | 0 |
| `.dev/tasks` other files (logs, diffs, yaml) | 29 | 1927 | 0 |

For the pull request: product code and tests, then prose outside `.dev/tasks`:

- Code: +95 / -12 (107 changed lines). Most of it is script header text (usage, the mode line, the `mode_conflict` refusal) and the two helpers `tests_mode` and `select_rows`.
- Tests: +71 / -4 (75 changed lines): three new tests (two in `test_release_testing_file_tests.py`, one in `test_release_testing_record.py`) and the four prose checks of `test_release_testing_command.py` that the new option broke.
- Prose: +50 / -36 (86 changed lines), of which `docs/testing/release/a6-baseline.md` is 11 / 11 (line numbers only).
- Together 268 changed lines against the issue's initial estimate of under 300.

Reused, not rewritten: `catalogue_rows`, `expand_rows`, `find_candidates`, `read_subs` and `found_number` of `common.sh` (the safety rows come from the catalogue's safety column, no row id is written in any script), the settings pass and read-backs of `file-tests.sh`, `compute_build` and `build_rows` of `record.sh`, and the existing test fixtures (`arm`, `existing`, `rows_parent`, `setup_rows`, `world`, `arm_build`, `parent_for`, `rcomment`). No new script, no new test file, no second catalogue.

Files outside the issue's allowed list, each with its approval: the eight files of decision D1 (`templates/result.md` of the pipeline skill, `CHANGELOG.md`, `HOW-WE-WORK.md` with its byte copy, `docs/user-guide/commands.md`, `docs/user-guide/flags.md`, `docs/testing/release/G01-routing-help.md`, `docs/testing/release/README.md`) and `docs/testing/release/a6-baseline.md` (line numbers only, coordinator decisions msg_208750bca033 and msg_479fcfb9fbdd, under Clay's standing direction).
