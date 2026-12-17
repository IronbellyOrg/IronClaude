---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-resultStripPlann-20261216-195929
version: "1"
priority: High
created_date: "2026-12-16"
---

# Strip the planning skill back to the pattern of the SC exemplar skills

Source: ./source.md
Goal: `sc-iteration-plan-protocol`, its command and its user guide section state what the session must do and say, and nothing the driver code or data decides; the three scaffolding refs and `refs/dependencies.md` are gone; the structure tests of the skill no longer pin prose to code cell by cell; the driver and its behaviour tests are unchanged and pass.

## Constraints

- Delete, do not move. Add no new file, no new section and no new rule, except one short sentence where a removed sentence was the only place a behaviour the session needs was stated (put it where the exemplars `sc-closeout-protocol` and `sc-issue-protocol` put such a thing).
- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`. Its tests under `tests/skills/iteration_plan/` stay and must pass.
- Add no size number as a limit anywhere, in prose or in a test.
- `data/error-codes.json` stays the one place for the wave, when, effect and exit of each code; `SKILL.md` must not copy them.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy).
- Plain English in anything a person reads; no em dashes or en dashes. Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
- The removal list in `./source.md` section 2 (R1 to R31) is the scope of each task below.

## Phase 1: Entry files

## Task 1: Rewrite SKILL.md in the exemplar shape

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` as removals R1 to R10 of `./source.md` section 2 describe, keeping the frontmatter fields (`name: sc:iteration-plan-protocol`, `allowed-tools: Read, Write, Edit, Bash, Task, Skill`), the headings `## Inputs`, `## Rules`, `## Files of this skill`, `## Waves`, `## The four waits`, `## Return contract`, `## Error handling`, `## Will Do` and `## Will Not Do`, and both command paths (`~/.claude/commands/sc/iteration-plan.md` and the project `.claude/commands/sc/iteration-plan.md`). Shape: a short purpose; an Inputs table of command form and first driver verb; one short line each for `<run dir>`, `<run-id>`, `<checkout>` and `--session`; Rules as short bullets (who runs it, the one driver command line, the six shared exit codes in one sentence, scripts decide and workers judge, the `Task` start rule, stub-first files, how a ruling and the approval are recorded, what is written and when, resume); a Files table with one row per group that names every file of the folder (paths exactly, each file once); a Waves table with the columns Wave, Name, Ref (waves 8, 12 and R say "not built in this version" in the Ref column and name no ref) plus one sentence that the checker verb, not the session, decides that a wave ended; the four waits; the return contract in a few lines; an error table with the columns Code, Scenario, Behavior with one short cell each for all 38 codes of `data/error-codes.json` and nothing copied from its `when` or `effect` text; Will Do and Will Not Do of about nine short bullets each, without the long refusal lists.

Acceptance criteria:
- `SKILL.md` has no `Ends when` column, no `Gate` column, no `Wave` / `When` / `Effect` / `Exit` columns in the error table, and no sentence that says a test compares a table cell for cell.
- Every code of `src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json` is a row of the error table and every `E-ITER-` token in the file is a code of that data file.
- The Files table names every file that exists in the skill folder after Tasks 4 to 7 and no file that does not; the refs `handoffs`, `publish`, `refresh` and `dependencies` appear nowhere in it.
- No wide dash, no `src/superclaude/` path, no person, repository, organization or branch name appears (the checks of `tests/skills/test_iteration_plan_protocol.py` named in Task 9 pass).
- The one sentence on giving `--at` as an ISO time with `Z` or an offset is in `refs/approve.md` (Task 7), not here.
- Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:1

## Task 2: Trim the command file

Depends on: Task 1

Edit `src/superclaude/commands/iteration-plan.md` as removals R11 to R13 of `./source.md` section 2 describe: keep the frontmatter, Triggers, Usage, Examples, Activation (naming `Skill sc:iteration-plan-protocol` and both skill paths), the STOP rules after Activation and Related Commands; cut each Options cell for `--iteration`, `--resume`, `--take-over`, `--amend-config` and `--status` to one plain sentence (keeping the default and the "needs `--resume`" or "needs a run id" note); shorten Outputs; make the Boundaries Will and Will Not bullets identical to the Will Do and Will Not Do bullets of `SKILL.md` from Task 1 (the exemplar `sc-closeout-protocol` keeps them identical); keep the intro to two short sentences on what this version builds.

