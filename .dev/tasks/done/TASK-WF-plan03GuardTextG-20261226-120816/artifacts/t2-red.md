# Task 2: the new .git folder tests against the unchanged guard

- Guard: unchanged (HEAD 71565a9fd). Test file: `tests/hooks/test_launch_level_guard_l2_tokens.py` with three new lists and three new tests (40 added lines, none removed).
- Command: `uv run pytest tests/hooks/test_launch_level_guard_l2_tokens.py -q -p no:cacheprovider -rA --tb=line`
- Result: 28 failed, 163 passed. Summary with every test id: `./artifacts/t2-red-run.md` (result line 286).

| Test | Rows | Result at W, WA, F, FS |
|---|---|---|
| `test_cd_into_git_folder_is_tamper` | the seven rows of `CD_GIT_TAMPER` | all 28 failed: the guard allows each row today (status 0) |
| `test_cd_elsewhere_stays_allowed` | the five rows of `CD_GIT_ALLOWED` | all 20 passed |
| `test_clone_keeps_its_unknown_refusal` | `git clone /tmp/r.git` | all 4 passed (refused today with the unknown-command message) |

- No refused row is already refused by the guard for another reason, so no row is named here with another message.
- The 139 tests that the file held before all passed.
- Failing test ids: `test_cd_into_git_folder_is_tamper[<row>-<level>]` for each of the rows `cd .git && echo x >> config`, `cd /repo/.git && mv hooks old`, `pushd .git; cp /tmp/x hooks/`, `cd .git && ls`, `cd -P .git && ls`, `cd .GIT && ls`, `cd sub/.git/info && ls` and each of the levels W, WA, F, FS.
- Lint: `uv run ruff check` and `uv run ruff format --check` on the file ended with status 0 (`./artifacts/t2-lint.md`).
