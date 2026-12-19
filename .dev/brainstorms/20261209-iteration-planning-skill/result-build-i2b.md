# Result of the I-2b build run: iteration planning skill, size caps withdrawn and skill aligned to the SC skills

Status: built and verified as stated below; the archive FINAL passed on its third attempt and the package is archived under `.dev/tasks/done/`. The changes are committed on the branch and pushed to `origin`. No pull request was opened.

## Where it is

- Branch: `clayphi/iteration-plan-build-i2` (starts from head `a3be2d496`). No pull request.
- Plan that was run: `.dev/tasks/done/TASK-WF-buildI2BRequest-20261215-031052/TASK-WF-buildI2BRequest-20261215-031052.md` (18 tasks, 6 phases; request in `.dev/brainstorms/20261209-iteration-planning-skill/build-i2b-request.md`). A first plan, `.dev/tasks/archive/TASK-WF-buildI2BRequest-20261215-030114/`, failed its review with three blocking findings and was replaced by this one through the surgical repair route of `/sc:workflow`. The finished I-2 package under `.dev/tasks/done/` was not touched.
- Every task has a `compliant` line in `.dev/tasks/done/TASK-WF-buildI2BRequest-20261215-031052/progress.md`, each after a review by a fresh `reflect-reviewer` agent against the task's acceptance criteria. Eight tasks (5, 6, 7, 9, 11, 12, 13, 14) and Task 15 needed one fix cycle; none needed a third attempt.
- Review records, probes, notes and test logs are under `.dev/tasks/done/TASK-WF-buildI2BRequest-20261215-031052/artifacts/` (`retries/T<n>/`, `t<n>-test.log`).

## What changed per item (audit section 4, items 1 to 10, numbered as in the brief)

1. **`SKILL.md` structure.** It now opens with a purpose paragraph (including the two cases where the skill writes over a value that was already set), `## Inputs` (a table of the command forms and a Term table), the spawn call form and the retry rule under `## Rules`, `## Files of this skill` (a table of every path the skill ships and when it is loaded), `## Return contract` and `## Error handling` (a table of all 37 codes with wave, when, effect and exit, generated from `data/error-codes.json`). `SKILL.md` is 184 lines: a measured fact, not a limit.
2. **Term table.** `<run dir>` is an absolute path with `~` expanded (the worker guard refuses a path that starts with `~`); `<run-id>` is the run folder name, printed as `run=`; `--session <id>` falls back to `ITERPLAN_SESSION`, then to the word `session`.
3. **Two refs removed.** `refs/files.md` and `refs/errors.md` are deleted (their content moved into `SKILL.md`) and so are their two stale copies under `.claude/` (never staged). 16 refs remain. `make verify-sync` passes.
4. **Rule tables written from the code.** `refs/select.md` holds the 16 selection rules as a table. `refs/map.md` holds the 26 map checks as a table, a lane-order bullet and a write-intents bullet. MAP-21 reads as the code does (durations only).
5. **Ref corrections.**
   - `refs/assign.md` is rewritten: candidate owners, the light profile and its exceptions, the seven assign rules and the split-story rules, each as a table whose ids equal `assign_rules` and `split_rules` in the code.
   - `refs/dependencies.md` gets the kind table with its columns for the cycle check and for lanes, the five places hard edges come from, and corrected wave 5 and wave 7 sentences (evidence in `artifacts/t8-notes.md`).
   - `refs/approve.md` gets `## The write plan` (row kinds, which pieces a story gets, the Pipeline and Status mappings, the conditions that keep a story out), without the text of the Approved write.
   - `refs/apply.md` loses two requirement citations.
   - `refs/cards.md` is rewritten around `## The worker loop`; `themes.md`, `links.md` and `review.md` point to it.
6. **Command.** `src/superclaude/commands/iteration-plan.md` has `## Options` (seven flags with Takes, Default, Meaning, Needs or refuses) and `## Examples` (seven built forms); the prose flag line moved into the table. Nine sections in the order Triggers, Usage, Options, Examples, Outputs, Boundaries, Activation, STOP rules, Related Commands. The Will and Will Not bullets are unchanged.
7. **User guide.** The `/sc:iteration-plan` section of `docs/user-guide/commands.md` has an Options table and an Examples block with the same flags, meanings and forms as the command, in the form of the `/sc:issue` and `/sc:closeout` sections.
8. **Tests.** Both static test files lost every size constant, assert and negative.
   - `tests/skills/test_iteration_plan_protocol.py` reads the file table and the error table from `SKILL.md`, checks that `files.md` and `errors.md` are gone, and has new checks, each with a failing case: `check_select_rules`, `check_map_table`, `check_assign_rules`, `check_split_rules`, `check_no_unshipped_citation`, `check_loop_pointers`, `check_terms_defined`, `check_copied_values` (Pipeline levels, Status words and route words of the data), and the id comparison both ways.
   - `tests/commands/test_iteration_plan_command.py` has the nine sections, `check_options` and `check_examples` with 16 paired negatives.
   - The eight names the ClickUp skill's tests import (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) are unchanged and import.
9. **Design.** `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` were patched in place with the same edits (never re-copied): a new D13 row (the driver clause kept word for word), DV14 (no size limit) and DV15 (reference tables are written from the code), the matching departures-table rows, and the size text removed from the command and skill rows, the layout, sections 4 and 12, R7, R9, R12, R20, the model rows, section 14, question 12 and the risk row. "18 refs" became "16 refs". `result.md` lost the "127 lines at most, 60 lines at most" clause. The full diff of the two design files is `artifacts/t2-design-diff.txt`.
10. **Other tests.** `tests/skills/test_worker_contract.py` and `tests/skills/test_turn_end_marker.py` pass (in the full set below).

