# Task 1: the new gh word rows against the unchanged guard

- Guard: unchanged (HEAD 71565a9fd). Test file: `tests/hooks/test_launch_level_guard.py` with the new row list `test_gh_word_outside_command_position` in `GH_NAMED` (9 added lines, none removed).
- Command: `uv run pytest tests/hooks/test_launch_level_guard.py -q -p no:cacheprovider -k gh_word_outside_command_position -rA`
- Result: 8 failed, 12 passed, 4643 deselected. Summary with every test id: `./artifacts/t1-red-run.md` (result line 103).

| Row | Command | Expected | Result at W, WA, F, FS |
|---|---|---|---|
| 0 | `curl -X PUT https://api.github.com/repos/o/r/pulls/1/merge gh` | merge message | failed at all four (the guard allows it today, status 0) |
| 1 | `wget https://uploads.github.com/repos/o/r/releases/1/assets gh` | GitHub write message | failed at all four (allowed today, status 0) |
| 2 | `gh api repos/o/r/pulls/5` | no refusal | passed at all four |
| 3 | `flock /tmp/l gh mm 5` | no refusal | passed at all four |
| 4 | `gh pr view 1; echo gh pr merge 5` | merge message | passed at all four |

Failing test ids: `test_gh_named_cases[gh-gh_word_outside_command_position-0-W]`, `-0-WA]`, `-0-F]`, `-0-FS]`, `-1-W]`, `-1-WA]`, `-1-F]`, `-1-FS]`.

Lint: `uv run ruff check` and `uv run ruff format --check` on the file ended with status 0 (`./artifacts/t1-lint.md`).
