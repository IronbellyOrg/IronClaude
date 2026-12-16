---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-fixRound1Source-20261216-222839
version: "1"
priority: High
created_date: "2026-12-16"
---

# Fix round 1 of the planning skill strip

Source: ./source.md
Goal: the two Blocking findings of the independent check (B-1, B-2) are fixed, the sentences the strip dropped and the session needs are back (M-1 to M-6, M-9), the skill, command, refs and tests are stripped one step further (M-7, M-8, N-1 to N-3), the fresh readers find no Blocking item, and the result file holds the fix round 1 section with the checks, then the branch is pushed.

## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file except the one clause of Task 5, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass.
- Delete, do not move. Add no new file, section or rule; the only additions are the one-clause sentences that Tasks 1 to 8 name.
- Add no size number as a limit anywhere, in prose or in a test. No em dash and no en dash in anything written; plain English.
- The removal list in `./source.md` (X1 to X23) is the scope of each task below; the same list was written into section 10.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any cut.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.

## Phase 1: Entry files, design page and data

## Task 1: Fix and strip SKILL.md

Edit `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` as `./source.md` removals X1 to X5 and items B-2, M-1, M-3 and M-4 say. Inputs: add to the `--resume <run-id> --take-over` row, in the first-driver-call cell, that `worker --take-over` also abandons every worker still started and puts its stub back to what the driver wrote (one clause); delete the row `--resume <run-id> --refresh`. Rules: the bullet that starts "Run every step as" says a verb exits 0 when done, 1 when a check failed or a file is still waiting out its quiet time (`waiting`: call the verb again later) and 5 when it needs a person, and names the refs of waves 0, 4, 9, 10 and 11 as the ones that name the waits. Files of this skill: delete the sentence "A test compares this table with the folder in both directions." Waves: delete the rows for waves 8, 12 and R. Error handling: delete "; a test compares the two lists in both directions" and change the Behavior cells of `E-ITER-NOT-A-PERSON-SESSION` ("The command stops and prints no block"), `E-ITER-ROUTE-MISSING` ("Not a stop; fix the input and rerun"), `E-ITER-HAND-EDIT` and `E-ITER-HAND-EDIT-UNVERIFIED` ("Stop") to what `data/error-codes.json` says for each code. Will Not Do: the last bullet reads "Run as a worker, or work on another session's run without `--take-over` (`--status` alone needs no run lock)." Keep the frontmatter, the headings `## Inputs`, `## Rules`, `## Files of this skill`, `## Waves`, `## Return contract`, `## Error handling`, `## Will Do` and `## Will Not Do`, and both command paths.

Acceptance criteria:
- `SKILL.md` has no sentence that mentions a test, no row whose Ref cell says "not built in this version", no "no driver code raises it" or "No code raises it in this version" text, and no `--refresh` row.
- The take-over row of the Inputs table and the command Options cell of Task 2 carry the same clause about abandoning the started workers, and it agrees with `abandon_started` at `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:599` (called only from `_worker`, `scripts/iterplan.py:837`).
- The exit legend names exit 1 for a failed check or `waiting`, which agrees with `check cards`, `check buckets` and `check links` at `scripts/iterplan.py:1083`, `:1196` and `:1405`; the waits clause names wave 11, which agrees with `apply --approved` calling `review.refuse_while_blocking` at `scripts/lib/apply.py:85`.
- Every code of `data/error-codes.json` is still a row of the error table and every `E-ITER-` token in the file is a code of that data file (the codes-both-ways check that Task 9 keeps passes).
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:1

## Task 2: Fix and strip the command file

Depends on: Task 1

Edit `src/superclaude/commands/iteration-plan.md` as `./source.md` removals X6 and X7 and items B-2, M-4 and M-5 say. Delete the paragraph that starts "This version builds waves 0 to 7". Options: delete the fifth column "Needs or refuses" so the table has the columns Flag, Takes, Default, Meaning; the `--take-over` meaning says it moves the run lock of an unfinished run to this session and abandons every worker still started, putting its stub back to what the driver wrote; the `--amend-config` meaning says it takes in an edited team file and that a change to a key the run cannot take in is refused; the `--refresh` meaning stays "not built in this version"; the other cells stay one plain sentence. Boundaries: Will and Will Not bullets identical to the Will Do and Will Not Do bullets of `SKILL.md` from Task 1, including the `--status` carve-out. Keep the frontmatter, Triggers, Usage, Examples, Outputs, Activation, the STOP rules after Activation and Related Commands.

