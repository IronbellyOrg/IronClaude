# Codegraph grounding (part 05 plan, issue 1670)

## Run state

- index_state: unknown (the status tool answered "Changes since index: unknown (measurement timed out or failed)"), so not fresh
- access: mcp
- checked_at: 2026-12-27T02:57Z
- worktree_root: the checkout of branch ironbelly/issue-1670
- token: graph:stale-unknown. No codegraph lookup was made; Grep and Read were used for everything below.

## Resolved symbols

All in `.dev/eval-workspaces/exp-subtract-first/` (read with Grep and Read at commit 8e50145955):

- `sides.py`: `STEPS_A`, `STEPS_B` (lines 409 to 410), `ask` (444), `blocks` (460), `rulings` (482), `remove_first` (506), `brief` (615), `files` (623), `execute` (635), `STEP` (659), `run_side` (662), `prompt` (110), `SEATS` (41, already holds `fixer` and `reviewer`), `READ` (413).
- `counter.py`: `LINE` (13), `fields` (33), `place` (39): the finding-line reader that `sides.py` already uses at line 534.
- `score.py`: `run_row` reads `repair` and `rulings.came_back` already (lines 280 to 291); `RUN_HEAD` has the columns "repair ran" and "rulings" (244).
- `PLAN.md` lines 106 to 107: "Part 05 adds `came_back` and the field `repair` (true exactly when a fixer call ran)"; lines 179 to 180: fixer `claude-sonnet-5-6`, reviewer `gpt-6.1-terra`.
- `prompts/`: `adviser.md`, `brief.md`, `executor.md`, `helper.md` exist; `review.md` and `fixer.md` do not.
- `tests/`: `test_sides.py` holds the stand-in `Models` and the fixtures `made`, `side`; `test_repair.py` does not exist.

## Dependents

- `run.py` `run_cases` calls `sides.run_side` and writes its record; it needs no change for new record fields.
- `score.py` `checked` validates a result line; a new field must be accepted there (Task 4 names it).
- `tests/test_sides.py` asserts the exact list of saved files of a run and the calls per side; the tests that count calls after `execute` need the stand-in to answer the reviewer (Task 2 names it).

## Pre-check

Done with Grep and Read after the Wave 3 gate passed (5 tasks, 4 phases, no numbered or checkbox line).

- Files the tasks name: `sides.py`, `run.py`, `score.py`, `counter.py`, `PLAN.md`, `tests/test_sides.py`, `prompts/` exist; `prompts/review.md`, `prompts/fixer.md` and `tests/test_repair.py` are new and do not exist yet.
- Line numbers the plan cites, confirmed by Grep at commit 8e50145955: `sides.py` 409 (`STEPS_A`), 413 (`READ`), 444 (`ask`), 460 (`blocks`), 644 to 658 (saving of the final files), 661 (`STEP`), 664 (`run_side`), 690 to 696 (sums over the calls), 698 (`not_keep`); `run.py` 430 (parser of the command `run`); `score.py` 82 (`checked`), 280 to 291 (inside `run_row`, which starts at 278); `PLAN.md` 106 to 107 and "Limits of the runner" at 125; `tests/test_sides.py` 843 (the list of saved files). `src/superclaude/skills/sc-implement-protocol/refs/retry.md` line 159 holds the limit (at most 5 blocking families, at most 2 files).
- Count: 5 tasks checked, 0 named files missing among those that should exist, 0 unnamed dependents.
- Dependents no task names: none found. `run.py` `run_cases` passes the record through unchanged.