Acceptance criteria:
- The Options flags equal the Usage flags in both directions, each flag has a default and a meaning, and each example is a built form (the checks of `tests/commands/test_iteration_plan_command.py` that Task 10 keeps pass).
- The Boundaries bullets equal the `SKILL.md` Will Do and Will Not Do bullets.
- No Options cell states a rule about finding the run folder, the `dir=` line, baseline hashes or what `status` reads.
- `make lint-architecture` prints no error or warning for `iteration-plan.md`.
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:1

## Task 3: Trim the user guide section

Depends on: Task 2

Edit the section `### /sc:iteration-plan - Plan the Next Iteration` of `docs/user-guide/commands.md` (about lines 463 to 509) to the same shape as the trimmed command: a short Status, When to use and What it does (a few sentences, no list of the refusals of `apply --approved`), the Syntax block and the Examples block unchanged, the Options table with one-sentence cells, a shorter Output line, Related and MCP servers unchanged (removal R29).

Acceptance criteria:
- The section's Options flags equal those of the command and each cell is one plain sentence.
- The section holds no wide dash and no sentence that repeats the long Boundaries bullets.
- Other sections of `docs/user-guide/commands.md` are unchanged (`git diff` shows changes only inside this section).

## Phase 2: Refs

## Task 4: Delete the four refs that only restate unbuilt or covered behaviour

Depends on: Task 1

Delete `src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md`, `refs/publish.md`, `refs/refresh.md` and `refs/dependencies.md` (removals R14 and R15 of `./source.md` section 2). The dependency line grammar stays where the worker reads it, `templates/prompts/prompt-merge.md`.

Acceptance criteria:
- The four files do not exist.
- No file of `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/` changed.

## Task 5: Rewrite the refs of waves 0 to 4

Depends on: Task 4

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md`, `refs/snapshot.md`, `refs/cards.md`, `refs/themes.md` and `refs/links.md` as removals R16 to R20 of `./source.md` section 2 describe. Each ref says: which verbs the session runs in which order and with which arguments, what to tell the person, how to answer a wait or repair a failed check (`prepare --rebuild`, `worker --take-over`, `ruling add`, `intake --run --amend`), and nothing about how the driver does it. Keep in `refs/cards.md` the section titled `The worker loop` in short form (start the registered workers together, `worker --wave <n> --end-check`, one replacement worker for a rejected job), because `refs/themes.md`, `refs/links.md` and `refs/review.md` point to it. Where a ref used to list stops, say once that the codes are in the error table of `SKILL.md`.

Acceptance criteria:
- `refs/intake.md` still gives the `ruling add --kind branch-role` command form for the branch-role wait and the `--amend` and `--resume` forms; `refs/snapshot.md` still names the verbs `pull`, `carryover` and `ongoing` in that order.
- `refs/cards.md` still has a heading `The worker loop` and `refs/themes.md`, `refs/links.md` still point to it by that title.
- No ref of this task describes a driver function, a check list, an exit code per verb, a file-name list of what a verb writes, or a table that copies `data/vocabulary.json`.
- Every `E-ITER-` token in these files is a code of `data/error-codes.json`.
- `grep -rn "refs/\(handoffs\|publish\|refresh\|dependencies\)" src docs/user-guide` finds nothing (`SKILL.md` from Task 1 and `refs/themes.md` from this task are both rewritten); `docs/designs/sc-iteration-plan.md` is handled in Task 8. (F1)

## Task 6: Rewrite the refs of waves 5 to 7

Depends on: Task 4

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md`, `refs/assign.md` and `refs/map.md` as removals R21 to R23 of `./source.md` section 2 describe. `select.md`: the one verb `select --run <run dir>`, the reasons are the closed lists in `data/vocabulary.json`, the rulings that change it with who may record each, the approver's own words where the rule needs them, rerun after a ruling. `assign.md`: the one verb, rulings `person` and `theme-owner`, `E-ITER-NO-OWNER` means fix the input and rerun from wave 5. `map.md`: `build map`, then `check map`; a failed check is fixed in an earlier wave and the map is never edited by hand; the MAP checks are in `scripts/lib/mapcheck.py`, run by the verb. Delete the 16-rule table, the 7-rule and split-rule tables and the 26-row MAP table.

Acceptance criteria:
- None of the three refs contains a markdown table that lists rules, reasons or checks of the driver.
- `refs/map.md` says the map is never edited by hand and names both verbs; `refs/select.md` and `refs/assign.md` each name their verb and the rulings that change the result.
- No ref names a person, repository, organization or branch, and every `E-ITER-` token is a code of `data/error-codes.json`.

## Task 7: Rewrite the refs of waves 4 and 9 to 13