Acceptance criteria:
- The Options table has four columns, its flags equal the Usage flags in both directions, each flag has a default and a meaning, and no cell says "start form only", "needs `--resume`" or "refused with" (those rules are in the STOP rules section).
- The Boundaries bullets equal the `SKILL.md` Will Do and Will Not Do bullets.
- `make lint-architecture` prints no error or warning for `iteration-plan.md`.
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:1

## Task 3: Fix and strip the user guide section

Depends on: Task 2

Edit only the section `### /sc:iteration-plan - Plan the Next Iteration` of `docs/user-guide/commands.md` (about lines 463 to 511) as `./source.md` item B-2, item M-5 and removal X6 say: the `--take-over` row of the Options table says it moves the run lock of an unfinished run to this session and abandons every worker still started, putting its stub back to what the driver wrote; the `--amend-config` row says a change to a key the run cannot take in is refused; the sentence of "What it does" that says waves 8 and 12 and the refresh are not built and that ClickUp is not called is deleted. Leave the Status paragraph, the Syntax and Examples blocks and the approval-line grammar as they are.

Acceptance criteria:
- The section's Options rows equal the command's flags and its `--take-over` and `--amend-config` cells say the same as the command's.
- `git diff` of `docs/user-guide/commands.md` shows changes only inside this section.
- The section holds no wide dash and no build-state sentence about waves 8 and 12.

## Task 4: Delete the two false design page statements

Edit `docs/designs/sc-iteration-plan.md` as `./source.md` item B-1 and removal X20 say: at line 146 delete the clause "and the wave table of `SKILL.md` is compared with `data/vocabulary.json`" and end the sentence cleanly after "read by the scripts."; in decision D13 at line 43 delete the words "the waits," from the list of what `SKILL.md` holds. Change nothing else in the file (the other false statements are listed in the result file by Task 11, not edited).

Acceptance criteria:
- `grep` of the design page finds no sentence that says the wave table is compared with `data/vocabulary.json` and no "the waits," in D13.
- `git diff` of the design page shows exactly two changed lines.

## Task 5: Drop the stale pointer from the data

Edit `src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json` as `./source.md` item M-6 and removal X21 say: in the `when` text of `E-ITER-WRITE-DRIFT` delete the clause "`refs/apply.md` also lists the drift cases of a repeat run and of a watcher piece after this run approved its story;" and keep the rest of the text and the JSON valid.

Acceptance criteria:
- The file is valid JSON, still has 38 codes, and its `wave`, `effect` and `exit` fields are unchanged (`git diff` shows one changed line).
- `scripts/lib/closeout.py` (which reads `exit` and the waits) and the tests of `tests/skills/iteration_plan/` pass unchanged.

## Phase 2: Refs

## Task 6: Fix and strip the refs of waves 0 to 4

Depends on: Task 1

Edit `refs/intake.md`, `refs/snapshot.md`, `refs/cards.md`, `refs/themes.md` and `refs/links.md` in `src/superclaude/skills/sc-iteration-plan-protocol/` as `./source.md` removals X8 to X12 and items B-2 and M-1 say. Each ref keeps the verbs the session calls in order, the repairs, the waits and what it tells the person; it loses the files a verb writes, what a verb refuses until, the run root default, "the wave has ended when", the failed-check receipt sentence, the stops pointers and the build-state sentences. `refs/cards.md` step 1 says what `prepare` makes (batches with a stub and a prompt for each, and registered workers) and step 3 keeps that a file still inside its quiet time exits 1 with `waiting` (call it again); its repair paragraph says `worker --take-over` also abandons every worker still started and puts its stub back to what the driver wrote, and starts nothing. `refs/themes.md` step 2 and `refs/links.md` step 3 say the same waiting sentence. The intake ref still tells the person the result-line fields and how to answer the branch-role wait.

