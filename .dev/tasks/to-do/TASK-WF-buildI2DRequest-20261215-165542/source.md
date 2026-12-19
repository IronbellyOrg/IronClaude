# Request: increment I-2d of the iteration planning skill (every rule table and sentence of the refs read against the code by a second reader)

Plan the change below. Do not implement it. The skill is `src/superclaude/skills/sc-iteration-plan-protocol/` (called `S/` below), its command is `src/superclaude/commands/iteration-plan.md`. The branch head `2d8b6c667` holds I-1, I-2, I-2b and I-2c. Every line number below comes from the verification and was true at that head; a task must re-read the line before it relies on it.

## Source to read first

The second independent verification of I-2c: `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-2.md` (a copy of the file in the sibling worktree `iteration-planning-skill`, folder `20261215-scale-verification`). Its verdict is FAIL: the builder's drift sweep of I-2c was not independent, and a fresh read found more wrong or incomplete statements in the refs. Section 3 holds table B (16 confirmed findings, B1 to B16, each re-read by the verifier) and table U (reviewer-reported findings, not re-read). Section 2 lists the mutations the tests did not catch. Section 7 and 8 list the questions that go to the owner. The earlier request `build-i2c-request.md` and its result `result-build-i2c.md` show the form of a drift ledger and the rules that still hold.

## Rules

- Fix the TEXT, never the code. The text is: the sixteen refs, the `SKILL.md` text and its error table, `S/data/error-codes.json` (the table cells, with the same edit in the `SKILL.md` table, because a test compares them both ways), the command, the user guide and the design copies. The only Python files that may change are tests. If a ref disagrees with the code and the code looks wrong against the design, change neither: write the question in the result file `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2d.md` (it exists as a stub) under "Open questions for the design owner". Carry forward the nine open questions of `result-build-i2c.md` and add verification items M-3 (MAP-2 reads the issue state from `keys.tsv`, `select` reads the state after the live read), M-4 (`data/vocabulary.json` lists no `person` ruling under wave 5 although `select` reads it) and M-5 (`state.py:597, 947` and `qa.py:85` document a `NEXT wave=` line that no code prints), each checked against the code first.
- No size number anywhere as a limit. A count may appear only as a measured fact. Where a value lives in `S/data/*.json` (for example a deadline in minutes, a batch size, `quiet_seconds`), name the data key, never copy the number into a ref.
- Do not edit a finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Do not touch the ClickUp skill or pull request 1326's branch. The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Keep each importable with the same meaning.
- Design files: patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` in place with the same edit, by hand (never re-copy). Only where a sentence there states what a ref or the error table now corrects.
- Never run a live GitHub or ClickUp write. Never write to GitHub except pushing the branch. Never stage `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Stage `.dev/tasks`. `uv run` only; ruff pinned at 0.15.20 (`uv run --with ruff==0.15.20 ruff check src/ tests/` and `format --check`). Plain English, no em dashes, stub-first for every new file.
- Review cap: three attempts per task and three independent reads per ref, then stop and write down what is left.

## The independent read (the point of this increment)

The author of a ref row must not be the one who checks it. The same applies to the verifier's tables: a row of table U is a lead, not a fact, until the editing task has re-read the code line itself.

For each ref (and for the `SKILL.md` error table with the `SKILL.md` sentences that state a code behaviour), after the editing task has finished its edits:

1. Spawn a fresh read-only `reflect-reviewer` agent (a new agent for every read; never continue an earlier one). Its prompt names only the file to read and the code files and functions the file names (the code list below), and asks it: read every row, cell and sentence of the file against the whole function it names; list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file; give for each the text line, the code line and what is wrong; also say what it compared and found equal. The prompt must NOT contain the editing task's notes, the verification's tables, earlier reads or the list of what was changed.
2. The editing task fixes each disagreement the read reports that holds after the task re-reads the code line itself (a reader is a lead, not an authority; a report that does not hold is recorded with the reason). Each fix is a text fix, in the table or sentence the read named.
3. Repeat step 1 with a new agent on the corrected file, within three reads per ref in all, until a read finds no disagreement that matters. A disagreement matters when it is a rule table or rule sentence that omits or misstates a condition the code enforces, or states a value, order, exit code, wave or error code that is wrong; wording that changes no condition is a note and never blocks. After the third read, stop and write down what is left.
4. Record in the ledger `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md` (a stub exists; stub first, then append per ref): the ref, the code read, the number of disagreements each read reported, how many held and what was changed for each (ref line, code line, what the text said, what the code does, what changed), what was left after the last read and why. The ledger first line stays `Status: STUB` until every ref is done, then `Status: complete`.

