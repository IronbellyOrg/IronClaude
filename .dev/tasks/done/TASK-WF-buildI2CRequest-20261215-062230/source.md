# Request: increment I-2c of the iteration planning skill (fix what the independent verification of I-2b found, plus the `~` path and the task-id collision)

Plan the change below. Do not implement it. The skill is `src/superclaude/skills/sc-iteration-plan-protocol/` (called `S/` below), its command is `src/superclaude/commands/iteration-plan.md`. The branch head `5e8705024` holds I-1, the finished I-2 and I-2b. Every line number below was re-read at that head; a task must re-read the line before it relies on it.

## Source to read first

The independent verification of I-2b: `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-planning.md` (section 6 holds the finding ids M1 to M9 and N1 to N12). Its calibrator would grade seven of the nine Medium findings Blocking, because a rule table that leaves out a condition the code enforces is a missing behaviour. Clay's bar is "fixed correctly", so all of them are fixed, and the Notes named below too.

## Rules

- No size number anywhere as a limit. A count may appear only as a measured fact (the count of error codes is a product count and changes from 37 to 38 in item 9).
- Do not edit a finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Do not touch the ClickUp skill, pull request 1326's branch or its files outside this branch.
- Python code changes are allowed only in items 7, 8 and 9 below. Everywhere else a drift between a ref and the code is fixed in the ref (the table or the sentence), never in the code. If the code is wrong against the design, the task stops and writes the question into the result file `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2c.md` (it exists as a stub), and changes neither.
- Design files: patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` in place with the same edit (never re-copy: a re-copy puts scrubbed values back). Both are patched by hand, one edit at a time.
- The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Keep each importable with the same meaning.
- Never run a live GitHub or ClickUp write. Never write to GitHub except pushing the branch. Never stage `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Stage `.dev/tasks`. `uv run` only; ruff at the pinned version 0.15.20 (`uv run --with ruff==0.15.20 ruff check src/ tests/` and `format --check`).
- Plain English, no em dashes, stub-first for every new file.
- Review cap: three attempts per task, then stop and write it down in the result file.

## What to build

### 1. Complete the rule tables from the code (M1 to M5, N1, N3)

Each condition added to a table gets a test line in `tests/skills/test_iteration_plan_protocol.py` that fails when that condition is dropped from the table (a named key phrase per condition, with a paired negative that removes the phrase from a copy of the ref, in the form of the existing `check_map_table` and `check_select_rules` checks).