Acceptance criteria:
- None of the five refs says which file a verb writes, what a verb refuses until, the default run root, "is not built in this version", or "The stops of this wave".
- `refs/cards.md`, `refs/themes.md` and `refs/links.md` each say that `check cards`, `check buckets` and `check links` exit 1 with `waiting` inside the quiet time, which agrees with `scripts/iterplan.py:1083`, `:1196` and `:1405`.
- `refs/cards.md` still holds the section heading `## The worker loop`, which `refs/themes.md`, `refs/links.md` and `refs/review.md` point to.
- No wide dash and no `src/superclaude/` path in the five refs.

## Task 7: Strip the refs of waves 5 to 7 and the review loop

Depends on: Task 6

Edit `refs/select.md`, `refs/assign.md`, `refs/map.md` and `refs/review.md` in `src/superclaude/skills/sc-iteration-plan-protocol/` as `./source.md` removals X13 to X16 say. `select.md`, `assign.md` and `map.md` keep the verb, the rulings that change the result, the `E-ITER-NO-OWNER` repair in `assign.md` and the "never edit `plan/map.json` or `PLAN.md`" rule in `map.md`; they lose the refusal conditions, the files written, the rule-module pointers and the sentence about the approver's quoted words. `review.md` keeps the five steps of a round, the fixmap of round 2, the replacement reviewer, what to do after a verdict that is not PASS and the whole cap wait paragraph; it loses the two intro sentences about the engine and the cap, the list of what `prepare qa` writes (except the fixmap), the stall counting sentence of step 3, the exit numbers of the verdict (the words PASS, REVISE and ESCALATE stay) and the sentence about which row categories must be resolved.

Acceptance criteria:
- None of the four refs says what a verb refuses until, which file it writes (except the fixmap in `review.md`) or which script module holds a rule.
- `refs/review.md` still names `superclaude review ledger verdict`, `revise` and `defer`, and its cap wait paragraph still says a strict row is fixed, never accepted, which agrees with `review.refuse_while_blocking` in `scripts/lib/review.py`.
- No wide dash and no `src/superclaude/` path in the four refs.

## Task 8: Fix and strip the refs of waves 10, 11 and 13

Depends on: Task 7

Edit `refs/approve.md`, `refs/apply.md` and `refs/return-contract.md` in `src/superclaude/skills/sc-iteration-plan-protocol/` as `./source.md` removals X17 to X19 and items M-2 and M-3 say. `approve.md` step 1 keeps "rebuild from the wave the drift touches" and loses the refusal, the exit and the receipt sentences; step 2 says what the session needs (the write plan is planned from the newest live read and a set value the release may not write over is left alone and listed in the brief); step 4 keeps "a built brief is the approval wait" with its exit 5 and `DECISION NEEDED:` line; the approval line paragraph keeps the form and the channel rule and loses the refusal and plan-review-state sentences. `apply.md` loses the long write-rule sentences of its first paragraph and the dropped-kind sentence, shortens the dry run and `ready-check` steps, and step 3 gains one clause that `apply --approved` raises the review cap wait (`refs/review.md`) while a strict review row is unresolved. `return-contract.md` paragraph 1 says that a wait code also prints no block (and that `status --stop` of a wait code prints its `DECISION NEEDED:` line), drops the sentence about `E-ITER-RUN-LOCKED`, and paragraph 2 drops the files `--final` writes and the unbuilt-wave sentence; the `published` row drops "nothing in this version creates one".

Acceptance criteria:
- `refs/return-contract.md` says that a usage stop, `E-ITER-NOT-A-PERSON-SESSION` and a wait code print no block, which agrees with `closeout.WAIT_CODES` and `prints_block` at `scripts/lib/closeout.py:65-72` and with `_status` at `scripts/iterplan.py` (the `--stop` wait branch).
- `refs/apply.md` names the review cap wait in one clause, which agrees with `scripts/lib/apply.py:85`, and keeps the seven journal states and "Tell the person which rows did not end well".
- `refs/approve.md` still holds the approval line form, the `--channel chat|relay` rule, the `--at` ISO time sentence and the plan-code instruction for showing the brief.
- No wide dash and no `src/superclaude/` path in the three refs.

