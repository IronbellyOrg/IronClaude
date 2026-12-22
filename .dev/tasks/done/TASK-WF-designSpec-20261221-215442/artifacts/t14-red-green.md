# Task 14 red and green runs

Files: `tests/engine/test_runbook.py` (four new tests and a `GUIDE` path constant), `docs/developer-guide/sweep-engine.md`, `docs/developer-guide/sweep-engine-runbook.md`. `docs/designs/issue-watcher-chain-map.md` was checked and not edited.

New tests: `test_the_guide_and_the_runbook_give_one_x006_answer_for_the_wake_send`, `test_the_runbook_promises_no_decision_wake_at_the_first_seed`, `test_the_workspace_line_text_does_not_say_the_sweep_limit_stays_for_good`, `test_the_guide_and_the_runbook_agree_on_the_dates_they_state`.

## Red: the new tests against the two docs as they were before the edit

The two docs were put back to their `git show HEAD:` text (the task's start text; `git status` showed neither doc modified), the tests run, then the edited docs were copied back.

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/engine/test_runbook.py -q -p no:cacheprovider -rf` (full output in `./artifacts/t14-run-red.txt`)
Exit code: 1
Key line: `4 failed, 10 passed`. Reasons:
- x006 test: `assert not <re.Match ... match='has to be re-run'>` (the guide still asks for the re-run).
- first-seed test: `assert not <re.Match ... match='bootstrap` wake that lists'>` (the runbook still promised the decision wake).
- workspace test: `'`--module sweep` stays' is contained here` (the runbook line 102 sentence).
- dates test: `{('one', '2026-12-14')} == {('one', ...), ('two', '2026-12-15')}` (the guide did not name the stage-two install date as an install).

## Green: after the edits

Command: `PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/engine/test_runbook.py -q -p no:cacheprovider` (output in `./artifacts/t14-run-green.txt`)
Exit code: 0
Key line: `14 passed`

Command: `uv run pytest tests/engine tests/docs -q -p no:cacheprovider`
Exit code: 0
Key line: `842 passed, 3 skipped`

## Text checks

- `rg -n "has to be re-run|has to be run again" docs/developer-guide/sweep-engine.md`: exit 1, no line.
- `rg -n "(since|from) 2026-12-15" docs/developer-guide/sweep-engine.md docs/developer-guide/sweep-engine-runbook.md`: exit 1, no line (before the edit it matched lines 7, 9, 164, 165 and 170 of the guide).
- `rg -n "757" docs/designs/issue-watcher-chain-map.md`: 17 lines, every one also names #1347 and says 757 is closed or replaced (lines 118 to 121, 140 to 146, 171, 185, 189, 339, 348, 356, 370, 385). No row names 757 as a live target, so the file is not edited.
- `uv run ruff check tests/engine/test_runbook.py`: exit 0. `uv run ruff format --check tests/engine/test_runbook.py`: exit 0.

## Statements read against the code and left as they were

- Runbook workspace caps (100, 145, 205 seconds; 55 seconds left to start a project): match `_term_cap` in `src/superclaude/cli/engine/workspace.py` (module timeouts 100 sweep, 45 asks, 60 coord_watch; `PROJECT_OVERHEAD_S` 35, `MIN_TERM_S` 20).
- Runbook first-seed sentence (was line 96): contradicted by `_seed` in `src/superclaude/cli/coord_watch/changes.py` (silent seed) and `test_a_first_scan_with_an_outstanding_decision_sends_no_bootstrap` in `tests/engine/test_quiet_tick.py`; corrected.