Depends on: Task 4

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`, `refs/approve.md`, `refs/apply.md` and `refs/return-contract.md` as removals R24 to R27 of `./source.md` section 2 describe. `review.md`: the five steps of a round (`prepare qa`, `superclaude review ledger revise` from round 2, start the reviewer and `worker --end-check`, `check qa`, then `superclaude review merge` and `ledger verdict`), what to do after a verdict that is not PASS, the cap wait in short form, the Decision rows named in the approval line and deferred after it. `approve.md`: `live`, `plan-writes`, the plan review, `brief`, `ruling approve` in order; what the brief shows the person; the approval line form `approved ap-<run id>-plan-<plan code>` with its optional `without`, `no-publish` and `accept-findings` parts in that order; one sentence that `--at` is an ISO time given with `Z` or an offset. `apply.md`: the order `live`, `plan-writes`, `apply` (dry run), `apply --approved <approval id>`, `ready-check`; the seven journal state words; that only `apply --approved` writes to GitHub and never over a value already set; what to tell the person when it exits 1 (partial). `return-contract.md`: `status --final`, the table of the nine keys of `iteration_plan_return` (what each means), and print the block once, last, as a fenced yaml block. Delete the write-plan tables of Pipeline and Status and every restated check.

Acceptance criteria:
- `refs/return-contract.md` has a row `| \`<key>\` |` for each of the nine keys in `templates/build/result.md`, and `refs/review.md`, `refs/approve.md` and `refs/apply.md` keep the headings or wave titles that `SKILL.md` Waves table points to.
- `refs/approve.md` states the approval line form and the `--at` sentence; `refs/apply.md` names the seven journal states `verified`, `already-correct`, `left-alone`, `drift`, `restricted`, `skipped-closed` and `failed`.
- Each of `refs/approve.md` and `refs/apply.md` still exists, so `tests/skills/iteration_plan/test_approved_guard.py` (which plants a write in them) still passes.
- No ref copies an error cell of `data/error-codes.json`, and every `E-ITER-` token is a code of that file.

## Phase 3: Design page

## Task 8: Correct the design page where the strip makes a statement false

Depends on: Task 1, Task 2, Task 4, Task 5, Task 6, Task 7

Edit `docs/designs/sc-iteration-plan.md` only where a statement about the skill's files or tests is no longer true after Tasks 1 to 10, as removal R28 of `./source.md` section 2 lists: D13, the Command and Skill rows of section 4 and the folder listing of the refs, the rows R7, R9, R12 and R20 of section 13, the test descriptions of section 14 (the selection rules, the map checks, the pinned sentences, the cell-for-cell error table), DV15, the per-wave code lists of section 12 that restate `data/error-codes.json` (point to the data file instead), the Q12 research line and the risk row about a rule table drifting. Keep every design decision, departure, config rule, planning rule, script, template, gate, output and open question.

Acceptance criteria:
- The page no longer says that `SKILL.md` has a Gate or Ends-when column, that error cells are compared cell for cell, that refs hold rule tables pinned by word-parity tests, or lists `refs/dependencies.md`, `refs/handoffs.md`, `refs/publish.md` or `refs/refresh.md` as files of the skill.
- `git diff --stat docs/designs/sc-iteration-plan.md` shows only edits of the rows and sentences named above.
- No wide dash is added.

## Phase 4: Tests

## Task 9: Rewrite the protocol structure test to the exemplar set

Depends on: Task 1, Task 4, Task 5, Task 6, Task 7

Rewrite `tests/skills/test_iteration_plan_protocol.py` as removal R30 of `./source.md` section 2 lists. Keep the module constants and helpers (`DENY_NAMES`, `DENY_BRANCHES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`, and the helpers they need) and these checkers with a small negative test each: layout (the refs that exist are the built refs, no `files.md` or `errors.md`), frontmatter and the nine headings, every named path exists and every file is named, every code of the data is in the error table and the reverse (codes only, not cells), the wave table has rows 0 to 13 and R and agrees with `data/vocabulary.json` (`waves`, `unbuilt_waves`), the nine result keys in `templates/build/result.md` are in `SKILL.md` and in `refs/return-contract.md`, no deny-listed name or literal, no source-tree path, no wide dash, the templates (class A stub-first, class P prompts, class B build templates), the check lists, and the agent and guard checks. Delete the selection, map, assign and split rule checkers, the copied-values phrases, the corrected-sentence pins, the loop-pointer, term, design-id citation and Skill-call checks, the per-cell error comparison and all mutation probes of prose. Add no assertion on line count.

Acceptance criteria:
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, and `uv run python -c "from tests.skills.test_iteration_plan_protocol import DENY_BRANCHES, DENY_NAMES, LITERAL_PATTERNS, _files, _frontmatter, _rel, _section, _table_rows"` exits 0.
- A negative test shows each kept checker failing on a deleted ref, an unlisted file, a dropped code, a wide dash and a deny-listed name.
- The file contains no `len(` call on `splitlines()` and no number used as a size limit.