## Phase 3: Tests

## Task 9: Strip the protocol test to plain structure tests

Depends on: Task 8

Edit `tests/skills/test_iteration_plan_protocol.py` as `./source.md` removal X22 says. Delete every paired negative test (all `pytest.raises` tests after the `copy` fixture, with that fixture, the `agent_copy` fixture and the edit helpers only they use), `check_layout`, `BUILT_REFS`, `GONE_REFS` and the test of the four deleted ref names. Turn each remaining `check_*` function into one plain `test_*` function that reads the real skill folder (`SKILL_DIR`) and asserts directly, as `tests/skills/test_closeout_protocol.py` does; the tests that stay are: frontmatter, headings and command paths of `SKILL.md`; the file table against the folder in both directions; error codes in the skill table, the data and the reverse (codes only); the nine result keys in the template, `SKILL.md` and the return-contract ref; no source path, wide dash, Orca command or write verb; no name or literal of the deny list; the stub-first, prompt and build template checks; and the worker agent and guard checks. The constants and helpers the ClickUp skill imports (`DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`) stay at module level with the same behaviour. Read `tests/skills/test_closeout_protocol.py` and `tests/skills/test_issue_protocol.py` first for the shape.

Acceptance criteria:
- The file holds no `pytest.raises`, no `copy` or `agent_copy` fixture, no `check_*` function and no `BUILT_REFS` or `GONE_REFS`; `uv run python -c "from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES, LITERAL_PATTERNS, _files, _frontmatter, _rel, _section, _table_rows"` exits 0, which keeps the importers `tests/commands/test_iteration_plan_command.py` and the ClickUp skill's tests working.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py` passes against the files as changed by Tasks 1 to 8, and `uv run ruff check` and `uv run ruff format --check` on the file exit 0.
- The file adds no assertion on a line count or a byte size.

## Task 10: Strip the command test to plain structure tests

Depends on: Task 9

Edit `tests/commands/test_iteration_plan_command.py` as `./source.md` removal X23 says. Delete every paired negative test (the 12 `pytest.raises` tests, their parametrize tables, `_in_examples`, `_row`, `_header_row` and `_with_cell` if only they use them), turn the `check_*` functions into plain `test_*` functions that read the real command, change `OPTIONS_HEADER` to `["Flag", "Takes", "Default", "Meaning"]` for the four-column table of Task 2, and delete the test that compares the Boundaries bullets with the skill's text by equality if no exemplar command test has it (read `tests/commands/test_closeout_command.py` first); keep the frontmatter, section order, activation, usage flags, options flags with default and meaning, examples built-form, STOP rules after Activation, and no-name-no-literal checks. Keep the import of `DENY_BRANCHES` and `DENY_NAMES` from the protocol test.

Acceptance criteria:
- The file holds no `pytest.raises` and no `check_*` function, and `uv run pytest tests/commands/test_iteration_plan_command.py` passes against the command of Task 2.
- `uv run ruff check` and `uv run ruff format --check` on the file exit 0.
- The removal of the Boundaries equality test, or its keeping, is named in the result file by Task 12 with the exemplar test that decided it.

## Phase 4: Result file, readers and checks

## Task 11: Correct the template and list the design page statements in the result file

Depends on: Task 10

Edit `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` as `./source.md` item M-9 says: in section 1 correct the claims that the exemplars leave out exit codes per verb and any walk through a script step (closeout `refs/settle.md:18,28,30,157` states exit codes per script step and what each step prints), correct "17-row STOP table" to 18 rows, and say in the table row for refs that the exemplars do state exit codes and printed lines of their scripts where the session acts on them. Then fill section 10.4 with the false statements about what exists on disk that the independent check listed as N-6 (the "Design only: nothing is built" line at `:7`; the eight-module `lib/` list at `:133`; `witnesses/` at `:137` and `:581`; `test_handoffs.py` at `:872`; 26 templates at `:535-565`; `--refresh` and ClickUp-call rows at `:111` and `:169`; `qa` targets at `:437-438`; the "UNVERIFIED" open items at `:485`, `:571`, `:1192`, `:1196`; `chains.md` at `:821`; `worker --stub` at `:460`; `check cards` catching foreign edits at `:485`; stale line numbers at `:885` and `:1067`), saying that they are identical at the base commit and were left.

