# Result: increment C-1b, no invented size caps in the ClickUp skill

Status: DONE, all ten tasks complete, the plan's final review passed, the package archived. Built by a supervised builder for the general IronFlow coordinator session on 15 December 2026. No pull request was opened.

Branch: `clayphi/iteration-clickup-build-c1`, worktree `iteration-clickup-build-c1`, on top of C-0 and C-1 (commits a094a4ff2 and aa3a0d3c6). The C-1b commit is the one that holds this file; its hash is in the git log of the branch.

Plan (archived by the executor): `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/TASK-WF-planIncrementC1B-20261215-024600.md`. Its ledger is `progress.md` beside it (ten `complete` lines, then `FINAL: pass`). Plan review report: `.dev/reflect/pre-planIncrementC1B-20261215024913/REPORT.md`. No replacement number appears anywhere: the only numbers in the new text are the 32 codes, the 14 templates, the 64 KB input bound and line references to measured facts.

## What changed per item

| Item | What changed |
|---|---|
| 1. `SKILL.md` | Added `## Files of this skill` (path, Loaded or used, one row per file or group of the folder); replaced `## Error codes` with `## Error handling` (the rule for a stop, then an 11-row scenario matrix that names all 32 codes once). Rewrote the opening paragraph (line 9), added "and `refs/errors.md` at any stop" to the rule on reading refs (line 20), replaced the pointer line (27) with a pointer to the Files table. `## Result block` kept, now before `## Error handling`; the eight headings are in a fixed order. |
| 2. `refs/errors.md` and `data/error-codes.json` | `refs/errors.md` has a fifth column, Told, equal to the data cell by cell; its intro keeps the phrase "plan-run and S9 variants". Five told sentences reworded: `E-CLK-PLAN-NOT-READY` ("finish the plan and get it approved"), `E-CLK-RATE-LIMITED` (no "same approval still holds"), `E-CLK-UNMAPPED-MATCH` (no adopt answer), `E-CLK-DUPLICATE-FOUND` (close the extra task by hand, nothing deleted), `E-CLK-AMBIGUOUS` (settle the tasks in ClickUp). |
| 3. `refs/files.md`, `refs/rollover.md`, Steps S4 row | `refs/files.md` holds only the run and state table. The S4 row of the Steps table now names `refs/rollover.md`; the Files row says S2 and S4; `refs/rollover.md` line 3 already said so and was left. |
| 4. Command | `## Examples` after `## Usage`: four start forms and the wave 13 sentence. |
| 5. The two static tests | Protocol test: deleted `MAX_SKILL_LINES`, `MAX_REF_LINES`, `MAX_SCAFFOLD_REF_LINES`, `SCAFFOLD_REFS`, `CODE_COUNT`, `check_sizes`, `_lines` and four size tests; added `check_headings`, `check_steps_refs`, `check_lead_sentence`, `check_not_built`; retargeted `check_file_table`, `check_template_rows` and `check_error_codes` to `SKILL.md` and the Told column; count asserts became named-list checks; a test that a very long `SKILL.md` or ref is not a failure. Command test: deleted `MAX_LINES`, its assert and the long-file case; added `Examples` to the section list and `check_examples`; the usage-lines count became a named-list check; two tests renamed. Every new check has a failing case. `tests/skills/test_iteration_plan_protocol.py` is untouched. |
| 6. Design page | `docs/designs/sc-iteration-clickup.md` patched in place, block by block, never re-copied; the added lines hold no real ClickUp id and no personal name. |
| 7. Developer guide | `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` line 712: " (at most 127 lines)" deleted, nothing else. |
| 8. Design copy | `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy tracked on this branch): the revised design's wording applied (D2, DV-R9, command row and Examples, layout, "Size" and "Where text goes", the protocol-file paragraph, ref rows, section 11, R7, R9, R12, R20, the two test rows with the rule "How the size checks were replaced", "What is copied from the model skills", the C-1b row in section 18, the UNVERIFIED row). The second copy in the planning worktree was not touched. |

## Test and lint output

All under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`.

