---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-buildI2ERequest-20261215-214625
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# Increment I-2e of the iteration planning skill: fix the 33 sentences the third verification found, and read each fixed ref again until a read finds none

Source: ./source.md
Goal: Every rule table, rule sentence and told sentence of the sixteen refs, `SKILL.md` with its error table, the command and the user guide section that the third verification found wrong or incomplete now states what the code enforces, and for every edited text the last independent read came after the last edit and found no Blocking disagreement (or the five-reads exception is written down).

## Constraints

- `S` below means `src/superclaude/skills/sc-iteration-plan-protocol`. The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md` (a stub exists, first line `Status: STUB`). The verification is `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-3.md` (sections 2, 7 and 8). The brief is `.dev/brainstorms/20261209-iteration-planning-skill/build-i2e-brief.md`; where it differs from this plan, the brief wins.
- Fix the TEXT, never the code. Editable: the refs under `S/refs/`, `S/SKILL.md`, `S/data/error-codes.json` (every error-row edit is made in the `SKILL.md` table and in the JSON together, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, the two design copies `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (patched in place by hand, only where a sentence there states what the text now corrects), and tests. The only Python files that may change are tests. If a text disagrees with code that looks wrong against the design, change neither and put the question in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` under the heading "Open code questions for the design owner".
- A cited line of the verification is a lead, not a fact. Each task re-reads the cited code lines itself, records in the ledger whether the item holds, and fixes only what holds. A report that does not hold is recorded with the reason and left alone. A statement the code does not show is deleted or written as "not stated", never guessed. A claim about a message, exit code or wave is read at the raise site, not copied from another ref.
- No size number anywhere as a limit. A count may appear only as a measured fact. Where a value lives in `S/data/*.json` or in a code constant, name the key or the constant and never copy the number. "Three review rounds" stays (it is the review engine's own cap).
- The independent read loop, which every task that edits a text runs. Edit the text. Then spawn a fresh read-only `reflect-reviewer` agent (a new agent for every read, never a continued one). Its prompt names only the file to read and the code files and functions the file names, and asks it to read every row, cell and sentence against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file (mark an omission COMPLETE-CLAIMING when the text reads as the whole rule; give text line, code line and what is wrong; say what it compared and found equal). The prompt never holds the task's notes, the verification's tables, earlier reads or a list of what changed. Wording that changes no condition is a note. The task re-reads the code line itself for each reported disagreement and fixes the text of each one that holds. Any edit of the text after a read, however small, means a new fresh read. The text is done only when its latest read came after its latest edit and reported no Blocking disagreement. Do not stop at three reads if the last read still finds one; stop only when a read finds none, or when five reads in a row each still find some, and then write down exactly what is left and why. The reader prompt files are saved next to the ledger entries' evidence under `./artifacts/` of this package.
- Ledger entry per text, appended stub-first to the ledger: the text, the code read, then one line per event in order ("edit", "read k: sha256 of the file the reader was given, N disagreements reported, H held" (M2) with each held one as text line, code line, what the text said, what the code does, what changed), a mark on the read that was last, and what is left. The first line of the ledger changes from `Status: STUB` to `Status: complete` only in the last task that appends to it. A text edit forced after Task 11 (by a failing test or sweep in Task 12 or Task 13) reopens the read loop for that text and the ledger entry before that task finishes (M6).
- A task that changes or removes a sentence that a test pins updates that pin in the same task (the pinned phrase lists and their paired negatives keep failing when the phrase is removed) and runs the file's tests before it finishes. The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write; never write to GitHub except pushing the branch. Never stage anything under `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Do not edit a finished plan package or the I-2d package. Plain English, no em dashes, no wide dashes in the skill text. `uv run` only; ruff is pinned at 0.15.20.

## Phase 1: Fix and read the refs that hold the rule tables

## Task 1: Fix `S/refs/map.md` (F1, F2, F3 and the approver-only list) and read it until a read finds none

Edit `S/refs/map.md` against `S/scripts/lib/mapcheck.py` (every `map_N` function and the runner), `workmap.py`, `rulings.py`, `assignment.py`, `state.py` and the `build map` and `check map` verbs of `S/scripts/iterplan.py` (`Ctx.config`, lines near 190 to 204). Items to re-read and fix where they hold:

- Line 57, a session `dependency` ruling "adds a hard edge that lanes and start lines use": the edge is added only when the ruling value fully matches the key form held at `workmap.py:33`, and any other value is ignored without a message (`workmap.py:665-667`); `S/refs/select.md:5` already says so. In the same sentence the approver-only ruling list omits `include`, `move` and `theme-owner`; read the whole sentence against `rulings.py` and make it match.
- Line 65 Stops: after the three codes it says no code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`; `build map` and `check map` can also stop with `E-ITER-RUN-NOT-FOUND` (no `config.lock.json`, exit 2), `E-ITER-CONFIG-INVALID`, `E-ITER-USAGE` for a missing `--run`, and exit 1 with `E-ITER-USAGE` for a table refusal. Read the raise sites and write the list from the code, comparing with the list at `S/refs/select.md:47`.
- Line 44, MAP-17: "a text the build shortened on purpose is exempt" must say the exemption is a fixed set of exact texts (`mapcheck.py:362-402`: issue references with a long title, the iteration name, the carry-over `remaining` and `why` notes, the left-out `detail`, plus the fenced `...` before its closing sign), and that another text the build shortens is not exempt.

Acceptance criteria:
- `S/refs/map.md` states each of the four items above as the code at the named lines does, and the ledger holds a `map.md` section with the code read, the order of events and each item marked held or not held with the reason.
- The ledger section shows that the last independent read came after the last edit of `S/refs/map.md` and reported no Blocking disagreement, or that five reads in a row each still reported some, with what is left and why. The count of every read is listed in order.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes after the pins that this task changed were updated in the same task; a pinned phrase removed from a copy of the ref still fails the test meant to catch it.
- `S/refs/map.md` holds no number written as a limit and no wide dash.

## Task 2: Fix `S/refs/select.md` (the stops sentence and rule 8) and read it until a read finds none

Edit `S/refs/select.md` against `S/scripts/lib/selection.py`, `rulings.py`, `writeplan.py`, `S/data/vocabulary.json`, `state.py`, `config.py` and the `select` verb and the shared run opening of `S/scripts/iterplan.py`. Items to re-read and fix where they hold:

- Line 47: a `config.lock.json` that parses but fails validation is `E-ITER-CONFIG-INVALID` (exit 2), not `E-ITER-RUN-NOT-FOUND`; a run table with a wrong header gives exit 1 with `E-ITER-USAGE`. Read the shared opening and make the whole Stops sentence complete against it.
- Rule 8 (line 20): a sub-issue counts only when its state is exactly `open`; a child unknown to `keys.tsv` and the live read is not counted, while `S/refs/map.md` MAP-2 treats unknown as open. Read `selection.py` and write the rule as the code enforces it, and say plainly where MAP-2 differs (the verification's open code question, to be carried to the result file by Task 13, not fixed).

Acceptance criteria:
- `S/refs/select.md` states both items as the code does, and the ledger holds a `select.md` section with each item marked held or not held with the reason.
- The ledger section shows the last independent read of `S/refs/select.md` came after its last edit and reported no Blocking disagreement (or the five-reads exception with what is left).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, including `test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code`, with any pin this task changed updated and still failing when its phrase is removed.

Depends on: Task 1

## Task 3: Fix `S/refs/review.md` and `S/refs/cards.md` (F4, F12 and the smaller items) and read each until a read finds none

Edit `S/refs/review.md` and `S/refs/cards.md` against `S/scripts/lib/review.py`, `qa.py`, `workers.py`, `brief.py`, `cards.py`, `gh.py`, `S/data/thresholds.json` and the `check`, `prepare` and review verbs of `S/scripts/iterplan.py`. Items to re-read and fix where they hold:

- F4: `S/refs/review.md:9` says a report that fails `check qa` gets one replacement reviewer and a second failure is `E-ITER-WORKER-STALLED`. The review path stalls whenever two worker ids have ever held the stub (`iterplan.py:2055-2060`, `workers.py:636-642`, `worker_ids_for`) and never looks for a `replaced` row, so after `prepare qa --rebuild` or `worker --take-over` the first failed `check qa` stalls with no replacement. `S/refs/cards.md:17`, "a restart after `--take-over` does not use up the one replacement", is true for the cards path (`failed_jobs_stall`, `workers.py:588-595`, which reads the `replaced` row) and false for the review path. Each sentence must say which path it is about.
- F12: `S/refs/cards.md:25` Stops omits `E-ITER-GH-READ` (exit 3): wave 2 `prepare` reads every issue's comments from GitHub (`cards.py:62-75`, `iterplan.py:969`) and a failed read after its retries is that code. Read the raise inside `gh.py` as well.
- `S/refs/review.md:5`: `prepare qa` is also stale when no ok `plan-writes` receipt exists though `apply-plan.tsv` is present, or when there is no live read.
- `S/refs/review.md:19`: the rows named in the wait line include `resolved_check` rows; `brief` lists only plan rows (`brief.py:272-281`) while a `links:<id>` token is accepted by `ruling approve` (`review.py:365-386`).
- `S/refs/cards.md:5`: a project copy of the worker agent is also refused when neither the user-level nor the shipped copy exists (`workers.py:177-188`).

Acceptance criteria:
- Both refs state each item as the code does, and the ledger holds a section for `review.md` and one for `cards.md`, each with the code read, the order of events and each item marked held or not held with the reason.
- For each of the two refs the ledger shows the last independent read came after the last edit of that ref and reported no Blocking disagreement (or the five-reads exception with what is left); the count of every read is listed in order.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes with every pin this task changed updated; the phrase that states the F4 distinction between the review path and the cards path is a pinned condition with a paired negative.

Depends on: Task 1

## Task 4: Fix `S/refs/links.md` (the signal boundary rules) and read it until a read finds none

Edit `S/refs/links.md` against `S/scripts/lib/links.py`, `intake.py` and `gh.py`. Line 5 lists the signals that make a candidate pair but does not give the boundary rules for the key signal and the `#<n>` signal (not after a word character, not before a digit). Read the matching functions of `links.py` and write the boundary rules from the code; name the constant that holds each minimum length rather than writing a number as a limit.

Acceptance criteria:
- `S/refs/links.md` line 5 states the boundary rules as `links.py` enforces them, and the ledger holds a `links.md` section with the item marked held or not held with the reason.
- The ledger section shows the last independent read of the whole of `S/refs/links.md` came after its last edit and reported no Blocking disagreement (or the five-reads exception with what is left).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes with any changed pin updated.

Depends on: Task 1

## Task 5: Fix `S/refs/intake.md` (F10 and the two config and amend items) and read it until a read finds none

Edit `S/refs/intake.md` against `S/scripts/lib/intake.py`, `config.py`, `state.py` and the `intake` verb of `S/scripts/iterplan.py`. Items to re-read and fix where they hold:

- F10, line 11: the answer `unknown` is described as "when there is no daily branch, no list file exists there, or a list could not be read and the id is on none of the others", and `no` "when the writer's account is not a user, or every list was read and the id is on none". In `intake.py:366-372` a writer who is not a `User` is `no` before the daily branch is looked at, so "no daily branch" with a non-user writer is `no`. A failed folder listing that is not a 404 is not wrapped (`intake.py:366-407`) and stops intake with `E-ITER-GH-READ` (exit 3); read the code yourself and state it.
- Line 5: the sentence ending "The rest are in `lib/config.py`" reads as the whole list of config refusals while the loader refuses more (not a regular file, invalid JSON, writer not a person id, a capability no person holds, area owner not active, feature id `other` reserved, a theme in two features, task id collisions, handoff roles, ranges). Either list every refusal the loader raises, grouped by kind and read from `config.py`, or say plainly that the list is not complete and name the function that holds the rest; a list that claims to be the whole rule must be the whole rule.
- Line 28: `E-ITER-RULING-INVALID` can stop `intake --amend` through `rulings.add`.

Acceptance criteria:
- `S/refs/intake.md` states each item as the code does, and the ledger holds an `intake.md` section with each item marked held or not held with the reason.
- The ledger section shows the last independent read of `S/refs/intake.md` came after its last edit and reported no Blocking disagreement (or the five-reads exception with what is left).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes with any changed pin updated (the pinned sentences "The rest are in `lib/config.py`" and the default run root sentence are checked first).

Depends on: Task 1

## Task 6: Fix `S/refs/approve.md` and `S/refs/apply.md` (three reader items) and read each until a read finds none

Edit `S/refs/approve.md` and `S/refs/apply.md` against `S/scripts/lib/live.py`, `writeplan.py`, `brief.py`, `rulings.py`, `review.py`, `apply.py`, `journal.py`, `readycheck.py`, `gh.py` and the approval and apply verbs of `S/scripts/iterplan.py`. Items to re-read and fix where they hold:

- `S/refs/approve.md:7`: "an issue opened since the snapshot also counts as a difference" holds only for issues of in-scope repositories (`live.py:253-257`); a planned key missing from the earlier read is also a difference, unless a `move` ruling added it.
- `S/refs/apply.md:20 and 30`: a story with an open or unreadable blocker list gets the word `blocked` and is listed as skipped by the watcher, and `ready-check` exits 1 for it (`readycheck.py:192-193`).
- `S/refs/apply.md:35`: the not-written list omits the unbuilt verbs `prs` and `prepare place`.

Acceptance criteria:
- Both refs state each item as the code does, and the ledger holds an `approve.md` section and an `apply.md` section, each with the code read, the order of events and each item marked held or not held with the reason.
- For each of the two refs the ledger shows the last independent read came after the last edit of that ref and reported no Blocking disagreement (or the five-reads exception with what is left).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes with any changed pin updated.

Depends on: Task 1

## Task 7: Fix `S/refs/return-contract.md`, `S/refs/publish.md`, `S/refs/handoffs.md` and `S/refs/refresh.md` (F6, F7 and two reader items) and read each until a read finds none

Edit the four refs against `S/scripts/lib/closeout.py`, the result template under `S/templates/`, `S/scripts/iterplan.py` (the `status` verb, the close path and the not-built verbs), `S/scripts/lib/state.py` and `config.py`. Items to re-read and fix where they hold:

- F6, `S/refs/return-contract.md:7-9` Close steps 2 and 3 say the ClickUp line, then `result.md` written, then `record.md` flipped, then `result.md` written again; the first `result.md` is written before `closeout.close()` appends the ClickUp line and flips `record.md` (`iterplan.py:2527-2536`, `closeout.py:478-490`). The final files are the same; only the order differs.
- F7, `S/refs/handoffs.md:7` and `S/refs/refresh.md:9`: "a stopped run gives the code of its stop, exit 4" is true only when this session holds the lock; `hold` (`state.py:179-192`) checks the lock first and the stopped state last, so a stopped run that another session holds, or that has no lock, gives `E-ITER-RUN-LOCKED`.
- `S/refs/publish.md:10` and `S/refs/return-contract.md:8`: the accepted skill name is `none` or the pattern the loader holds; anything else is `E-ITER-CONFIG-INVALID`. Name the pattern from the code as text.
- `S/refs/return-contract.md:3`: a stop before any run also has `outcome: stopped`, `published` null and `stop` set.

Acceptance criteria:
- The four refs state each item as the code does, and the ledger holds one section per ref (`return-contract.md`, `publish.md`, `handoffs.md`, `refresh.md`), each with the code read, the order of events and each item marked held or not held with the reason.
- For each of the four refs the ledger shows the last independent read came after the last edit of that ref and reported no Blocking disagreement (or the five-reads exception with what is left); a ref with no finding that is not edited needs no read.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q` passes with any changed pin updated, including the pinned wait sentence of `S/refs/return-contract.md`.

Depends on: Task 1

## Phase 2: Fix and read SKILL.md, the error table, the command and the guide

## Task 8: Fix `S/SKILL.md` and `S/data/error-codes.json` (F5, F11, F13 and the reader and small items) and read the whole file until a read finds none

Edit the `SKILL.md` error table and the matching rows of `S/data/error-codes.json` together, against every raise site of each code in `S/scripts/` (grep the code name), `S/scripts/lib/closeout.py`, `S/scripts/iterplan.py`, `lib/gh.py`, `lib/apply.py`, `lib/workers.py`, `lib/state.py` and `branches.py`. Items to re-read and fix where they hold:

- F5, line 161: `E-ITER-KIND-NOT-APPROVED` "inside an `apply` row the guard can also give it when the approval line drops `approved`" describes a case `apply --approved` cannot produce (`apply.py:103-114`, `:1065-1085`); the cause "the plan holds a write kind this version does not run (a blocked-by kind)" is unreachable from a plan this version builds, and the row must say so as the three rows that say no code raises them do. Line 160, `E-ITER-NOT-APPROVED` "inside an `apply` row the guard can also give it": `check_approved` already ran, so the guard cannot give it today; same kind. Write the row from the code: the approval drops rows of a kind it did not approve before any row runs (`filtered`, `apply.py:103-114`, `:1065-1085`), so no such row reaches the guard in `gh.py`, and a plan this version builds holds no blocked-by write kind (M5). `S/refs/apply.md:7` and `:18` already state this correctly and are not edited for F5.
- F11, lines 128 and 146: `worker --end-check --wave N` has no wave check (`workers.py:478-481`, `iterplan.py:849-852`), so a wave with no start record gives `E-ITER-WORKER-STALLED` (exit 4), not `E-ITER-RUN-NOT-FOUND` (exit 2); the wave cell of `E-ITER-WORKER-STALLED` must name those waves for the end check and the `E-ITER-RUN-NOT-FOUND` cell must not claim the end check is refused for its wave.
- F4, `S/SKILL.md:47` (and the `E-ITER-WORKER-STALLED` row): "a job the end check of the wave rejects gets one replacement worker; a second failure of the same stub stops the run" is the F4 claim of Task 3. Read `iterplan.py:2055-2060`, `workers.py:588-595` and `:636-642` yourself and say which path (review or cards) each sentence is about (M4).
- F13, line 145: `E-ITER-OVERWRITE-REFUSED` "an installed file hash changed" omits the team file (`install_hashes`, `state.py:663-678`).
- Line 134: `E-ITER-REPO-REFUSED` is also raised for the `{owner}/{repo}` placeholder, a host name, any argument with "orca", `gh api` field flags, a GraphQL mutation, a missing or duplicate `--repo`, a write input file outside the run's `tmp/`, and an Approved write not made by `set_approved()`; line 142: the board-item spill is also raised by `apply`'s own board reads (inside a row it is journaled `failed`; outside a row it stops the verb with exit 3; `status` writes it into the report and exits 0); line 131: two internal-argument guards in `gh.py:108` and `branches.py:86` also raise `E-ITER-CONFIG-INVALID` and no verb reaches them with user input.
- Lines 162 and 163: a drifted `iteration` row also trips the count rule, so the commonest drift ends as `E-ITER-WRITE-FAILED`, never `-DRIFT`, and the `E-ITER-WRITE-DRIFT` cell does not say the count rule can take over; the same cell omits the repeat-run and watcher-piece drift cases (`apply.py:434-458`, `:476-488`), which `S/refs/apply.md:10` states, so the cell points to that ref in one line.
- Line 127: `E-ITER-NOT-A-PERSON-SESSION` is raised by the command file (`src/superclaude/commands/iteration-plan.md`, "Started as a worker: stop with `E-ITER-NOT-A-PERSON-SESSION`"), not by the driver; the row says so.

Acceptance criteria:
- `S/SKILL.md` and `S/data/error-codes.json` carry the same text in every edited row, each item states the code as the raise sites do, and the ledger holds a `SKILL.md and error table` section with each item marked held or not held with the reason.
- The ledger shows the last independent reads of `S/SKILL.md` (read in parts by fresh readers, the error rows split among them, and the text outside the table read too) came after the last edit of `S/SKILL.md` and `S/data/error-codes.json` and reported no Blocking disagreement (or the five-reads exception with what is left); the count of every read is listed in order.
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes including `test_every_error_code_is_in_the_skill_table_and_the_data_and_the_reverse`, with every changed pin updated.

Depends on: Task 6, Task 7

## Task 9: Fix the command, the user guide section and the design copies (F8, F9) and read each until a read finds none

Edit `src/superclaude/commands/iteration-plan.md` and `docs/user-guide/commands.md` against `S/scripts/lib/state.py`, `S/scripts/lib/workers.py`, `S/scripts/iterplan.py` and `S/scripts/lib/review.py`. Items to re-read and fix where they hold:

- F8, command line 38 and guide line 489: an `--amend-config` edit that changes no value "loads nothing and moves no baseline, so the next worker wave stops the run". The baseline is first recorded when the first worker wave starts (`state.py:687-691`, `check_install` returns at once when no baseline exists; `workers.py:256-263`), so before wave 2 the edited file simply becomes the baseline and nothing stops; the sentence is true only after an earlier worker wave.
- F9, guide line 469: "the line must name every open Decision row" for `accept-findings <target>:<ledger id>` holds for the plan review only; for a links row at its cap only the tokens named are checked (`iterplan.py:2294-2308`, `review.py:365-386`). `S/SKILL.md` already does not make the wider claim.
- Patch the same sentences in `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` where they state them, by hand. A design copy that holds neither sentence is not edited and the ledger says so; a design copy that is patched gets the independent read loop like the other texts (M3).

Acceptance criteria:
- The command and the guide section state both items as the code does, the design copies agree wherever they restate them, and the ledger holds a `command and user guide` section with each item marked held or not held with the reason.
- The ledger shows the last independent read of the command and the last independent read of the guide section came after the last edit of each and reported no Blocking disagreement (or the five-reads exception with what is left).
- Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:38
- `uv run pytest tests/commands/test_iteration_plan_command.py -q` passes with every changed pin updated.

Depends on: Task 8

## Phase 3: Pin the corrected sentences in the tests

## Task 10: Pin every corrected condition in the three doc test files with a paired negative

Edit `tests/skills/test_iteration_plan_protocol.py` (`REF_PHRASES`, `SKILL_PHRASES`, `MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES` and the error-table both-ways test), `tests/commands/test_iteration_plan_command.py` (`CORRECTED_SENTENCES`, `COMMAND_ONLY_SENTENCES`, `GUIDE_ONLY_SENTENCES`) and `tests/skills/test_iteration_plan_return_contract.py`. For each item of Tasks 1 to 9 that the ledger marks held and changed, add a key phrase that states the condition (not a word that stays when the condition is dropped), found in the final text, with a paired negative that removes the phrase from a copy and expects the check to fail. The tests change; the refs, `SKILL.md`, the command and the guide do not (if a phrase cannot be pinned as written, the test is adjusted, and the text is edited only through a new read per the loop rule). Do not add the wave-and-exit-against-code test of the verification's M2, and do not add pins for the 11 older unpinned sentences of its section 3 (outside this increment); both are named as not done in the result file.

Acceptance criteria:
- Every held and changed item has a pinned phrase with a paired negative; a script that removes each new phrase from a scratch copy of the skill folder, one per run, and runs the protocol test files shows each removal caught by a failing test, and its log is saved under `./artifacts/t10-pin-probe.log` (the scratch copy lives outside the repository and every file of it is compared with the working tree afterwards; no backup file is left in the skill folder).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
- The eight ClickUp names are still defined in `tests/skills/test_iteration_plan_protocol.py` and import with the same meaning, checked by an import line saved in `./artifacts/t10-clickup-names.log`.
- `uv run --with ruff==0.15.20 ruff check tests/` and `uv run --with ruff==0.15.20 ruff format --check tests/` pass.

Depends on: Task 9

## Phase 4: Final reads, repository checks and the result file

## Task 11: Confirm for every edited text that its last read follows its last edit, and read again any that was edited after its last read

List every text edited by Tasks 1 to 10 (refs, `SKILL.md`, the JSON, the command, the guide section, the design copies) taking the list from `git diff --name-only 5459518ef`, and compare the sha256 of its final file with the sha256 that the ledger records for the file its last reader was given (M2); a different hash means it was edited after that read. Run one more fresh independent read of every edited text, whether or not it was edited after its last read (M1). For each text edited after its last read (by a test change, a design patch or any other step) run the independent read loop again until a read finds none. Append a `Final order of events` section to the ledger with one line per edited text: last edit, last read, number of disagreements in that last read; then change the first line of the ledger to `Status: complete`.

Acceptance criteria:
- The ledger ends with the `Final order of events` section listing every edited text with its last edit before its last read and the last read's count, and its first line reads `Status: complete`.
- Every edited ref has a last read with no Blocking disagreement, or a written five-reads exception naming what is left and why; no text is listed whose last read precedes its last edit.
- `git diff --name-only 5459518ef` lists no path under `.claude/` and no `.py` file outside `tests/`.

Depends on: Task 10

## Task 12: Run the repository checks and the tests and save the logs

Run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/`, then `uv run pytest` on `tests/skills/test_worker_contract.py`, `tests/skills/test_turn_end_marker.py`, `tests/skills/test_iteration_plan_protocol.py`, `tests/skills/test_iteration_plan_return_contract.py`, `tests/commands/test_iteration_plan_command.py`, `tests/skills/iteration_plan`, `tests/hooks/test_iterplan_guard_lists.py`, `tests/hooks/test_iterplan_worker_guard.py` and `tests/docs`. For every failure, run the same test on the base commit `5459518ef` (in a scratch checkout outside the repository) and record whether it also fails there. Run a sweep for size limits (line caps, file-count caps, `MAX_`, "at most N lines or files") over the skill folder, the command, the two protocol tests and the design, and over the lines this increment added.

Acceptance criteria:
- Logs for each command are saved under `./artifacts/` (`t12-sync-verify.log`, `t12-lint-architecture.log`, `t12-ruff.log`, `t12-tests.log`, `t12-size-sweep.log`), each with its exit code, and every failure is named with whether it also fails on the base commit.
- The sweep shows no size number written as a limit in the lines this increment added.
- `git status --short` shows nothing under `.claude/` staged, and `.dev/tasks` is staged (`git add .dev/tasks`).

Depends on: Task 11

## Task 13: Fill `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md`

Fill the result file (a stub exists, with placeholder markers for each section) section by section from the ledger and the logs: where it is; per ref, what changed and the number of disagreements each independent read found, in order, with the last read marked; the three smaller items; the tests kept or added; the test and lint output with the failures named; the open code questions of the verification's section 8 (the six new ones, each re-checked against the code, and the builder's 24 of `result-build-i2d.md` carried over and marked as carried, with question 14 answered as keep) plus the two items of Task 2 and Task 8 that name a code difference; deviations with reasons; and what is not verified (including the M2 test and the 11 older unpinned sentences not done, and the code comments at `state.py:597, 947`, `qa.py:85`, `iterplan.py:2500` and `review.py:6, 400` that are code, not text). The words "pushed" and "committed" are not written in it, except in the one line Task 14 writes after the push (B1).

Acceptance criteria:
- `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` holds no placeholder marker, its first status line reads `Status: complete` for the work of this plan, and each ref with a finding has its read counts in order with the last read marked.
- The open code questions section lists every question with the code line it rests on, and no code file outside `tests/` was changed.
- The file holds no em dash, no size number written as a limit and neither of the words "pushed" and "committed" anywhere except in the one line Task 14 writes after the push (B1).

Depends on: Task 12

## Task 14: Commit and push the branch, then write the commit id into the result file

Stage `.dev/tasks` (`git add .dev/tasks`), the new or changed files of this increment under `.dev/brainstorms/20261209-iteration-planning-skill/` (the request, brief, verification copy, ledger, result file and the files under the probe folder, if any), and every changed file under `src/`, `docs/` and `tests/`; never stage anything under `.claude/`. Commit with a conventional message that starts `fix(iteration-plan): I-2e` and ends with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`. Push the branch `clayphi/iteration-plan-build-i2` to `origin` with a normal push (no force, no pull request, no GitHub write of any other kind, no link flags). After the push has happened, write the commit id into `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` (a line near the top that gives the pushed commit id and the branch), then commit and push that one file change in a second small commit whose id the result file does not need to name. (B1)

Acceptance criteria:
- The commit that holds the work is an ancestor of the tip that `git ls-remote origin clayphi/iteration-plan-build-i2` shows.
- `git diff --name-only 5459518ef..HEAD` lists no path under `.claude/`.
- The result file names the commit id only after the push.

Depends on: Task 13