## Task 10: Trim the command test

Depends on: Task 2

Edit `tests/commands/test_iteration_plan_command.py` (removal R31 of `./source.md` section 2): keep the frontmatter, section order, Activation, Usage flags, Options flags equal to Usage flags with a default and a meaning, examples, STOP-rules-after-Activation, boundaries equal to the skill's Will Do and Will Not Do, the worker rule and no-literal tests, and their small negative tests; delete `CORRECTED_SENTENCES`, `COMMAND_ONLY_SENTENCES`, `GUIDE_ONLY_SENTENCES`, `check_corrected_sentences` and the tests that use them, and any check that pins the text of an Options cell beyond flag, default and meaning. Keep the import of `DENY_BRANCHES` and `DENY_NAMES`.

Acceptance criteria:
- `uv run pytest tests/commands/test_iteration_plan_command.py -q` passes.
- No test of the file reads `docs/user-guide/commands.md` for a pinned sentence.
- The file still imports `DENY_BRANCHES` and `DENY_NAMES` from `tests.skills.test_iteration_plan_protocol`.

## Phase 5: Evidence and delivery

## Task 11: Record counts and the test and lint output in the result file

Depends on: Task 3, Task 8, Task 9, Task 10

First delete `dependencies.md`, `handoffs.md`, `publish.md` and `refresh.md` from the local `.claude/skills/sc-iteration-plan-protocol/refs/` copy (that copy is gitignored sync output and `make sync-dev` never deletes; nothing under `.claude/` is staged or committed) (F2). Run `make sync-dev`, `make verify-sync`, `make lint-architecture`, the repo's pinned ruff (`uv run ruff check` and `uv run ruff format --check` on the changed Python files), `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_iteration_plan_command.py tests/hooks/test_iterplan_worker_guard.py -q` and any user guide and design test the repo has; save each output as a log under `./artifacts/` (`t11-<name>.log`). Compare each failure with the base commit `0d18af13c` (run the same test on a clean checkout of that commit) and say whether it fails there too. Fill sections 3 (before and after line and table-row counts per file, from `git diff --stat` and `wc -l`), 4 (tests removed and why) and 6 (the output) of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md`.

Acceptance criteria:
- Sections 3, 4 and 6 of the result file have no placeholder left, name every failure with whether it also fails on the base commit, and quote the exit status of each command.
- The logs exist under `./artifacts/` and the result file names them.
- `dependencies.md`, `handoffs.md`, `publish.md` and `refresh.md` are absent from the local `.claude/skills/sc-iteration-plan-protocol/refs/` copy before `make verify-sync` is run. (F2)

## Task 12: Run the fresh-reader rounds and fix what holds

Depends on: Task 11

Start fresh readers at the same time, one per remaining prose file of the skill (`SKILL.md` and each remaining ref), the command and the user guide section, each told to report every sentence that states something the code or data decides and disagrees with it (no edit notes given), plus one fresh reader that compares the whole skill folder with the template of `./source.md` section 1 and reports everything that goes beyond it. Fix each finding that holds, repeat once, stop when a round finds no Blocking item or after three rounds. Write each round's findings and what was fixed into section 5 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md`, with the reader reports under `./artifacts/t12-round-<n>/`.

Acceptance criteria:
- Section 5 of the result file lists each round, each finding with the file and sentence, whether it held, and what was changed; what is left after the last round is written down.
- After the last fix, `make verify-sync`, `make lint-architecture` and the tests of Task 11 pass again, or each remaining failure is named with whether it fails on the base commit.

## Task 13: Finish the result file and push the branch

Depends on: Task 12

Fill sections 7 (deviations) and 8 (not verified) of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md`, set its Status line, stage `.dev/tasks` (`git add .dev/tasks`), the changed files under `src/superclaude/`, `docs/`, `tests/` and the result file (nothing under `.claude/`), commit on `clayphi/iteration-plan-build-i2` with a conventional message ending in the attribution line, and `git push origin clayphi/iteration-plan-build-i2` with no force and no pull request. Only after the push succeeds, write the pushed commit hash into the result file and commit that line.

Acceptance criteria:
- `git status` is clean for tracked paths, `git log origin/clayphi/iteration-plan-build-i2 -1` shows the commit, and no path under `.claude/` is in the commit.
- The result file says "pushed" only with the hash of a commit that `git ls-remote` shows on the remote branch.
- The result file has no placeholder left and no wide dash.
