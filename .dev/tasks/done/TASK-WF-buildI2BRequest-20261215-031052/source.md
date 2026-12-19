# Request: increment I-2b of the iteration planning skill (size caps withdrawn, skill aligned to the SC skills)

Plan the change below. Do not implement it. The skill is `src/superclaude/skills/sc-iteration-plan-protocol/`, its command is `src/superclaude/commands/iteration-plan.md`. The branch head holds I-1 and the finished I-2.

## Sources to read first

1. The audit change list, section 4, items 1 to 11: `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-iteration-plan-scale-alignment/result.md`, and the revised design beside it, `revised-design.md` (exact replacement texts for D13, DV14, DV15 and every size row; the aligned shape; the mandatory content requirements; the test design). The audit read commit `3a6f88418`; every cited line must be re-read at the current head before a task relies on it.
2. The rules of the earlier I-2 build: `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-planning-skill-build-i2.md` (and the I-2b brief `.../iteration-planning-skill-build-i2b.md`). Where a line states a size cap, the cap is withdrawn.

## What to build (audit items 1 to 10)

1. `SKILL.md`: a purpose paragraph (keeping both command paths named), `## Inputs` (command forms and a `Term | Meaning` table), the spawn call form and the retry rule in `## Rules` (and cut the duplicate spawn step 2 of `refs/cards.md`), `## Files of this skill` (the table now in `refs/files.md`), `## Return contract` (renamed from `## Result block`), `## Error handling` (the exit-code legend and the 37-row table `Code | Wave | When | Effect | Exit`, cell for cell equal to `data/error-codes.json`). The router wording ("This file is a router") goes.
2. Term table: `<run dir>` is an absolute path with `~` expanded (the worker guard refuses any path that starts with `~`); `<run-id>` is the run folder's name; `--session <id>` is the session id; `<checkout>` is defined too.
3. Delete `refs/files.md` and `refs/errors.md`; remove their two stale local copies under `.claude/skills/sc-iteration-plan-protocol/refs/` so `make verify-sync` passes (never staged). Fix every text that names them.
4. `refs/select.md`: the 16 selection rules as a numbered table written from `lib/selection.py`; `refs/map.md`: the 26 map checks (MAP-1 to MAP-26) as a two-column table written from each `map_<n>` body in `lib/mapcheck.py`; fix the stale line near `map.md:12`; story order in a lane from `workmap.py`.
5. `refs/assign.md` (rule 7 corrected, slugs in backticks, candidate filter, light profile, ceiling, theme-owner basis, the split rules in their own table), `refs/dependencies.md` (the five sources of hard edges; the two sentences near lines 27 to 28), `refs/approve.md` (the write-plan rules in words only, never the text of the Approved write), `refs/apply.md` (reword the two "Departure from REQ 7.8" bullets with no citation of a file the install lacks), `refs/cards.md` (shared worker loop under a wave-neutral heading, one pointer to the prompt template, the overwrite sentence near line 19 reworded to what the install hash really covers) and the three pointers in `themes.md`, `links.md`, `review.md`.
6. Command file: add `## Options` (one row per flag, `Flag | Takes | Default | Meaning | Needs or refuses`) and `## Examples` (built forms only, placeholders, no real names); no Required Input; no `--wave` or `--unattended` text anywhere in it. Boundaries stay word for word equal to the skill's Will Do and Will Not Do.
7. `docs/user-guide/commands.md`: the `/sc:iteration-plan` section gains Options and Examples in the form of the `/sc:issue` and `/sc:closeout` sections.
8. The two static test files, `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py`: remove every size constant, assert and negative; read the file table and the error table from `SKILL.md` (grouped paths allowed; duplicate and malformed rows rejected); add the checks of revised-design section 4.3 (selection rules, map ids, assign slugs, split rules, no unshipped citation, loop pointers, terms defined, copied values, Options, Examples), each with a failing paired negative made by breaking one thing in a copy. Keep the nine names and the helper `_section(text, start, end)` that the ClickUp skill's tests import from `tests/skills/test_iteration_plan_protocol.py` importable with the same meaning.
9. Run `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py`: they scan every new line of prose. Fix the text, never the check.
10. Design: patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and the shipped copy `docs/designs/sc-iteration-plan.md` in place (never re-copy; a re-copy puts scrubbed values back), and the other design copies the repo holds: replace D13 with the row of revised-design 1.1, add DV14 (no size limit) and DV15 (tables from the code, differences recorded in the design), replace the size rows of revised-design 1.3.

## Rules specific to this increment

- No replacement number anywhere: a count may appear only as a measured fact, never as a limit.
- Do not edit the finished I-2 plan package under `.dev/tasks/done/`.
- The skill's behaviour, waves, waits, worker confinement, review loop, approval and write safety, the 37 error codes, the data files and the templates stay as built. If a table written from the code disagrees with the design, record the difference in the design as DV15 and change neither code nor design silently. Do not change Python code.
- Never run a live GitHub or ClickUp write.
- Stub-first files, plain English, no em dashes, `uv run` only, ruff at the repo's pinned version, never stage `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`), stage `.dev/tasks`.
- Verification at the end: the two static test files, `tests/skills/test_iteration_plan_return_contract.py`, everything under `tests/skills/iteration_plan/`, `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, the ClickUp skill's tests that import from the protocol test file, `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run ruff check src/ tests/` and `uv run ruff format --check src/ tests/`.
- Result file: `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2b.md` (exists as a stub).

## Revision 1

- Replaces package: TASK-WF-buildI2BRequest-20261215-030114 (archived under .dev/tasks/archive/TASK-WF-buildI2BRequest-20261215-030114/)
- Review report: .dev/tasks/archive/TASK-WF-buildI2BRequest-20261215-030114/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