Acceptance criteria:
- Section 1 no longer says the exemplars leave out exit codes per verb or script step walk-throughs, and no longer says 17 rows for the implement STOP table.
- Section 10.4 lists each N-6 statement with its line and says it is left on purpose.
- The file holds no wide dash.

## Task 12: Run the checks and fill section 10.3

Depends on: Task 11, Task 5, Task 4, Task 3

Run, from the worktree, `make sync-dev` (first remove from the local gitignored `.claude/` copy any skill file that no longer exists in `src/superclaude/`, which `make sync-dev` never does), `make verify-sync`, `make lint-architecture`, `uv run ruff check` and `uv run ruff format --check` on the two test files, and `uv run pytest` on `tests/skills/iteration_plan`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, `tests/commands/test_iteration_plan_command.py`, `tests/hooks/test_iterplan_worker_guard.py` and `tests/docs`, with the output written to logs under `./artifacts/t12-*.log`. Fill section 10.3 of the result file: what was removed and why (each item X1 to X23 and what was done, including X7 and X23 decisions), the counts before and after (lines, bytes and table rows per changed file against base commit 1a85f4922, and the test function counts), the tests removed and why, and the test and lint output.

Acceptance criteria:
- Every command above exits 0, or each failure is named in section 10.3 with whether it also fails on base commit 1a85f4922.
- Section 10.3 lists X1 to X23 each with what was done, and the before and after counts for the files `SKILL.md`, the 12 refs, the command, the user guide section, the design page and the two test files.
- The import of the eight names exits 0 and is recorded in section 10.3.
- No placeholder is left in sections 10.3 and 10.4 once Task 13 is done.

## Task 13: Run the fresh readers and fix what holds

Depends on: Task 12

Start fresh readers at the same time, one per changed prose file (`SKILL.md`, each of the 12 refs, the command, the user guide section, and the design page lines 43 and 146), each told to report every sentence that states something the code or data decides and disagrees with it (no edit notes given), plus one fresh reader that compares the whole skill folder with the template of section 1 of the result file and reports everything that goes beyond it. Fix each finding that holds, repeat, stop when a round finds no Blocking item or after three rounds. Write each round's findings, whether each held and what was changed, and what is left, into section 10.3 of the result file, with the reader reports under `./artifacts/t13-round-<n>/`; after the last fix run the checks of Task 12 again.

Acceptance criteria:
- Section 10.3 lists each round and each finding with the file and sentence, whether it held and what was changed; what is left after the last round is written down.
- After the last fix, `make verify-sync`, `make lint-architecture` and the tests of Task 12 pass again, or each remaining failure is named with whether it fails on base commit 1a85f4922.

## Task 14: Finish the result file, commit and push

Depends on: Task 13

Fill the remaining placeholders and the not-verified and deviations lists of section 10 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md`, set its Status line, stage `.dev/tasks` (`git add .dev/tasks`), the changed files under `src/superclaude/`, `docs/`, `tests/` and the result file and the source file `.dev/brainstorms/20261209-iteration-planning-skill/fix-round-1-source.md` (nothing under `.claude/`), commit on `clayphi/iteration-plan-build-i2` with a conventional message ending in the attribution line, and `git push origin clayphi/iteration-plan-build-i2` with no force and no pull request. Only after the push succeeds, write the pushed commit hash (from `git ls-remote origin clayphi/iteration-plan-build-i2`) into the result file and commit and push that line.

Acceptance criteria:
- `git status` is clean for tracked paths, `git ls-remote origin clayphi/iteration-plan-build-i2` shows the head commit, and no path under `.claude/` is in any commit of this round.
- The result file says "pushed" only with the hash of a commit that `git ls-remote` shows on the remote branch.
- The result file has no placeholder left and no wide dash.