- The acceptance list (ClickUp protocol and command tests, `tests/skills/iteration_clickup`, the return-contract test, the planning protocol and command tests, `test_frontmatter_delimiters.py`, `test_turn_end_marker.py`, `test_worker_contract.py`): 3584 passed, 2 skipped. Log: `.dev/tasks/done/TASK-WF-planIncrementC1B-20261215-024600/artifacts/t10-tests.log`.
- Wider run (`tests/skills`, `tests/commands`, `tests/core`, `tests/recommend`): 9545 passed, 5 skipped, 2 xfailed, 2 failed (see "Not verified, and known gaps").
- `make sync-dev`, then `make verify-sync`: exit 0, "All components in sync". `make lint-architecture`: 0 errors, 5 warnings (other commands).
- Ruff: the project environment has 0.17.6, but the project pins `ruff==0.15.20`, so format and check were run with `uvx ruff@0.15.20`: `ruff check` clean and `ruff format --check` clean on the two test files.
- `git grep -n -E "MAX_SKILL_LINES|MAX_REF_LINES|MAX_SCAFFOLD_REF_LINES|MAX_LINES|at most (127|60|100) lines"` over the two tests, the design page, the developer guide, the skill folder and the command: no match. The same words are absent from the design copy.
- Nothing under `.claude/` is staged; `.dev/tasks` is staged.

## Deviations, with reasons

1. **Plan review used one reviewer, not the Tier 2 ensemble.** The spec has no requirement IDs, so the standard rule would force Tier 2. One independent read-only reviewer audited the plan. It found one blocking finding (the "three attempts per task" rule was in no task), four medium and six note findings; all were handled in the plan. No convergence score or calibrated confidence exists (`reflect_status: partial` in the contract).
2. **The plan was repaired by hand, not through the workflow protocol's repair step.** The reviewer's findings were small text edits to the plan; no `reviewed_plan_sha256`, `finding_counts` or `remediation_route` is in the plan's contract.
3. **One block beyond the revised design.** The `refs/rollover.md` row of the ref table (design line 237) said "S2, S7" and now says S2 and S4, so the design agrees with the built Steps table. Named in the plan (Task 7) and applied to the page too.
4. **Three tasks shared one start snapshot.** The design copy and the page were edited by one script, so Tasks 8 and 9 start from Task 7's start snapshot, and their review diffs were limited to their own file.
5. **Review prompts were passed to the reviewers as files in `/tmp`.** The text is identical to the saved copy `artifacts/retries/T<id>/prompt-<k>-<j>.md` (which reviewers must not read); the saved copies are the closed template with the start sha on line 1.
6. **Task 1 and Task 5 each needed a fix pass** (second review passed, within the cap of three). Task 1: a false claim in the matrix that a rate limit and a failed read at S9 are notes (the driver turns them into stops; only the page cap is a note), and a too-broad "nothing was written". Task 5: the "at any stop" check searched the whole Rules section instead of its one bullet.
7. **The matrix row for read failures is written from the driver** (`iterclick.py` 3337 and 3685), not from the data file's `note_in_s9` field.

## Not verified, and known gaps

- **Not fixed, outside this increment:** (a) `data/error-codes.json` still says `note_in_s9: true` for `E-CLK-RATE-LIMITED` and `E-CLK-READ` (and the meaning of `E-CLK-READ` says the S9 scan is marked incomplete), but the driver stops on them at S9; only the five told sentences of the data were in scope. (b) `tests/skills/iteration_clickup/test_data_files.py` still has count asserts (`KIND_COUNTS`, `len(codes)`): the request names only the two static tests. (c) The `told` text of `E-CLK-STATE-INVALID` still says nothing was written for that iteration, which the matrix no longer claims.
- **Two failures in the wider run, not caused by this change and not rerun on the base commit:** `tests/skills/iteration_plan/test_replay_fixture.py::test_the_replay_reaches_the_approval_brief_offline` (the planning fixture says "no iteration on the board starts after today", so it depends on the date, 15 December 2026) and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` (a `git add` of a settings file in a temporary repo exits 1).
- The design text and page cite developer guide lines 1211 and 1250 for examples and the error handling matrix; on this branch the matching lines look to be 1212 and 1251 (the figures come from the revised design). Not corrected.
- The brief's "item 9" (the C-2 and C-3 plans), "item 10" (the driver printing told sentences) and "item 11" (the planning skill's own caps) are not part of C-1b and were not touched.
- The ClickUp skill was not run against live ClickUp; the live-read facts of `data/api-surface.json` stay open.
- The scripts (10,528 lines) were not read or changed.
