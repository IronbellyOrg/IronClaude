## What this changes

Removes the made-up size and file-count limits from the release-testing and release-prep tests and from the release-testing design. The limits (a skill at most 80 or 110 lines, a command at most 70 or 95, reference pages 45 and 90, template budgets 20 and 36, a prep skill folder of exactly one file) were the sizes of two model skills (`sc-closeout-protocol`, 127 lines, and `commands/closeout.md`) turned into ceilings. The only real guidance in the repository is the developer guide's "Typical Size" column (`docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` lines 53 and 54), which is guidance and not a test. It is not touched.

Owner order (14 Dec 2026, about 7:25 PM Central): remove all of those caps.

Refs #1379.

## What was removed (17 entries) and what was kept (4 entries)

The full list, written before any edit, is the file `cap-inventory.md` in this package's `artifacts` folder (the plan package `TASK-WF-workflowSource-20261215-015308`). Each entry has path and line, the limit, its real source and the decision.

Removed (9 in tests, 8 in the design):
- `tests/skills/test_release_prep_protocol.py`: the 80-line test and the "folder holds exactly one file" test.
- `tests/commands/test_release_prep_command.py`: the 70-line test.
- `tests/skills/test_release_testing_protocol.py`: `SKILL_CAP`, `PROMOTE_CAP`, `RUN_CAP` and `test_line_caps_are_asserted`.
- `tests/commands/test_release_testing_command.py`: `COMMAND_CAP` and the 95-line test.
- `tests/skills/test_release_testing_templates.py`: the two line budgets and the one assertion that used them. The heading, marker, runner and safety checks all stay.
- `docs/designs/sc-release-testing.md`: the model skills' sizes, the "Files" row, the "about 650 lines against 1,575" clause, the closeout file-count remark, the "Budget (lines)" column, the sentence about the brief capping the skill at 127 lines, "so the skill stays at 11 files", and "under 110 lines".

Kept, with the reason in the inventory (these change what a script does, or follow a repo-wide rule, so they are not skill-size caps):
- The 49-row bound on how many GitHub issues one run files (`file-tests.sh` `ROW_CAP`, refusal `too_many_rows`) and its tests.
- The read bounds of the scripts (64 KB assignee table, the 500 and 1000 list sizes).
- The 200-character and output-line length bounds on text a script prints or posts.
- The two-fix-cycle rule and its `pass_cap` refusal.

One doubt for the owner: 49 equals today's catalogue size, so adding a row to the catalogue also needs that constant raised. That is a design question, not a skill-size cap, so it is left as it is.

Design lines that talk about "about N lines" of code for other pieces of work (lines 408, 433, 466, 492, 497 before the edit) are effort estimates and not limits: kept.

## New regression test

`test_release_and_prep_tests_assert_no_size_ceiling` in `tests/skills/test_release_testing_protocol.py` reads the five test files above with Python's `ast` module and fails on a line-count ceiling, a `*_CAP` number or a "folder holds exactly these files" check. It does not flag behavior checks (it passes on every other number check in those files).
- Before the removals: failed and named 12 sites (`artifacts/regression-before.log`).
- After the removals: passes (`artifacts/regression-after.log`).

## Evidence

- `uv run pytest tests/skills tests/commands tests/release_prep tests/identity -q`, `make lint`, `uv run ruff format --check` on the five test files and `make verify-sync`: see `artifacts/final-gate.log`.
- The change touches only the five test files and the design file (`artifacts/diff-stat.txt`). No skill, command, script or template under `src/superclaude/` changed, so `make sync-dev` had nothing to copy.

## Not edited here

- Pull requests 1375 and 1377 (issue 1269's page and command): their own worker.
- `tests/skills/test_coordinator_protocol.py` caps: the coordinator's own.
- The iteration-planning design on `clayphi/iteration-plan-build-*` (127-line router, 60-line refs, 100-line command, "about 68 files") and the `page_cap` limits of `clayphi/iteration-clickup-build-c0`: listed in the inventory for the iteration review unit.
- Pull request 1378 (issue 733) merged into `integration` while this work was running: the repo review-loop cap is now 3 fix cycles, and the release-testing text, script (`pass_cap`), tests and design still say 2. That is a behavior change of the skill, not a size cap, so it is left for its own pull request (kept entry 4 of the inventory).
- Old plan and brainstorm records that quote the old numbers stay as they are (they are history).

No `CLAUDE.md` patch was needed. Issue 769 is closed, so there would have been no owner issue to wait for.

## Process note

The plan was reviewed once before the work (one blocking finding, repaired and re-reviewed; the plan's first version is in `.dev/tasks/archive/`). The review ran at Tier 1 with one independent reviewer, not the full Tier 2 ensemble. Each of the 9 tasks was reviewed by a fresh reviewer; two tasks had one blocking finding each (an extra test in task 2, a dropped parenthetical in task 8) that was fixed and re-reviewed.