## Test and lint output

- `make sync-dev`, `make verify-sync` ("All components in sync") and `make lint-architecture` (0 errors, 5 warnings) pass: `artifacts/t18-sync.log`.
- `ruff check src/ tests/` and `ruff format --check src/ tests/` pass at the pinned version 0.15.20 (1335 files formatted): `artifacts/t18-lint.log`.
- The whole set passes, 2619 passed and 2 skipped in 249 seconds, with no failure: `artifacts/t18-full.log`. It holds the protocol test, the command test, the return-contract test, the worker-contract test, the turn-end test, `tests/skills/iteration_plan`, `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py` and `tests/cli/test_install_hooks.py`. Because nothing failed, there are no base-commit comparisons to record in `artifacts/t18-notes.md`.
- The tests that read the user guide pass: 43 passed and 1 skipped for `-k "user_guide or commands_md"`, and 161 passed and 1 skipped for `tests/docs` plus two other files (`artifacts/t17-test.log`).
- The final search for size-limit text in the skill folder, the command, the two test files, the user guide section and the two design files finds no limit on the length of a file. The hits are the product's own limits (the three-round review cap, the `E-ITER-THEME-TOO-LARGE` data limit, the slice and batch sizes of the links and approval refs and of the design) and DV14 itself, which names the voided limits. `git diff --cached --name-only` lists no path under `.claude/`.

## Deviations, with reasons

- **Review method.** Each task was reviewed by one fresh `reflect-reviewer` agent with the closed template of `refs/qa.md`, with slots holding file paths (brief, constraints, diff) instead of inline text. Reason: the prompts are large and are saved as files under `artifacts/retries/T<n>/`. The template wording is unchanged.
- **Plan review.** The first plan review was the shortened form (one fresh reviewer, no calibration or debate). It found three blockers (F1 to F3), repaired on the surgical route. The re-review passed. Medium findings F4 (Tasks 5 and 6 should depend on Task 2) and F5 (the design of the copied-values check) were not repaired, by the protocol's rule that only blockers are.
- **Task 18 ledger order.** I appended Task 18's `compliant` line before its fresh review, then ran the review on the saved tree (no blocking finding). Its line therefore carries no `notes@` token; the two minors are in `artifacts/retries/T18/notes.md`.
- **Archive FINAL attempts.** The first FINAL reviewer ran out of turns and wrote no verdict. The second returned `issues` with two blocking findings, both confirmed and fixed (`artifacts/final-repair-1.md`): `design-spec.md` lacked the I-2 sentence that the shipped design copy already had (a difference older than this plan), and row 6 of the selection table in `refs/select.md` said "not on the board" where the code also covers a board row with an empty Iteration. After the fixes the protocol, command and `tests/skills/iteration_plan` tests pass again (1245 passed, 2 skipped), `make verify-sync` and ruff at 0.15.20 pass, and the third FINAL attempt, on the new state, returned `pass` (the test run after the repairs is `artifacts/t18-repair-test.log`). The package was then moved to `.dev/tasks/done/` by the archive helper.
- **Task 5 review record.** Its first review file records `tree=none`, because the reviewed tree was not snapshotted before the fix. The review script pins the tree for every later task.
- **Task 7 start.** I wrote `refs/assign.md` before taking its start snapshot. The start tree was rebuilt from the committed blob of that file, so the snapshot excludes the early edit.
- **Garbled prompt phrase.** The first-review prompt of Task 14 and the re-review prompt of Task 12 each hold one garbled path phrase next to the correct path. The reviewers used the correct path.
- **Minors.** Reviewer minors are recorded in `artifacts/retries/T<n>/notes.md` and were not edited, except that the Task 14 fix also added a negative for F1.2.
- **DV15 differences between requirements and code.** Where a table written from the code disagreed with the requirements, the code was kept and the difference is recorded in DV15: selection rules 4, 7, 9, 10 and 13, map checks 12, 25 and 26, and the lane order (no script copies the live Priority field into the card's `priority-proposal`).
- **Ruff.** The default environment holds ruff 0.17.6, whose format check also reformats six markdown files this plan did not change. The pinned 0.15.20 was run with `uv run --with` and passes.
- **Eight names, not nine.** The brief says the ClickUp tests import nine names; only eight exist in the read-only ClickUp worktree.

## Not verified, not built

- The ClickUp skill's own tests were not run (that worktree is read-only and not part of this checkout). Only an import check of the eight names was done.
- No live GitHub or ClickUp write was run. The opt-in live write smoke test stays skipped.
- `make lint-architecture` prints 5 warnings. I did not compare them with the base commit.
- Reviewer minors listed in the notes files stay open (for example Task 5 F1.2 and F1.3, Task 6 F1.2 to F1.4, Task 7 F1.2 to F1.4, Task 8 F1.1 to F1.3, Task 9 F1.3, Task 13 F1.2 and F1.3).
- Waves 8 and 12 and the refresh are not built, as before.

## Open items for the design owner

- `E-ITER-USAGE` is printed by the driver on every usage error and is in no table and not in `data/error-codes.json`. The table was moved unchanged.
- `E-ITER-ROUTE-MISSING` is in the table and the data, and `refs/map.md` lists it among the stops, but no script raises it.
- How a run started with a team file whose `run_root` differs from the default is found from its run id on `--resume` and `--status` (F3): no rule is stated. The Term table, the command and the user guide say so plainly.
- Which side was intended where the requirements file and the code differ (selection rules 4, 7, 9, 10 and 13, map checks 12, 25 and 26, and the lane order). The code was kept and DV15 records each difference; the owner decides whether the code or the requirement changes.
- Where the alignment commits land: this branch, before any I-2 pull request exists. PR 1326 (I-1) is a separate branch and was not touched.
