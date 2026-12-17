---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildI2DRequest-20261215-165542
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Iteration planning skill I-2d: every ref row and sentence read against the code by a second reader

Source: ./source.md
Goal: Every rule table row and rule sentence of the sixteen refs, the `SKILL.md` error table and the command, user guide and design wording that state a code behaviour matches the code. A reader who did not write a ref's text has read the ref against its whole code and reported every disagreement, and the two mutations the tests missed are now pinned.

## Constraints

- `S/` means `src/superclaude/skills/sc-iteration-plan-protocol/`; the refs are `S/refs/<name>.md`, the code is `S/scripts/iterplan.py` and `S/scripts/lib/*.py`, the data is `S/data/*.json`. The command is `src/superclaude/commands/iteration-plan.md`. The protocol test is `tests/skills/test_iteration_plan_protocol.py`.
- Fix the text, never the code. The only Python files that may change are under `tests/`. If a ref disagrees with the code and the code looks wrong against the design, change neither and write the question under "Open questions for the design owner" in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2d.md` (a stub exists).
- The verifier's rows are in `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-2.md`, section 3: table B (B1 to B16, re-read by the verifier) and table U (reviewer-reported, ids MS-, AL-, IA-). The editing task re-reads the code line of every row it owns and decides whether a table U row holds; a row that holds is fixed, a row that does not is recorded with the reason. A claim about a message, exit code or wave is read at the raise site. A statement the code does not show is deleted or written as "not stated", never guessed.
- No size number anywhere as a limit. A count may appear only as a measured fact. A value that lives in `S/data/*.json` (a deadline, a batch size, `quiet_seconds`) is named by its data key and never copied into a ref.
- Do not edit a finished package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Do not touch the ClickUp skill or pull request 1326's branch. The ClickUp skill's tests import eight names from the protocol test: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`; each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write. Never stage anything under `.claude/`: edit `src/`, run `make sync-dev`, then `make verify-sync`. `.dev/tasks` is staged. Use `uv run`; ruff is pinned at 0.15.20 (`uv run --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/`). Plain English, no em dashes, stub-first for every new file.
- Design files: where a design sentence states what a corrected ref or error row says, patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` in place with the same edit, by hand, never by re-copy.
- The independent read, for every ref task below (a new fresh read-only `reflect-reviewer` agent for each read, never a continued one). Its prompt names only the file to read and the code files and functions the task lists for that file, and asks it to read every row, cell and sentence of the file against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file, with the text line, the code line and what is wrong, and to say what it compared and found equal. The prompt must not hold the editing task's notes, the verification file or its tables, earlier reads or a list of what was changed. The editing task re-reads the code line of each reported disagreement itself and fixes the ones that hold, in the table or sentence the read named. It repeats with a new agent on the corrected file, three reads at most per ref, until a read finds no disagreement that matters. A disagreement matters when it is a rule table or rule sentence that omits or misstates a condition the code enforces, or a wrong value, order, exit code, wave or error code; wording that changes no condition is a note and never blocks. After the third read it stops and writes down what is left.
- The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md` (a stub exists, first line `Status: STUB`). Each ref task appends one section stub-first and then fills it: the ref, the code read, the number of disagreements each read reported, how many held, for each one that held the text line, the code line, what the text said, what the code does and what changed, what was left after the last read and why. Task 17 sets the first line to `Status: complete`.
- Tests: each condition added to a table or rule sentence gets a named key phrase in the protocol test (`MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES`, `REF_PHRASES`, `SKILL_PHRASES`, or the both-ways error-table check) with a paired negative that removes the phrase from a copy and fails. The phrase states the condition and is not a word that stays when the condition is dropped.

## Phase 1: Mapping and selection rules

## Task 1: Read `S/refs/map.md` against `mapcheck.py` and fix every disagreement

Edit `S/refs/map.md`. Code to read: `S/scripts/lib/mapcheck.py` (every `map_N` function and the runner that collects them), `assignment.py`, `rulings.py`, `workmap.py`. Rows of the verification this task owns: B5 (MAP-10 "never decides a gate" is tested only when the story's gate is not `none`, `mapcheck.py:212`), MS-D1 (every MAP check can also fail with "the check could not read the map", `mapcheck.py:621-637`), MS-D2 (MAP-7 tests every `PLAN.md` line that holds the story's reference, not only its row), MS-D5 (MAP-22 is a substring match, so a short branch name fails on any word containing it, and overviews have no allowed place). Then run the independent read of the Constraints on `S/refs/map.md`, fix, and repeat. Add a key phrase with a paired negative to `MAP_CONDITIONS` for each condition added. Append the ledger section for `map.md`. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/map.md` states the MAP-10 gate condition, the unreadable-map failure, the MAP-7 whole-line test and the MAP-22 substring and overview behaviour as `mapcheck.py` implements them, each re-read at its code line.
- The ledger section for `map.md` lists the code read, the disagreement count of each independent read (at most three reads), what changed per disagreement that held, and what was left; the last read reported no disagreement that matters, or the section says what is left and why.
- Each added condition has a `MAP_CONDITIONS` phrase and a paired negative in `tests/skills/test_iteration_plan_protocol.py`; dropping the phrase from a copy of `map.md` fails the check; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 2: Read `S/refs/select.md` against `selection.py` and fix every disagreement

Depends on: Task 1

Edit `S/refs/select.md`. Code to read: `S/scripts/lib/selection.py` (every rule and the loop that applies rules 15 and 16), `rulings.py`, `writeplan.py`, `S/data/vocabulary.json`. Rows this task owns: B4 (rule 3, "an include also lifts the older-iteration rule": `selection.py:164-165` returns `owner-added` at once, so an include skips rules 4 to 14 and only rules 15 and 16 can still put it out), B6 (`select.md:39`: the ruling kinds `exclude`, `gate`, `card`, `person` and `umbrella-real-work` are recorded by the approver or by the session with a cited source; when the approver records one, the approver's quoted words are also required, and the code refuses with exit 4 without them, `rulings.py:250-259`), MS-D13 (the guarantees say "any issue" is out with `no-writer` or `behind-left-out`; rules 15 and 16 act only on issues still in). Run the independent read of the Constraints on `S/refs/select.md`, fix, repeat. Add phrases with paired negatives to `SELECT_CONDITIONS`. Append the ledger section for `select.md`. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/select.md` rule 3, the ruling-kinds sentence and the guarantees say what `selection.py` and `rulings.py` do for an include, for the quoted-words requirement and for rules 15 and 16.
- The ledger section for `select.md` records each independent read's disagreement count and what changed; the last read reported no disagreement that matters, or the section says what is left.
- Each added condition has a `SELECT_CONDITIONS` phrase and a paired negative that fails when the phrase is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Phase 2: Assignment and plan structure rules

## Task 3: Read `S/refs/assign.md` against `assignment.py` and fix every disagreement

Depends on: Task 2

Edit `S/refs/assign.md`. Code to read: `S/scripts/lib/assignment.py` (every rule and split row), `rulings.py`, `S/data/vocabulary.json`. Rows this task owns: B9 (the `dependency` tag: a hard prerequisite counts as unmet in any state that is not `closed`, including no state, `assignment.py:67-71`; the ref says "is still open"), AL-D2 and AL-D3 (rule 5 depends on pair order; rule 6 ties break by theme name and count only selected stories), AL-D4 (a `theme-owner` ruling needs a key and an active person; assign ignores one whose person is not active). Run the independent read of the Constraints on `S/refs/assign.md`, fix, repeat. Add phrases with paired negatives to `ASSIGN_PHRASES`. Append the ledger section for `assign.md`. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/assign.md` states the unmet-prerequisite condition, the rule 5 order dependence, the rule 6 tie-break and count, and the `theme-owner` ruling conditions as `assignment.py` implements them.
- The ledger section for `assign.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has an `ASSIGN_PHRASES` entry and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 4: Read `S/refs/dependencies.md` against `workmap.py` and fix every disagreement

Depends on: Task 3

Edit `S/refs/dependencies.md`. Code to read: `S/scripts/lib/workmap.py`, `selection.py`, `themes.py`, `live.py`. Rows this task owns: B10 (`dependencies.md:38`: lanes are said to be built from the `merge-scope` pairs; a pair orders two stories only when that closes no cycle, otherwise it is skipped, `workmap.py:148-159`), AL-D9 (`dependencies.md:39`: drift covers every plan-facts column except `evidence`, not only open blockers, `live.py:32, 125-145`). Run the independent read of the Constraints on `S/refs/dependencies.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `dependencies.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/dependencies.md` states the lane-building condition and the drift column coverage as the code does.
- The ledger section for `dependencies.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 5: Read `S/refs/themes.md` against `themes.py` and fix every disagreement

Depends on: Task 4

Edit `S/refs/themes.md`. Code to read: `S/scripts/lib/themes.py`, `config.py`. Rows this task owns: B11 (`themes.md:12`: a config-listed theme "is never placed in another feature"; the code also requires the reason `listed` for it, `themes.py:254-258`), AL-D10 (`themes.md:8-14`: `check buckets` also needs a `### Theme:` block, one each of `feature`, `feature_reason` and `evidence`, no fill marker, a recorded stub, and text outside the markers equal to the stub). Run the independent read of the Constraints on `S/refs/themes.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `themes.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/themes.md` states the `listed` reason condition and every refusal of `check buckets` as `themes.py` raises them.
- The ledger section for `themes.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Phase 3: Links, review and card rules

## Task 6: Read `S/refs/links.md` against `links.py` and fix every disagreement

Depends on: Task 5

Edit `S/refs/links.md`. Code to read: `S/scripts/lib/links.py`, `intake.py`. Rows this task owns: B8 (`links.md:19` lists `E-ITER-NO-REVIEW-ENGINE` as a wave 4 stop; `intake.py:287-318` raises it only at intake, wave 0), AL-D13 (`links.md:5`: candidate pairs come only from four card fields, `#n` in the same repository, and backtick names of the minimum length the code sets), AL-D14 (`links.md:11`: the refused gate verbs and nouns are many more than "lifts, clears, grants, sets or decides"; name the code's list by its source, not a shortened copy). Run the independent read of the Constraints on `S/refs/links.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `links.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/links.md` no longer lists `E-ITER-NO-REVIEW-ENGINE` as a wave 4 stop, states where candidate pairs come from, and says what the gate-wording refusal covers as `links.py` implements it.
- The ledger section for `links.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 7: Read `S/refs/review.md` against `review.py` and `qa.py` and fix every disagreement

Depends on: Task 6

Edit `S/refs/review.md`. Code to read: `S/scripts/lib/review.py`, `qa.py`, the `check` and review verbs in `S/scripts/iterplan.py` (the `check qa` path near `iterplan.py:2025-2052`). Rows this task owns: B7 (`review.md:10`, `check qa`: the refusal list omits a missing `## Findings` heading, a line that is not a JSON object, a missing, badly formed or repeated finding id, a bad severity, a non-boolean `blocking`, an empty claim or one over the claim length the code sets, an anchor outside the anchor length range the code sets, a `prior` with a status other than resolved, open or regressed, a `prior` saying open or regressed with no finding on that row's text, a changed loop hash, and a candidate or plan hash that differs from the stub; `review.py:38-196`), AL-D25 to AL-D27 (`review.md:13, 19, 7`: "unreadable" also covers a missing round or reviewer entry; `accept-findings` takes `<target>:<id>` for links or plan and needs the target's state `escalate`; the cap also trips on ESCALATE and the plan cap check runs first). Name lengths by what the code names, without copying a number as a limit. Run the independent read of the Constraints on `S/refs/review.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `review.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/review.md` lists every refusal of `check qa` that `review.py` raises, and states the `accept-findings` target form, the `escalate` state requirement, the cap trigger and the check order as the code does.
- The ledger section for `review.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 8: Read `S/refs/cards.md` against `cards.py` and `workers.py` and fix every disagreement

Depends on: Task 7

Edit `S/refs/cards.md`. Code to read: `S/scripts/lib/cards.py`, `workers.py`, `S/data/thresholds.json`. Rows this task owns: AL-D16 to AL-D18 (`cards.md:7`: `check cards` also refuses a missing machine line, a repository that differs from the key's, a badly formed `answered` link, a gate question with a bad answer and a bad overlap item; "only other keys" is true only for three key lists; the status flip is also refused after the worker deadline, named by its data key `worker_deadline_minutes`), AL-D19 to AL-D21 (`cards.md:1-5, 17`: batches are grouped by repository and cut at the batch size in the data; a replacement worker id must match the pattern the code sets; preflight also refuses duplicated or unwrapped front matter, a missing or repeated `hooks` key and an unreadable copy). Run the independent read of the Constraints on `S/refs/cards.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `cards.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/cards.md` states the extra `check cards` refusals, the key-list scope of "only other keys", the deadline by data key, the batching rule, the worker id pattern and the extra preflight refusals as the code does, with no number copied as a limit.
- The ledger section for `cards.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Phase 4: Intake, write and close refs

## Task 9: Read `S/refs/intake.md` against `intake.py`, `config.py` and the intake verb and fix every disagreement

Depends on: Task 8

Edit `S/refs/intake.md`. Code to read: `S/scripts/lib/intake.py`, `config.py`, `state.py`, the `intake` verb and `_main` in `S/scripts/iterplan.py` (near lines 552 to 640). Rows this task owns: B14 (`intake.md:28`: "each prints the result block" is false for the intake verb, which sets no block, only `status` does, so a session prints none and calls `status --stop <code>`; `intake.md:3`: "with `--run` it is the file recorded in the run" is false when a `--config` is given on the command line, which wins), IA-D27 to IA-D32 (`intake.md:5, 10-12, 19, 28`: the config refusals not all listed, namely placeholder text, pointer form, the file size the loader refuses, exactly one approver, the writer is the approver, access map complete, light profile, release object and link write kinds; approver rule results `no` and `unknown` are wider; watcher-ready also needs the three Pipeline levels and the Approved option; a malformed identity file; umask 077 and run folder permissions; `intake --run` re-reads everything), IA-D37 (`intake.md:20`: `run_root` may be relative to the current folder). Run the independent read of the Constraints on `S/refs/intake.md`, fix, repeat. Pin the default run root sentence of `intake.md` (the verification's mutation M10 was not caught) and every added condition with a phrase and a paired negative under the `intake.md` key of `REF_PHRASES`. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/intake.md` states that the intake verb prints no result block, which `--config` wins, every config refusal and watcher-ready condition the code raises, and the run folder rules, as the code does.
- Removing the default run root sentence from a copy of `intake.md` fails the protocol test.
- The ledger section for `intake.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 10: Read `S/refs/snapshot.md` against `snapshot.py` and fix every disagreement

Depends on: Task 9

Edit `S/refs/snapshot.md`. Code to read: `S/scripts/lib/snapshot.py`. No row of the verification names this ref, so the decision rests on the independent read. Run the independent read of the Constraints on `S/refs/snapshot.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `snapshot.md` key for each condition added. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- The ledger section for `snapshot.md` records each independent read's disagreement count (at most three reads) and what changed, or says that no read reported a disagreement that matters and what each read compared.
- Every disagreement that held is fixed in `S/refs/snapshot.md` from `snapshot.py`, with a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 11: Read `S/refs/apply.md` against `apply.py`, `journal.py` and `readycheck.py` and fix every disagreement

Depends on: Task 10

Edit `S/refs/apply.md`. Code to read: `S/scripts/lib/apply.py`, `journal.py`, `readycheck.py`, `writeplan.py`. Rows this task owns: B3 (`apply.md:18`, the rule on `approved`: a row an earlier run verified is read again, `already-correct` if still approved and `drift` if not, and a settled row is never written again, `apply.py:477-488, 449-458, 434-448`), B13 (`apply.md:9`: the Status is also written over `Backlog` and "two rulings are the only exceptions" is repeated after the `Backlog` case; `writeplan.py:405-410`, `apply.py:208-216`), IA-D33 to IA-D35 (`apply.md:10, 18, 24, 28-29`: `approved` needs the label's event time and GitHub's clock; a 403 or 404 on a write reads as `restricted`; a timed-out write is re-read and never repeated; the four failed-before-call cases; the target iteration; `E-ITER-WRITE-FAILED` wins over `E-ITER-WRITE-DRIFT`). Run the independent read of the Constraints on `S/refs/apply.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `apply.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/apply.md` states the repeat-run read of a verified row, the Status over `Backlog` exception with one exception list, and the `approved`, `restricted`, timed-out write, failed-before-call and error precedence rules as `apply.py` implements them.
- The ledger section for `apply.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 12: Read `S/refs/approve.md` against `live.py`, `writeplan.py`, `brief.py` and `rulings.py` and fix every disagreement

Depends on: Task 11

Edit `S/refs/approve.md`. Code to read: `S/scripts/lib/live.py`, `writeplan.py`, `brief.py`, `rulings.py`, `review.py`, the approval verbs in `S/scripts/iterplan.py` (near `iterplan.py:1770-1780`). Rows this task owns: B2 (`approve.md:10`, step 4: the `E-ITER-REVIEW-CAP` wait needs an unresolved `safety`, `data-loss` or `missing-requirement` row, and an unreadable row also counts as strictest kind; `review.py:23-28, 233-268`; `SKILL.md:113` already says it), B15 (`approve.md:7`: "the message lists each difference" is false; the printed line carries the count and the first difference and the full list goes to the receipt and `live/<stamp>.json`), IA-D40 (links ledger rows also count at the cap). Run the independent read of the Constraints on `S/refs/approve.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `approve.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/approve.md` states the unreadable-row rule of the review cap, which ledger rows count at the cap, and what the drift message prints and where the full list goes, as the code does.
- The ledger section for `approve.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 13: Read `S/refs/publish.md`, `S/refs/handoffs.md` and `S/refs/refresh.md` against `iterplan.py` and `state.py` and fix every disagreement

Depends on: Task 12

Edit the three refs. Code to read: the not-built verbs and `_main` in `S/scripts/iterplan.py`, `S/scripts/lib/state.py`, and for `handoffs.md` the plan hash code that reads the handoff folder. Row this task owns: IA-D40 (`handoffs.md:9`: any file already under `handoff/` joins the plan hash). Run one independent read per ref of the Constraints, fix, repeat, three reads at most per ref. Add phrases with paired negatives to `REF_PHRASES` under each ref's key for each condition added. Append one ledger section per ref. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/handoffs.md` states which files under `handoff/` join the plan hash; each of the three refs matches the code of the verb or state it names.
- The ledger has one section each for `publish.md`, `handoffs.md` and `refresh.md` recording each independent read's disagreement count and the changes; the last read of each reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

## Task 14: Read `S/refs/return-contract.md` against `closeout.py` and the result template and fix every disagreement

Depends on: Task 13

Edit `S/refs/return-contract.md`. Code to read: `S/scripts/lib/closeout.py`, the result template under `S/templates/`, `status` and `_main` in `S/scripts/iterplan.py`. Rows this task owns: B1 (`return-contract.md:7`, Close step 1: the escalation list names only the first unended wave and the unbuilt waves; the code also lists the wave 10 approval wait, unresolved blocking review rows, each failed, interrupted, drifted or restricted write, each story the watcher would skip, and the board counts when any is not clean; `closeout.py:222-257`), IA-D25 and IA-D26 (`return-contract.md:21, 3, 27`: the `board` count mapping is not stated, `drift` and `failed` both count as `mismatches`, `left-alone` and `intent` count nowhere; the exit codes and fixed `next` texts of `status --stop` are not stated). Run the independent read of the Constraints on `S/refs/return-contract.md`, fix, repeat. Pin the sentence that the wait codes print no block (the verification's mutation M15 was not caught) and every added condition with a phrase and a paired negative under the `return-contract.md` key of `REF_PHRASES`, or in `tests/skills/test_iteration_plan_return_contract.py` where that file holds the check. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/return-contract.md` lists every escalation `closeout.py` raises in Close step 1, the board count mapping, and the exit codes and next texts of `status --stop`.
- Removing the "wait codes print no block" sentence from a copy of the ref fails a test.
- The ledger section for `return-contract.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
- No `.py` file outside `tests/` changed.

## Phase 5: `SKILL.md`, error table, command, user guide

## Task 15: Read the `SKILL.md` code-behaviour sentences and error table against every raise site and fix every disagreement

Depends on: Task 14

Edit `S/SKILL.md`, `S/data/error-codes.json` (the same edit in the `SKILL.md` table, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, and the design copies where they state the same row. Code to read: every raise site of each error code in `S/scripts/` (grep the code name), `S/scripts/lib/closeout.py`, `S/scripts/iterplan.py`, `S/scripts/lib/intake.py`, `writeplan.py`, `apply.py`. Rows this task owns: B12 (`E-ITER-REPO-RENAMED` is raised only in `read_repositories`, wave 0, not "0, 10, 11"; `E-ITER-PROJECT-FIELD` is raised when the Project does not resolve or the Iteration field is absent, and a missing Status, Pipeline or Approved field only makes a repository not watcher-ready; `E-ITER-GH-AUTH` checks only `gh auth status`; `E-ITER-USAGE` exit 2 is for a usage error, while a bad table or key prints that code with exit 1; `iterplan.py:309-317`, `intake.py:105-112, 154, 190, 53-59`), B13 (`SKILL.md:15, 50, 179` and command `:71`: "a value already set is never overwritten" is false for Status over `Backlog`), B16 (`SKILL.md:28` and the Term rows: `status --run` stdout carries `wave=` and `next=`, and "Resume at wave N (reason)" is only inside `status/<stamp>.md`; `SKILL.md:119`: the block is printed for a plain `status --run` too), `docs/user-guide/commands.md:505` (the Output line names the default run root), IA-D2 (`SKILL.md:51`: the defaults `iteration-clickup` and `pr-submit` are hard-coded in `config.py:23-24`), IA-D4 and IA-D7 (`SKILL.md:119`, command `:40`, guide `:491`: `--status` writes `status/<stamp>.md` and tightens permissions on every open, so "read-only" is wrong), IA-D11 to IA-D23 (the wave and "when" cell of `E-ITER-REPO-REFUSED`, `RUN-NOT-FOUND`, `SNAPSHOT-COUNT`, `OVERWRITE-REFUSED`, `LIVE-STALE`, `REVIEW-STALE`, `APPROVAL-REFUSED`, `APPROVAL-STALE`, `RUN-LOCKED` and `GH-READ`; the review-cap wait bullet at `SKILL.md:113` omits `apply --approved`; the `ruling approve` bullet at `SKILL.md:49` omits six refusals), IA-D36 (`SKILL.md:39` and command `:34-37`: more preflight refusals; `--take-over` puts unfinished jobs back to stubs). Run the independent read of the Constraints on `S/SKILL.md` (the whole error table with every raise site of the 38 codes, and the sentences that state a code behaviour), fix, repeat; the command and user guide rows are read in the same pass. Add phrases with paired negatives to `SKILL_PHRASES` and the command test for each added condition. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- Every error row of `S/SKILL.md` and `S/data/error-codes.json` has a wave and "when" cell that matches its raise sites, the two tables still agree both ways, and the code count stays the number of rows.
- `S/SKILL.md`, the command and the user guide no longer call a set value never overwritten without the Status over `Backlog` exception, no longer call `--status` read-only, state what `status --run` prints and where the resume line lives, and name the default run root in the user guide Output line.
- The ledger section for `SKILL.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py -q` passes; `tests/docs` passes.
- No `.py` file outside `tests/` changed.

## Phase 6: Tests that cannot miss a dropped condition

## Task 16: Probe the changed rows by mutation and record what each new phrase catches

Depends on: Task 15

Add a mutation probe script under `.dev/brainstorms/20261209-iteration-planning-skill/probe-i2d/` that works on a scratch copy of the changed files outside the skill folder (backups kept in a temporary folder outside the tree, never as `<file>.orig` inside the skill folder), removes one added phrase or sentence per mutation (including the default run root sentence of `S/refs/intake.md` and the wait-codes sentence of `S/refs/return-contract.md`, the two mutations the verifier found not caught), runs the test meant to catch it and records caught or not caught. Fix any phrase the probe shows is not caught by adding or tightening its key phrase and paired negative in `tests/skills/test_iteration_plan_protocol.py` or `tests/skills/test_iteration_plan_return_contract.py`. Compare every mutated file byte for byte with the commit afterwards.

Acceptance criteria:
- The probe output lists each mutation, the test that caught it, and a final line stating the changed files equal the working tree byte for byte; the default run root and wait-codes mutations are both caught.
- Every mutation that the first run did not catch has a tightened phrase and a paired negative, and a second run of the probe catches it.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q` passes and no `.orig` or backup file is left in the skill folder.

## Phase 7: Wrap-up

## Task 17: Run the gates and fill the result file

Depends on: Task 16

Run `make sync-dev` then `make verify-sync`, `make lint-architecture`, `uv run --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/`, and `uv run pytest` over `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/iteration_plan`, `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py` and `tests/docs`; save each log under `./artifacts/` in this package (for example `./artifacts/t17-full.log`). Check that the eight ClickUp names import from the protocol test. Run a sweep for size limits over `S/`, the command, the two protocol tests and the design (line caps, file-count caps, `MAX_`, "at most N lines or files") and record it. Set the ledger first line to `Status: complete`. Fill `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2d.md` (stub first, then fill): per ref what changed and the disagreement count of each independent read, the open questions for the design owner (the nine of `result-build-i2c.md` carried forward, plus M-3, M-4 and M-5 of the verification each checked against the code first, plus any question the tasks wrote), test and lint output, the probe list, deviations with reasons, and what is not verified.

Acceptance criteria:
- The saved logs show `make verify-sync` passing, `make lint-architecture` with no errors, ruff check and format check passing at 0.15.20, and the listed test files passing; the eight ClickUp names import.
- `git diff --name-only` for the work lists no path under `.claude/` and no `.py` file outside `tests/`; `.dev/tasks` is staged.
- The size-limit sweep finds no new limit on the skill.
- `drift-sweep-i2d.md` starts with `Status: complete` and holds a section for every ref and for `SKILL.md`; `result-build-i2d.md` holds no `TODO` marker and every section the stub listed.