- `S/refs/map.md` MAP-25 (row at line 50): add the four failures the code raises at `S/scripts/lib/mapcheck.py:537-547`: a task whose person has no story of their own; a task id that is not `<feature>-<person>`; a merge across people (a merged task whose id does not end with the host's person); "the stories of the tasks are not the stories of the plan" (the held stories differ from the plan's stories, or a story's task is not a live task). Also read the whole of `map_25` and add anything else the row still leaves out.
- `S/refs/map.md` MAP-26 (line 51): add the two failures at `mapcheck.py:596-606`: a theme listed in the config that is not moved by a `feature` ruling must carry the reason `listed` (not only sit in its feature); a theme in `other` with a reason other than `none` or `approver-choice`. Read the rest of `map_26` too.
- `S/refs/map.md` MAP-13 (line 38): the owner is a candidate by `assignment.is_candidate` (`mapcheck.py:279`, `assignment.py:117`), which also applies the light profile, so a light person must fit the profile.
- `S/refs/map.md` MAP-23 (line 48): the ruling's author must be the approver for a ruling kind only the approver may record (`mapcheck.py:497-499`), and the quoted words must be in the source.
- `S/refs/select.md` rule 16 (table row near line 28 of the file): the code skips every prerequisite that is not a row of the selection, and any that is closed (`selection.py:246-250`), so the cell says the hard prerequisite is a selection row that is out (and not closed), not "open and out of the plan". N3 for this file: rule 5 ignores partners placed by rule 5; the "not set" wording near line 39 omits Status Backlog (`S/scripts/lib/writeplan.py:409`) where the text speaks of an unset value; the ruling list near line 39 omits `person`. Check each against the code before it is changed.
- `S/refs/assign.md` (lines 26 and 59): `person` is not only an approver ruling: `S/data/vocabulary.json` lists `person` under approver-or-cited-source (read lines 39 to 46 and the `ruling_kinds` entries), so the session may record it with a cited source. Fix both sentences. N3 for this file (lines 16 and 30) and `S/refs/apply.md:9`: built-in tags are omitted ("any other tag a team declares" must say which tags the code has built in; read the light-profile exclusion list in `assignment.py`), and "not set" omits Status Backlog (`writeplan.py:409`).

### 2. The `--resume` and `--status` rows (M6)

The rows must say how the run folder is found, stating only what the code shows: the default run root `~/.local/state/superclaude/iteration-plan/runs` (`S/scripts/lib/config.py:21`, `DEFAULT_RUN_ROOT`) is used when the team file names no `run_root`; the run folder is `<run root>/<run-id>`; `--config` is refused with `--resume` (the command file, usage stop). Places: `S/SKILL.md` (the Inputs table rows for `--resume` and `--status`, and the `<run dir>` Term row, near lines 28, 31 and 36), `S/refs/intake.md:20`, the `--resume` and `--status` rows of the Options table of `src/superclaude/commands/iteration-plan.md` (lines 36 and 40), and the same rows of the `/sc:iteration-plan` section of `docs/user-guide/commands.md`. Say nothing the code does not show (for example, no rule for finding a run that was started with a different `run_root`: keep the sentence that says none is stated).

### 3. Design wording (M7, M8, N6), patched in place in both design files

- M7: the DV15 row of the departures table (`design-spec.md:99`, `docs/designs/sc-iteration-plan.md:97`) says "selection rules 4, 7 and 13"; the DV15 paragraph (`design-spec.md:79`, copy `:77`) lists 4, 7, 9, 10 and 13. Make the row say the same rules as the paragraph.
- M8: the section 14 description of the protocol test (`design-spec.md:866`, copy `:864`) names the select, map, assign, split and citation checks and leaves out `check_loop_pointers`, `check_terms_defined` and `check_copied_values`. Add them, and any check the file has that the description still omits after this increment.
- N6: DV14 ends "(the rule below)" and not the spec's pointer; DV15 lists rule 7 twice and out of order; the question 12 text points to a title that is no longer in the file; the risk row adds a standing duty the spec did not ask for (`design-spec.md:78, 79, 1072, 1206`, copy two lines earlier). Fix each wording item.
- Record the new DV15 differences found by items 1 and 6 in DV15 (each difference between a requirement and the code goes to DV15, never silently).

### 4. The test assert that cannot fail (M9)

`tests/skills/test_iteration_plan_protocol.py`, `check_skill_md` (lines 176 to 179): the second condition of the last `assert` is a substring of the first, so deleting the sentence that names the project command path `.claude/commands/sc/iteration-plan.md` would not fail. Pin the project path the way `tests/commands/test_iteration_plan_command.py` pins the project path (lines about 100 to 102: remove the installed path first, then look for the project one), and add a failing case.

### 5. Wording (N2, N4, N11)

- N2: `S/refs/cards.md` line 7 says "`quiet`, 90 seconds"; the data key is `quiet_seconds` (`S/data/thresholds.json`). Say what the data says.
- N4: in `tests/skills/test_iteration_plan_protocol.py` the section comment at line 130 says "layout and size", and the comments, docstrings and test names at lines 525, 808, 814 and 1027 still say "router". Reword them (a renamed test keeps one name that says what it checks; the ClickUp names above are untouched).
- N11: the `argument-hint` of `src/superclaude/commands/iteration-plan.md` (line 9) lists every flag (`--take-over`, `--amend-config`, `--refresh` are missing), and a test line pins that every flag of the Options table is in it (with a failing case). The command test is `tests/commands/test_iteration_plan_command.py`.

### 6. The drift sweep (what the verifier did not read)

Check every ref against its code line by line, and record the list. Refs and the code each is read against:

- `S/refs/intake.md` against `scripts/lib/intake.py`, `scripts/lib/config.py` and the `intake` verb in `scripts/iterplan.py`.
- `S/refs/snapshot.md` against `scripts/lib/snapshot.py`.
- `S/refs/links.md` against `scripts/lib/links.py`.
- `S/refs/review.md` against `scripts/lib/review.py` and `scripts/lib/qa.py`.
- `S/refs/publish.md`, `S/refs/handoffs.md`, `S/refs/refresh.md` against `scripts/iterplan.py` (the not-built verbs) and `scripts/lib/state.py`.
- `S/refs/themes.md` against `scripts/lib/themes.py`.
- `S/refs/apply.md` (every line, not only the two reworded bullets) against `scripts/lib/apply.py`, `scripts/lib/journal.py` and `scripts/lib/readycheck.py`.
- `S/refs/dependencies.md` (the lines the kind table does not cover) against `scripts/lib/selection.py`, `scripts/lib/themes.py` and `scripts/lib/workmap.py`.
- `S/refs/approve.md` against `scripts/lib/live.py`, `scripts/lib/writeplan.py`, `scripts/lib/brief.py` and `scripts/lib/rulings.py`.
- `S/refs/cards.md` against `scripts/lib/cards.py` and `scripts/lib/workers.py`.
- `S/refs/return-contract.md` against `scripts/lib/closeout.py` and the result template.
- The rest of `S/refs/map.md` (the 22 rows the verifier compared were equal; re-read them anyway only where item 1 touches), `S/refs/select.md` and `S/refs/assign.md`.
- The sentences of `S/SKILL.md` that state a code behaviour (Rules, Waves table "Ends when", The four waits, the exit legend).

Each task of the sweep reads one ref (or one group), reads the code it names, compares every sentence and table cell with the code, fixes every disagreement in the ref, and appends to one ledger file `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2c.md` (stub first): the ref, the code files and line ranges read, and one row per drift found (what the ref said, what the code does, what was changed) or "none found" with what was read. Where a changed sentence is a rule a test could pin, add a test line with a failing case. A difference between the requirements and the code goes to DV15.

### 7. The `~` in the run folder path

The worker guard refuses a path that starts with `~` (`hooks/scripts/iterplan-worker-guard.sh:197-199`), and the worker prompt names `<run dir>/prompts/<id>.md`. Today the driver never prints the absolute run folder: a start prints `run=<run-id>` only, and `S/scripts/lib/state.py` `Run.__init__` (line 80) does `Path(path).resolve()`, so `--run ~/...` resolves under the current folder and gives `E-ITER-RUN-NOT-FOUND`, while `create_run` (line 122) expands `~` in the run root. Make the driver expand a leading `~` itself: `Run.__init__` expands it before `resolve()`, so every path the driver derives from the run (the worker pointer's `run_dir` at `S/scripts/lib/workers.py:404`, the prompts) is absolute; and the driver prints the absolute run folder as `dir=<absolute path>` next to `run=` on every verb that has a run, so a session never has to build the path (read `_main` in `S/scripts/iterplan.py` near line 405 where `kv.setdefault("run", run.id)` is set; a test that compares a whole output line must still pass or be updated for the new key). Keep the guard strict (no change to the hook). Update the `<run dir>` Term row of `S/SKILL.md` and `S/refs/intake.md` to say the driver prints `dir=`. Tests that fail without the change: `Run("~/x")` with HOME set to a temporary folder gives the absolute path under HOME; a worker started with `--run ~/...` writes an absolute `run_dir`; the line of `intake` and of `status` holds `dir=` equal to the absolute folder.

### 8. The task-id collision (the open Codex thread on pull request 1326, `S/scripts/lib/workmap.py:305`)

Feature ids and person ids may hold hyphens, so the joined task id `<feature id>-<person id>` can be the same for two different pairs (feature `a-b` with person `c`, and feature `a` with person `b-c`, both give `a-b-c`). Facts the plan must start from: the config loader already refuses two pairs whose joined id is the same (`S/scripts/lib/config.py:429-439`, error `E-ITER-CONFIG-INVALID`), the design says so (`docs/designs/sc-iteration-plan.md` lines 248 and 479), and `workmap.build_tasks` (line 304) stores `tasks[tid]` with no check, so two colliding pairs would silently overwrite each other if one ever reached it. The id `<feature id>-<person id>` is part of the design's contract (D22, sections 6 and 7, MAP-25, the refs, the tests), so the build keeps that format and does not invent a new one unless the task shows the loader's refusal does not cover a reachable case. Required: (a) `build_tasks` never overwrites: a second pair that gives an id already taken is reported as a problem that names both pairs, through the same path as the other `build` problems, so `build map` fails instead of dropping a story; (b) a test of two colliding pairs through `build_tasks`, and a test that the loader refuses the same two pairs (add it if no test has it; read `tests/skills/iteration_plan/test_map.py` and `test_config.py` first); (c) the design text near lines 248 and 479 says the map build also refuses; (d) the result file records that the id format was kept and why, as an open question for the design owner (the brief asked for an unambiguous join; the loader makes the plain join unique for every config it accepts).

### 9. `E-ITER-USAGE`

The driver raises `E-ITER-USAGE` (`S/scripts/iterplan.py:310, 370, 379, 405`), `S/scripts/lib/closeout.py:42` lists it among the codes that print no result block, and it is in no table. Add it to `S/data/error-codes.json` (wave: any; when: a usage error, an unknown verb or a bad flag; effect: usage stop, no result block; exit 2), to the table in `S/SKILL.md`, and to the sentence "the 37 error codes" in the Files table (now 38); the protocol test's count (`tests/skills/test_iteration_plan_protocol.py:299`), the design (`docs/designs/sc-iteration-plan.md` lines 147, 578, 845, 921 and any other place that says 37 for this skill's codes) and `refs/return-contract.md` (which codes print no block) say 38 and name it. Read the tests that compare the two tables so a dropped row fails. Do NOT delete `E-ITER-ROUTE-MISSING` (raised nowhere): record it in the result file as an open question.

## Verification at the end

`tests/skills/test_iteration_plan_protocol.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/test_iteration_plan_return_contract.py`, everything under `tests/skills/iteration_plan/`, `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py`, `tests/cli/test_install_hooks.py`, an import check of the eight ClickUp names, `make sync-dev`, `make verify-sync`, `make lint-architecture`, and ruff check and format check at 0.15.20 over `src/ tests/`.

## Result file

`.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2c.md` (a stub exists): per item what changed, test and lint output, the drift-sweep list with the drifts found (also in `drift-sweep-i2c.md`), deviations with reasons, what is not verified, the open questions.

## Revision 1

- Replaces package: TASK-WF-buildI2CRequest-20261215-061101 (archived under .dev/tasks/archive/TASK-WF-buildI2CRequest-20261215-061101/)
- Review report: .dev/tasks/archive/TASK-WF-buildI2CRequest-20261215-061101/artifacts/reflect-pre/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
