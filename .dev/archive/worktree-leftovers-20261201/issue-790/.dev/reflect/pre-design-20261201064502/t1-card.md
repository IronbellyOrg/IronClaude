# Tier 1 reflection card (UC-1, pre-execution)

Spec: `.dev/tasks/to-do/TASK-WF-design-20261201-063935/source.md` (design for issue 790, 255 lines). Tasklist: `.dev/tasks/to-do/TASK-WF-design-20261201-063935/TASK-WF-design-20261201-063935.md` (11 tasks, 4 phases). Run state: `index_state=fresh checked_at=2026-12-01T06:40:50Z`.

## Root-cause and deviation section

Method: I read the tasklist against the spec and opened every file:line the tasks cite. Items a text grep or a file read confirmed are marked Grounded; anything else is `[INFERRED]`.

Confirmed correct (Grounded):
- Task 2 insertion point: the template's `common` block has the "Only the coordinator writes to an issue" paragraph at `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:22` and "At the start of every stage" at line 24.
- Task 3 range: the `submit` block opening paragraph is line 37 and its four steps are lines 39-42; step 1 is line 39.
- Task 4 keys: `tests/skills/test_worker_contract.py:3473-3480` (commit key), `:3489-3496` (push key), `WRITE_VERB_RE` at `:2211`, the two tests at `:3639` and `:3643`.
- Task 5: `src/superclaude/skills/sc-issue-protocol/SKILL.md:92` is the Wave 8 line and holds the sentence "The agent, not this skill, runs the steps."
- Task 6: `launch_scene` (`tests/skills/test_issue_orca_worktree.py:1345`), `run_launch` (`:1383`), `run_prompt` (`:2487`) and the kept-prompt test (`:2494`) exist.
- Task 8 and 9: `render_prompt` (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:853`), `cmd_prompt` (`:892`), `issue_number` (`:1973`), prompt subparser (`:2007-2016`).

Defects found (each is a plan text that an executor's per-task check would read literally):

- F1, Task 1 acceptance. It says tests T2, T3, T4, T5, T6, T7 and T17 "fail because the sentence or line is absent". Two of them cannot fail before the change. T3 (`no_issue_line_without_submit`) asserts a sentence is absent without `--submit`, which is already true (`source.md:178`). T7 (`result_block_still_three_lines`) asserts the result block holds `outcome`, `artifacts`, `pull_request` only, which is already true (`launch-prompt.md:69-77`, `source.md:182`). Consequence: a literal check of Task 1 fails, or the executor bends T3 or T7 to fail on purpose.
- F2, Task 3 acceptance. It says "The only failures left in `tests/skills/` are the two write-verb classification tests". After Task 3 the skill sentence of Task 5 is still missing, so T17 in `tests/skills/test_launch_prompt_handoff.py` still fails (Task 5 comes after Task 4). Consequence: the same literal-check failure.
- F3, Task 1 against Task 10. Task 1 requires "zero failures" in the five baseline files; Task 10 requires "no test that passed in `./artifacts/t1-baseline.log` fails", which allows a baseline with failures. If any baseline test already fails for an unrelated reason, Task 1 can never pass.

Risks (not defects):
- R1, Task 10 runs `make sync-dev`, whose recipe writes into the `.claude/` mirror folders including `.claude/hooks` (`Makefile:109-115`). This session runs under a launch-level guard that blocks commands touching Claude Code settings or hooks; whether the guard sees the recipe's own writes is UNVERIFIED. The plan has no fallback if the step is blocked.
- R2, Tasks 6 to 8 leave deliberately failing tests until Task 9 lands; the acceptance criteria say so, but an executor that runs the whole suite per task will see red.
- R3, the `[INFERRED]` dependence of Task 10's grep on `src/superclaude` hits: the plan says "none is expected" without a count.

## Coverage and acceptance section

Deterministic map (`artifacts/coverage-matrix.md`): parsed rows 0 (the spec uses `D1`, `E1`, `T1`, `B1` and `C-1` labels, none of which `ID_REGEX` matches), inferred rows 48, union coverage 0.75, `S_dev_density` 0.25, `coverage_degraded: parsed-sparse`.

Manual reading of the 12 rows the matcher left unmapped: all 12 are covered, the matcher missed them because the quote's words are spread over tasks. D5 (golden tests): Tasks 1, 6. C-1 (rename and block list): Task 7. C-2 (loader pattern): Task 1. C-3 (T14 location): Task 6. C-4 (test names): Tasks 1 and 6. T2: Tasks 1, 3. T7: Task 1. T9, T12: Task 6. B3: Tasks 2, 3, 5. B4: Task 4. B5: Tasks 6 to 9. Effective coverage after reading: 48 of 48.

Not in the plan on purpose (the spec defers them): the closeout audit, the `worker_done` gate field, the level-none brief change, filing the audit issue (ruling R4, coordinator's job).

Acceptance check of the plan itself: every task has `Acceptance criteria:` with observable bullets; dependency lines name lower task numbers; the gate (schema, contiguous numbers, no checkbox or numbered lines) passed.

## Recommendation

Fix F1, F2 and F3 in the acceptance wording before execution (name which new tests fail at each step, and let Task 1 record the baseline as it is). Add a one-line fallback to Task 10 for a blocked `make sync-dev`. Nothing else blocks execution.

Self-reported confidence: 0.82.