Code list for the readers (the files the refs name; the reader is told only the ones for its file):

- `refs/map.md`: `scripts/lib/mapcheck.py` (every `map_N` function and the runner), `assignment.py`, `rulings.py`, `workmap.py`
- `refs/select.md`: `scripts/lib/selection.py`, `rulings.py`, `writeplan.py`, `data/vocabulary.json`
- `refs/assign.md`: `scripts/lib/assignment.py`, `rulings.py`, `data/vocabulary.json`
- `refs/dependencies.md`: `scripts/lib/workmap.py`, `selection.py`, `themes.py`, `live.py`
- `refs/themes.md`: `scripts/lib/themes.py`, `config.py`
- `refs/links.md`: `scripts/lib/links.py`, `intake.py`
- `refs/review.md`: `scripts/lib/review.py`, `qa.py`, `scripts/iterplan.py` (the `check` and review verbs)
- `refs/cards.md`: `scripts/lib/cards.py`, `workers.py`, `data/thresholds.json`
- `refs/intake.md`: `scripts/lib/intake.py`, `config.py`, `state.py`, the `intake` verb in `scripts/iterplan.py`
- `refs/snapshot.md`: `scripts/lib/snapshot.py`
- `refs/apply.md`: `scripts/lib/apply.py`, `journal.py`, `readycheck.py`, `writeplan.py`
- `refs/approve.md`: `scripts/lib/live.py`, `writeplan.py`, `brief.py`, `rulings.py`, `review.py`, `scripts/iterplan.py` (the approval verbs)
- `refs/publish.md`, `refs/handoffs.md`, `refs/refresh.md`: `scripts/iterplan.py` (the not-built verbs), `state.py`
- `refs/return-contract.md`: `scripts/lib/closeout.py`, the result template under `S/templates/`, `scripts/iterplan.py` (`status`)
- `S/SKILL.md` and `S/data/error-codes.json`: every raise site of each error code in `scripts/` (grep the code name), `scripts/lib/closeout.py`, `scripts/iterplan.py`

## What to build

### 1. The change list: every row of table B, and every row of table U that holds

Each task below starts from its rows of the verification (table B: B1 to B16; table U: ids MS-, AL-, IA-), re-reads the code lines each row cites and decides, for each table U row, whether it holds (record the decision in the ledger). A row that holds is fixed in the text. Then the independent read runs. The verifier's own reading of what is wrong:

- **Task A, `refs/map.md`** and **Task B, `refs/select.md`**: B4 (rule 3: an include returns `owner-added` at once, so it skips rules 4 to 14; only rules 15 and 16 can still put it out), B5 (MAP-10 "never decides a gate" is tested only when the story's gate is not `none`), B6 (the approver's quoted words are also required when the approver records an `exclude`, `gate`, `card`, `person` or `umbrella-real-work` ruling; exit 4 without); table U rows MS-D1, MS-D2, MS-D5, MS-D13.
- **Task C, `refs/assign.md`**, **Task D, `refs/dependencies.md`**, **Task E, `refs/themes.md`**: B9 (hard prerequisite counts as unmet in any state that is not `closed`, including no state), B10 (a `merge-scope` pair orders two stories only when that closes no cycle, otherwise it is skipped), B11 (a config-listed theme also needs the reason `listed`); table U rows AL-D2, D3, D4, D9, D10.
- **Task F, `refs/links.md`**, **Task G, `refs/review.md`**, **Task H, `refs/cards.md`**: B7 (the `check qa` refusal list), B8 (`E-ITER-NO-REVIEW-ENGINE` is raised at intake, wave 0, not wave 4); table U rows AL-D13, D14, D16 to D21, D25 to D27.
- **Task I, `refs/intake.md`** and **Task J, `refs/snapshot.md`**: B14 (the intake verb sets no block, only `status` does, so a session prints none and calls `status --stop <code>`; a `--config` on the command line wins over the file recorded in the run); table U rows IA-D27 to D32, IA-D36 to D40 where they name these refs.
- **Task K, `refs/apply.md`**, **Task L, `refs/approve.md`**, **Task M, `refs/publish.md`, `refs/handoffs.md`, `refs/refresh.md`**, **Task N, `refs/return-contract.md`**: B1 (`refs/return-contract.md:7`, the Close step 1 escalation list: the code also lists the wave 10 approval wait, unresolved blocking review rows, each failed, interrupted, drifted or restricted write, each story the watcher would skip, and the board counts when any is not clean), B2 (`refs/approve.md:10`: an unreadable review row also counts as strict for `E-ITER-REVIEW-CAP`), B3 (`refs/apply.md:18`: a row an earlier run verified is read again, `already-correct` if still approved and `drift` if not, and a settled row is never written again), B13 (`refs/apply.md:9`: Status is also written over `Backlog`, and "two rulings are the only exceptions" is repeated after it), B15 (`refs/approve.md:7`: the printed line carries the count and the first difference; the full list goes to the receipt and `live/<stamp>.json`); table U rows IA-D25, D26, IA-D33 to D35, IA-D36 to D40 where they name these refs.
- **Task O, `S/SKILL.md`, `S/data/error-codes.json`, the command and the user guide**: B12 (`E-ITER-REPO-RENAMED` is raised only in `read_repositories`, wave 0; `E-ITER-PROJECT-FIELD` is raised when the Project does not resolve or the Iteration field is absent, not for a missing Status, Pipeline or Approved field, which only makes a repository not watcher-ready; `E-ITER-GH-AUTH` checks only `gh auth status`; `E-ITER-USAGE` exit 2 applies to a usage error, while a bad table or key prints that code with exit 1), B13 (`SKILL.md:15, 50, 179`, command `:71`: "a value already set is never overwritten" is false for Status over `Backlog`), B16 (`status --run` stdout carries `wave=` and `next=`; "Resume at wave N (reason)" is only inside `status/<stamp>.md`; the block is printed for a plain `status --run` too, not only for `--final` and `--stop`), `docs/user-guide/commands.md:505` (the Output line names the default run root); table U rows IA-D2, IA-D4, IA-D7, IA-D11 to D23 (each error row's wave and "when" cell and the bullets at `SKILL.md:49, 113, 119`). The both-ways error-table test then needs the same edit in the table. Where the design copies state the same row, patch both in place.

A claim about a message, exit code or wave is read at the raise site, not from another ref. A statement that the code does not show is deleted or written as "not stated", never guessed.

### 2. Strengthen the tests

In `tests/skills/test_iteration_plan_protocol.py` (and the command or return-contract test where the sentence lives):

- The two mutations the verifier found not caught: the default run root sentence dropped from `refs/intake.md` (M10) and the "wait codes print no block" sentence dropped from `refs/return-contract.md` (M15). Pin each with a key phrase and a paired negative that removes it from a copy and must fail.
- Each condition added to a table or rule sentence in Tasks A to O is a named key phrase (`MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES`, `REF_PHRASES`, `SKILL_PHRASES`, or the error-table both-ways test) with a paired negative that removes the phrase and fails. The existing check forms are the model. A phrase must be a statement of the condition, not a word that stays when the condition is dropped.
- A last mutation probe over the changed rows (backups kept outside the tree, never as `<file>.orig` in the skill folder; every file compared byte for byte with the commit afterwards) shows each new phrase and M10 and M15 are caught by the test meant to catch them. Record the list in the result file.

### 3. Wrap up

- `make sync-dev`, `make verify-sync`, `make lint-architecture`, ruff 0.15.20 check and format check over `src/ tests/`, `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`, everything under `tests/skills/iteration_plan/`, `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py`, `tests/docs`, and an import check of the eight ClickUp names.
- A sweep for size limits over the skill folder, the command, the two protocol tests and the design (the same patterns as the earlier rounds: line caps, file-count caps, `MAX_`, "at most N lines or files"): no new limit.
- `git diff --name-only` over the work lists no path under `.claude/` and no change to a `.py` file outside `tests/`.
- Fill `result-build-i2d.md`: per ref, what changed and the disagreement count of each independent read (also in the ledger); the open questions; test and lint output; deviations with reasons; what is not verified. The reviewers of this request are not the readers of the refs: a task's own review (spec compliance) never replaces the independent read.
