541080c72f3dc45907cf31cc8c3d9fca4e25e06d
Review one task for spec compliance.

Task brief: ## Task 2: Fix `S/refs/select.md` (the stops sentence and rule 8) and read it until a read finds none

Edit `S/refs/select.md` against `S/scripts/lib/selection.py`, `rulings.py`, `writeplan.py`, `S/data/vocabulary.json`, `state.py`, `config.py` and the `select` verb and the shared run opening of `S/scripts/iterplan.py`. Items to re-read and fix where they hold:

- Line 47: a `config.lock.json` that parses but fails validation is `E-ITER-CONFIG-INVALID` (exit 2), not `E-ITER-RUN-NOT-FOUND`; a run table with a wrong header gives exit 1 with `E-ITER-USAGE`. Read the shared opening and make the whole Stops sentence complete against it.
- Rule 8 (line 20): a sub-issue counts only when its state is exactly `open`; a child unknown to `keys.tsv` and the live read is not counted, while `S/refs/map.md` MAP-2 treats unknown as open. Read `selection.py` and write the rule as the code enforces it, and say plainly where MAP-2 differs (the verification's open code question, to be carried to the result file by Task 13, not fixed).

Acceptance criteria:
- `S/refs/select.md` states both items as the code does, and the ledger holds a `select.md` section with each item marked held or not held with the reason.
- The ledger section shows the last independent read of `S/refs/select.md` came after its last edit and reported no Blocking disagreement (or the five-reads exception with what is left).
- `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes, including `test_the_selection_rules_of_the_ref_are_the_rules_and_reasons_of_the_code`, with any pin this task changed updated and still failing when its phrase is removed.

Depends on: Task 1

AC ids: T2.AC1, T2.AC2, T2.AC3 (in source order, one per acceptance bullet)
Global constraints: - `S` below means `src/superclaude/skills/sc-iteration-plan-protocol`. The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md` (a stub exists, first line `Status: STUB`). The verification is `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-3.md` (sections 2, 7 and 8). The brief is `.dev/brainstorms/20261209-iteration-planning-skill/build-i2e-brief.md`; where it differs from this plan, the brief wins.
- Fix the TEXT, never the code. Editable: the refs under `S/refs/`, `S/SKILL.md`, `S/data/error-codes.json` (every error-row edit is made in the `SKILL.md` table and in the JSON together, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, the two design copies `docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` (patched in place by hand, only where a sentence there states what the text now corrects), and tests. The only Python files that may change are tests. If a text disagrees with code that looks wrong against the design, change neither and put the question in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2e.md` under the heading "Open code questions for the design owner".
- A cited line of the verification is a lead, not a fact. Each task re-reads the cited code lines itself, records in the ledger whether the item holds, and fixes only what holds. A report that does not hold is recorded with the reason and left alone. A statement the code does not show is deleted or written as "not stated", never guessed. A claim about a message, exit code or wave is read at the raise site, not copied from another ref.
- No size number anywhere as a limit. A count may appear only as a measured fact. Where a value lives in `S/data/*.json` or in a code constant, name the key or the constant and never copy the number. "Three review rounds" stays (it is the review engine's own cap).
- The independent read loop, which every task that edits a text runs. Edit the text. Then spawn a fresh read-only `reflect-reviewer` agent (a new agent for every read, never a continued one). Its prompt names only the file to read and the code files and functions the file names, and asks it to read every row, cell and sentence against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file (mark an omission COMPLETE-CLAIMING when the text reads as the whole rule; give text line, code line and what is wrong; say what it compared and found equal). The prompt never holds the task's notes, the verification's tables, earlier reads or a list of what changed. Wording that changes no condition is a note. The task re-reads the code line itself for each reported disagreement and fixes the text of each one that holds. Any edit of the text after a read, however small, means a new fresh read. The text is done only when its latest read came after its latest edit and reported no Blocking disagreement. Do not stop at three reads if the last read still finds one; stop only when a read finds none, or when five reads in a row each still find some, and then write down exactly what is left and why. The reader prompt files are saved next to the ledger entries' evidence under `./artifacts/` of this package.
- Ledger entry per text, appended stub-first to the ledger: the text, the code read, then one line per event in order ("edit", "read k: sha256 of the file the reader was given, N disagreements reported, H held" (M2) with each held one as text line, code line, what the text said, what the code does, what changed), a mark on the read that was last, and what is left. The first line of the ledger changes from `Status: STUB` to `Status: complete` only in the last task that appends to it. A text edit forced after Task 11 (by a failing test or sweep in Task 12 or Task 13) reopens the read loop for that text and the ledger entry before that task finishes (M6).
- A task that changes or removes a sentence that a test pins updates that pin in the same task (the pinned phrase lists and their paired negatives keep failing when the phrase is removed) and runs the file's tests before it finishes. The ClickUp skill's tests import eight names from `tests/skills/test_iteration_plan_protocol.py`: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`. Each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write; never write to GitHub except pushing the branch. Never stage anything under `.claude/` (edit `src/`, run `make sync-dev`, then `make verify-sync`). Do not edit a finished plan package or the I-2d package. Plain English, no em dashes, no wide dashes in the skill text. `uv run` only; ruff is pinned at 0.15.20.
Start sha: 541080c72f3dc45907cf31cc8c3d9fca4e25e06d
Diff against the start snapshot: 
diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
index e808a558a..6af3b5234 100644
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e.md
@@ -60,3 +60,45 @@ Test pins changed (same task, `tests/skills/test_iteration_plan_protocol.py`): i
 LAST READ: read 15, 1 disagreement that holds. The five-reads exception applies (reads 10 to 15, six in a row, each still reported some that held: 3, 1, 1, 1, 1, 1; read 10 was the first read of edit 10 and it held three). The text was edited once more after read 15 (edit 16, the write intents sentence of line 13) to fix that one, and that last edit has not been read. Order of events at the end: last read (read 15), then last edit (edit 16).
 
 LEFT: (1) edit 16 is unread: one sentence (line 13, the `assignee-remove` condition: a login that `issues.tsv` lists as assigned now, not the owner's, named by the approver's ruling for that story). (2) Every read since read 5 found one to four low-impact omissions at the edge of what a sentence claims; none was a wrong statement (A=0 in every read from read 6 on). The reads keep finding one more edge case per read in checks that are complete-claiming at the cell level, and the later ones were all in the rows MAP-4, MAP-13, MAP-16, MAP-18, the write intents sentence and the PLAN.md counts. Notes the readers repeated and that were not changed (N): "older than the run's files" is a byte comparison; `owner_history` also holds the current owner; MAP-3's parenthesis is the failure message and the whole of sections 1 and 5 is compared; line 10 is broader than line 14 (line 14 states the exceptions); the dependents count has no `from != to` filter. (3) Two files feed the same assignee question and differ: `ruling add` checks the login of an `assignee-remove` ruling against `ongoing.tsv` (`iterplan.py:426-443`) while `build map` reads the assigned logins from `issues.tsv` (`workmap.py:612-615`); the text now names each file at its sentence, and no code was changed. (4) One open code question is returned in the worker report for the result file: `rulings.py:160-166` checks a `person` ruling against candidates only when the context supplies them, and `iterplan.py:428` always supplies an empty map, so the candidate check never fires through `ruling add`. The text of `map.md` no longer says anything about it.
+
+## select.md
+
+Text: `src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md`. Reader report files: `drift-sweep-i2e-reads/select-read-1.md` to `select-read-10.md`. Reader prompts (the exact filled text of each read, saved before it was sent): `.dev/tasks/to-do/TASK-WF-buildI2ERequest-20261215-214625/artifacts/reader-prompts/select-read-1.md` to `select-read-10.md`.
+
+Code read (whole functions): `scripts/lib/selection.py` (all of it), `scripts/lib/rulings.py` (`add`, `_check_value`, the kind lists), `scripts/lib/writeplan.py` (`move_rows`, `build`, the Status piece), `data/vocabulary.json`, `scripts/lib/state.py` (`open_run`, `hold`, `refuse_if_stopped`, `check_overwrite`, `check_install`, `ends_4`, `ends_5`, `latest`, `_ok`), `scripts/lib/config.py` (`ConfigError`, `validate`), `scripts/lib/mapcheck.py` (`map_2`), `scripts/lib/tables.py`, `scripts/lib/keys.py`, `scripts/lib/snapshot.py` (`load_current`), `scripts/iterplan.py` (`_main`, `_finish`, `_error_result`, `Ctx.config`, `_facts`, `_select`, `KNOWN_ERRORS`).
+
+Items of the task:
+- Line 47, `config.lock.json` that parses but fails validation: HOLDS. `Ctx.config` (`iterplan.py:190-204`) remaps only `ValueError` to `E-ITER-RUN-NOT-FOUND`; `ConfigError` (`config.py:90-102`) is not a `ValueError`, carries `E-ITER-CONFIG-INVALID` and `exit_code` 2. Changed: the Stops paragraph names it.
+- Line 47, a run table with a wrong header gives exit 1 with `E-ITER-USAGE`: HOLDS. `TablesError` (`tables.py:20-25`) and `KeysError` (`keys.py:16-22`) have `exit_code` 1 and no `code`, so `_error_result` (`iterplan.py:309-317`) reports `E-ITER-USAGE`. Changed: the Stops paragraph lists the table cases and which keys are parsed (`manifest.tsv` keys always, `ongoing.tsv` keys only with a current snapshot, `selection.py:308`, `326`).
+- Line 47, the rest of the Stops sentence (read against the shared opening): HOLDS in several parts. `E-ITER-RUN-LOCKED` is exit 4 (`state.py:179-192`); `E-ITER-RUN-NOT-FOUND` also covers a folder without `state.json` (`state.py:109-112`); a missing `--run` is exit 2 (`iterplan.py:391-392`); wave 4 not ended, no card and a failed accounting are exit 1 with no code (`iterplan.py:1496-1522`); a missing `manifest.tsv` or `keys.tsv`, a `facts.json` that is not valid JSON, a snapshot with a missing or non-JSON `issues.json`, `pulls.json` or `board.json` (`snapshot.py:383-396`) and an `iteration-fit` outside the three that rule 14 maps (`selection.py:208`, a `card` ruling can set it, `rulings.py:190-193`) escape the driver as Python errors with no `ITERPLAN` line and no receipt. Changed: all stated.
+- Rule 8 (line 20): HOLDS. `selection.py:349-352` counts a child only when `state_of.get(child) == "open"`, where `state_of` is `keys.tsv`, replaced by `live/plan-facts.tsv` (`selection.py:337-347`); a child neither file holds is not counted. `mapcheck.py:59` reads a story missing from `keys.tsv` as open, and `workmap.py:611` builds that input from `keys.tsv` alone. Changed: the row says so and says the two are not made to agree here (open code question carried to the result file, see LEFT).
+- Further items that the readers found and that held, each re-read in the code and fixed in the text: a refusal and a failed accounting write no `plan/selection.tsv` but still add a record line and a `failed` receipt, and only exit 0 or 1 gives a receipt a wave, so the latest wave-5 receipt decides with the file (read 1 and 2: `iterplan.py:281-306`, `state.py:536-541`, `830-831`); the `move` Iteration write needs the latest of exclude, move and include to be a `move` whose value is not a person id (read 4: `selection.py:80-89`); logins compare without regard to letter case in rule 7, and `ongoing.tsv` is the source of the assignees (reads 1 and 4); a `person` ruling and the access source in the no-writer bullet (read 4); the Status row over `Backlog` has more conditions that are not stated (read 7 and 8: `writeplan.py:357-366`, `411`, `552-555`; stated as "not stated here"); the write access of rule 15 comes from `people_access` in `facts.json` written by intake (`selection.py:399`, `intake.py:410-450`, `568`), not from the `live` read (read 9).
+- Not changed, reader notes (N): the second pass of the accounting is a whole-selection comparison; "every open in-scope issue" in the first paragraph is looser than the guarantees bullet (which says closed issues get a row); rule 12 strips a leading `- `; a story key with ten digits passes the key test but matches no row; rule 16's detail for a non-exempt issue is the first qualifying prerequisite in sorted order.
+
+Events in order:
+- edit 1 (sha256 3503fa279682efb0cf3ec50cce2c76b6cb8c0308ac8b5938959c732f486ee3d9)
+- read 1: file sha256 3503fa279682efb0cf3ec50cce2c76b6cb8c0308ac8b5938959c732f486ee3d9, reported 1 (A=1, O=0, N=5), held 1, changed: "nothing written" on a refusal (a record line and a receipt are written)
+- edit 2 (sha256 86fe9cd40040b8a6a4a98fbd3be848e8f9b492441377ac66d7d4cd61f4d947a0)
+- read 2: file sha256 86fe9cd40040b8a6a4a98fbd3be848e8f9b492441377ac66d7d4cd61f4d947a0, reported 1 (A=1, O=0, N=3), held 1, changed: the receipt that decides the wave is the latest one that carries wave 5 (exit 0 or 1)
+- edit 3 (sha256 5af8430837e8205181c107f5c10d7d64d0ff5a2a09695b3b6acd57a498549c60)
+- read 3: file sha256 5af8430837e8205181c107f5c10d7d64d0ff5a2a09695b3b6acd57a498549c60, reported 1 (A=0, O=1, N=3), held 1, changed: a missing `manifest.tsv` or `keys.tsv` is not caught (Python error); which keys are parsed
+- edit 4 (sha256 7155bf620d28d7df69ced148d83ebaa5de8e75cdef415f07d9817fd3f6369fba)
+- read 4: file sha256 7155bf620d28d7df69ced148d83ebaa5de8e75cdef415f07d9817fd3f6369fba, reported 2 (A=0, O=2, N=3), held 2, changed: the `move` ruling counts only as the latest of the three and with a value that is not a person id; rule 7 compares logins without regard to case (plus the no-writer bullet, the `ongoing.tsv` assignees and the "for example" of `E-ITER-RULING-INVALID`, from notes)
+- edit 5 (sha256 895902ca2f7ccef827c0ef422cd3cf9f97a8eb3295532bb11dee887a968f154e)
+- read 5: file sha256 895902ca2f7ccef827c0ef422cd3cf9f97a8eb3295532bb11dee887a968f154e, reported 1 (A=0, O=1, N=3), held 1, changed: a `card` ruling can set an `iteration-fit` that makes rule 14 raise a `KeyError`
+- edit 6 (sha256 d5bb0af8e3d9d64db06cd80ac92821e8bf257dfc16fa00f4580522ffb2695a67)
+- read 6: file sha256 d5bb0af8e3d9d64db06cd80ac92821e8bf257dfc16fa00f4580522ffb2695a67, reported 1 (A=0, O=1, N=5), held 1, changed: an unreadable current snapshot is also an uncaught error
+- edit 7 (sha256 2f51ac5d4d11e74b5e6e822de686046ecc2874b9fe96f2240f7ae6e031a55ea9)
+- read 7: file sha256 2f51ac5d4d11e74b5e6e822de686046ecc2874b9fe96f2240f7ae6e031a55ea9, reported 1 (A=0, O=1, N=2), held 1, changed: the Status over `Backlog` has further conditions (first attempt listed three conditions)
+- edit 8 (sha256 ca80a35aa50d545e3a1682e15fbcd85434b2ce4834122196eb6a87521baca38d)
+- read 8: file sha256 ca80a35aa50d545e3a1682e15fbcd85434b2ce4834122196eb6a87521baca38d, reported 1 (A=0, O=1, N=4), held 1, changed: that list of three conditions was itself incomplete (an unreadable approval and a closed story also give no Status row); replaced by "the other conditions of that Status row are not stated here"
+- edit 9 (sha256 292e128a9b7fa796b6477049c0831fb1dc8ed2f22ec60a10358de6fec8ae07a9)
+- read 9: file sha256 292e128a9b7fa796b6477049c0831fb1dc8ed2f22ec60a10358de6fec8ae07a9, reported 1 (A=1, O=0, N=3), held 1, changed: rule 15 and the no-writer bullet said "live read" for the write access, which is `people_access` in `facts.json` written by intake; the pinned phrase of rule 15 was reworded to match
+- edit 10 (sha256 9a06d4e4e245dc1e95fb7409ab927dbf96413ca2e185ce668168d88e4960a085)
+- read 10: file sha256 9a06d4e4e245dc1e95fb7409ab927dbf96413ca2e185ce668168d88e4960a085, reported 0 (A=0, O=0, N=3), held 0, changed: nothing
+
+Test pins changed (same task, `tests/skills/test_iteration_plan_protocol.py`): in `REF_PHRASES["select.md"]` the pin of the refusal sentence (now the wording of the refusal with its record line and failed receipt), the pin of the `E-ITER-RUN-NOT-FOUND` sentence (now with the `E-ITER-CONFIG-INVALID` clause and "(exit 2)" after `E-ITER-USAGE`), (no pin added or removed); in `SELECT_CONDITIONS["15"]` the pin "a live read that is unknown or missing leaves the config value" became "a value there that is unknown or missing leaves the config value". Results after edit 10: `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` 728 passed; with `tests/commands/test_iteration_plan_command.py` and `tests/skills/test_iteration_plan_return_contract.py` 855 passed.
+
+LAST READ: read 10, 0 disagreements that hold. Order of events at the end: last edit (edit 10), then last read (read 10), then no further edit of the text. (Reads 1 to 9 each still reported one that held, so the five-reads exception was reached at read 5; the loop was continued and read 10 found none.)
+
+LEFT: none for the text. Two things for the result file, not changed here: (1) open code question, rule 8 and MAP-2 treat an issue missing from `keys.tsv` differently (`selection.py:349-352` does not count an unknown child as open; `mapcheck.py:59` counts an unknown story as open); the text states both and does not change either. (2) `refs/map.md` MAP-13 says the write access is "the stricter of the config and the live read", the same wrong source name that select.md had (`facts.json` `people_access` from intake, not `live/plan-facts.tsv`); `map.md` was not touched, because it belongs to Task 1.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
index b38e9bede..d223eebc7 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
@@ -1,12 +1,12 @@
 # Wave 5: Selection
 
-One verb, no worker: `select --run <run dir>`. It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card. It puts every open in-scope issue in or out of the plan with one closed reason and writes `plan/selection.tsv`.
+One verb, no worker: `select --run <run dir>`. It refuses (exit 1) unless wave 4 ended, and when an issue has no card; a refusal, like a failed accounting, writes no `plan/selection.tsv` but still adds a record line and a failed receipt, and the latest receipt of the verb that carries wave 5 (the latest call that exited 0 or 1; a call that exited 2 or 4 has no wave in its receipt, if it wrote one) decides whether the wave has ended. It puts every open in-scope issue in or out of the plan with one closed reason and writes `plan/selection.tsv`.
 
 The facts come from the run's own files: the cards, `plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`, `ongoing.tsv`, the pull requests of the current snapshot, the rulings still in force, the config and `facts.json`, and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`. When a live read exists, its state and board iteration of an issue replace the snapshot's. The hard prerequisites of rule 16 are the open blocked-by links, the hard dependencies of the cards, of `buckets.md` and of `link-dependencies.tsv`, and the `dependency` rulings; a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key such as `ABC-12`, so one of another form is ignored without a message (`ruling add` accepts any non-empty value). Sixteen rules apply, the first match wins, and rules 15 and 16 repeat until nothing changes. No time or capacity figure is a reason. The reasons are the closed lists `select_reasons_in` and `select_reasons_out` of `data/vocabulary.json`; the table below names each reason beside the one rule that gives it.
 
 ## The sixteen rules
 
-Rules 1 to 14 look at one issue alone, in this order. Rules 15 and 16 run afterwards over the issues that are still in, and repeat until a pass changes nothing.
+Rules 1 to 14 look at one issue alone (rule 8 also reads the state of its sub-issues, and no rule of the group reads another issue's selection result), in this order. Rules 15 and 16 run afterwards over the issues that are still in, and repeat until a pass changes nothing.
 
 | # | Condition | Result |
 |---|---|---|
@@ -16,27 +16,27 @@ Rules 1 to 14 look at one issue alone, in this order. Rules 15 and 16 run afterw
 | 4 | The board shows an iteration for the issue that is neither the ending iteration nor the target iteration. | `other-iteration` (out) |
 | 5 | The board iteration is the ending iteration. | `carried-over` (in) |
 | 6 | The issue has a milestone and shows no iteration on the board (it is off the board, or on it with the Iteration field empty). | `release-milestone` (out) |
-| 7 | `ongoing.tsv` says the work was picked up, the evidence names a login outside the team, and it names no active person. The evidence is the issue's assignees, the authors of the pull requests that `ongoing.tsv` lists as closing or naming it (read from the pull requests of the current snapshot, so with no current snapshot there are none), and the text before the first slash of each matching branch name (a branch with no slash adds no login, and a conventional prefix such as fix is not a login). | `held-outside-team` (out) |
-| 8 | The issue has open sub-issues and no umbrella-real-work ruling. | `umbrella` (out) |
+| 7 | `ongoing.tsv` says the work was picked up, the evidence names a login outside the team, and it names no active person (logins are compared without regard to letter case). The evidence is the assignees column of that `ongoing.tsv` row, the authors of the pull requests that `ongoing.tsv` lists as closing or naming it (read from the pull requests of the current snapshot, so with no current snapshot there are none), and the text before the first slash of each matching branch name (a branch with no slash adds no login, and a conventional prefix such as fix is not a login). | `held-outside-team` (out) |
+| 8 | The issue is the parent of at least one row of `parents.tsv` whose child has the state `open` exactly, and no umbrella-real-work ruling is in force for it. A child's state is the one in `keys.tsv`, replaced by the one in `live/plan-facts.tsv` when the live read has the child; a child that neither file holds is not counted as open (`map.md` MAP-2 reads a story that `keys.tsv` does not hold as open; the two are not the same test and the text does not make them agree). | `umbrella` (out) |
 | 9 | The card says iteration-fit close-candidate or still-relevant already-done; or iteration-fit stale or still-relevant stale. Both are proposals: nothing is closed. | `close-candidate` for the first, `stale` for the second (out) |
 | 10 | The card's gate is a hold, or its iteration-fit is hold. | `hold` (out) |
 | 11 | The card's architecture-change is large, or its iteration-fit is too-large. | `too-large` (out) |
 | 12 | A question of the card (a line of `open-questions` with exactly three parts separated by a vertical bar) has the answer not-now. | `not-now` (out) |
 | 13 | The card's size is L or XL and a question of the card has the answer issue-owner-decides. | `question-too-large` (out) |
 | 14 | None of the above matched: the issue goes in by the card's iteration-fit (ready, needs-dependency or needs-decision). | `ready`, `after-dependency` or `answered-in-work` (in) |
-| 15 | The issue is in and no person passes the candidate filter: active, write access to the issue's repository (the stricter of the config and the live read; a live read that is unknown or missing leaves the config value, and a repository that is not in the person's access map counts as none) and every capability the card needs. A person ruling leaves only the person it names. | `no-writer` (out) |
+| 15 | The issue is in and no person passes the candidate filter: active, write access to the issue's repository (the stricter of the config and the access that intake read from GitHub and kept in `facts.json` as `people_access`, which the `live` verb does not change; a value there that is unknown or missing leaves the config value, and a repository that is not in the person's access map counts as none) and every capability the card needs. A person ruling leaves only the person it names. | `no-writer` (out) |
 | 16 | The issue is in and one of its hard prerequisites is a row of the selection that is out and is not closed (a prerequisite that is no selection row, or is closed, never puts a story out). Exception: an issue that is in as owner-added or carried-over stays in, and its detail says it starts after the prerequisite (with several such prerequisites its detail names the last of them in sorted order, which is plain string order, so `X-10` comes before `X-9`). | `behind-left-out` (out) |
 
 What the verb guarantees:
 
 - In plus out equals all: every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row (a closed one gets `closed`).
 - No closed issue is in, every row carries a reason from the closed list of its side (in or out), and a second pass changes nothing; a row that breaks one of these fails the accounting.
-- An issue that is still in and has no person who can own it (active, with write access to its repository and the capabilities its card needs) is out with `no-writer`. Rules 15 and 16 act only on issues that are still in, so an issue that is already out keeps its earlier reason.
+- An issue that is still in and has no person who can own it (active, with write access to its repository and the capabilities its card needs) is out with `no-writer` (a `person` ruling for the issue leaves only the person it names, and the access in `facts.json` can lower write access). Rules 15 and 16 act only on issues that are still in, so an issue that is already out keeps its earlier reason.
 - An issue that is still in and whose hard prerequisite is a selection row that is out (and not closed) is out with `behind-left-out`. The exception is an issue the owner added or that carried over: it stays in, and the plan tells its owner to start it after the prerequisite.
 
 ## Rulings that change it
 
-`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's own words); `exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source); and `dependency` (the session). A `person` ruling is read by rule 15, where it leaves only the person it names; it marks wave 6 stale and does not mark this wave stale (the data lists the kind under wave 6 only), so `select` is rerun by hand after one is recorded. An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it: the answers it uses are those written in the card's open questions. When the approver is the one who records an `exclude`, `umbrella-real-work`, `gate`, `card`, `person` or `answer` ruling, the approver's quoted words are required as its source too (`ruling add` exits 4 without them). A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand, and only when the Iteration write is switched on in the config and the issue is open in the live read (a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board). It is one of the two writes over a set value, the other being a ruled `assignee-remove` login; the Status is also written when it holds `Backlog`, which the code counts as not set.
+`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's own words); `exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source); and `dependency` (the session). A `person` ruling is read by rule 15, where it leaves only the person it names; it marks wave 6 stale and does not mark this wave stale (the data lists the kind under wave 6 only), so `select` is rerun by hand after one is recorded. An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it: the answers it uses are those written in the card's open questions. When the approver is the one who records an `exclude`, `umbrella-real-work`, `gate`, `card`, `person` or `answer` ruling, the approver's quoted words are required as its source too (`ruling add` exits 4 without them). A `move` ruling to an iteration (the latest of the exclude, move and include rulings for the issue is a `move`, and its value is not a person id) takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand, and only when the Iteration write is switched on in the config and the issue is open in the live read (a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board). It is one of the two writes over a set value, the other being a ruled `assignee-remove` login; the Status is also written when it holds `Backlog`, which the code counts as not set (the other conditions of that Status row are not stated here).
 
 ## Ends when
 
@@ -44,4 +44,4 @@ What the verb guarantees:
 
 ## Stops
 
-`E-ITER-RUN-LOCKED`. `E-ITER-OVERWRITE-REFUSED` appears only when the run already holds a stop, because `select` checks no file it writes. `E-ITER-RULING-INVALID` (a ruling outside its list, or a missing approver quote) is raised by `ruling add`, not by `select`. A missing or unreadable `config.lock.json`, a run folder that does not exist and a run without `facts.json` are each `E-ITER-RUN-NOT-FOUND` (exit 2); a missing `--run` is `E-ITER-USAGE`.
+`E-ITER-RUN-LOCKED` (exit 4: the run has no lock, or another session holds it). `E-ITER-OVERWRITE-REFUSED` (exit 4) appears only when the run already holds a stop, because `select` checks no file it writes. `E-ITER-RULING-INVALID` (for example a ruling outside its list, or a missing approver quote) is raised by `ruling add`, not by `select`. A run folder that does not exist or has no `state.json`, a missing `config.lock.json` or one that is not valid JSON, and a run without `facts.json` are each `E-ITER-RUN-NOT-FOUND` (exit 2); a `config.lock.json` that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2); a missing `--run` is `E-ITER-USAGE` (exit 2). A table the verb reads that is empty, has a wrong header or a row with the wrong number of columns, holds a value outside its closed list, or holds a key of `manifest.tsv` (or of `ongoing.tsv`, when a current snapshot exists) that is not a display key stops with exit 1 and `E-ITER-USAGE`, because the table and key errors carry no code of their own; a malformed key in the other tables the verb reads is ignored. Wave 4 not ended, an issue with no card and a failed accounting are exit 1 with no code. A missing `manifest.tsv` or `keys.tsv`, a `facts.json` that is not valid JSON, and a current snapshot (`snapshot/current` exists) with a missing or non-JSON `issues.json`, `pulls.json` or `board.json`, are not caught by the driver: the call ends in a Python error with no `ITERPLAN` line and no receipt. So is an issue that reaches rule 14 with an `iteration-fit` that is none of `ready`, `needs-dependency` and `needs-decision`, which a `card` ruling can cause because `ruling add` checks only the field name of a `card` ruling and not its value. No other failure of reading a card or `buckets.md` is stated here.
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 82276dede..0f3c3b9a1 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -355,7 +355,7 @@ SELECT_CONDITIONS = {
     ],
     "15": [
         "A person ruling leaves only the person it names",
-        "a live read that is unknown or missing leaves the config value",
+        "a value there that is unknown or missing leaves the config value",
         "a repository that is not in the person's access map counts as none",
     ],
     "16": [
@@ -1068,7 +1068,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "`build map` fails with exit 1 and no error code (the problem names both pairs)",
     ],
     "select.md": [
-        "It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card",
+        "It refuses (exit 1) unless wave 4 ended, and when an issue has no card; a refusal, like a failed accounting, writes no `plan/selection.tsv` but still adds a record line and a failed receipt",
         "When a live read exists, its state and board iteration of an issue replace the snapshot's",
         "every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row",
         "(active, with write access to its repository and the capabilities its card needs)",
@@ -1076,7 +1076,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`",
         "appears only when the run already holds a stop, because `select` checks no file it writes",
         "is raised by `ruling add`, not by `select`",
-        "are each `E-ITER-RUN-NOT-FOUND` (exit 2); a missing `--run` is `E-ITER-USAGE`",
+        "are each `E-ITER-RUN-NOT-FOUND` (exit 2); a `config.lock.json` that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2); a missing `--run` is `E-ITER-USAGE` (exit 2)",
         "a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key",
         "`plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`",
         "and only when the Iteration write is switched on in the config and the issue is open in the live read",

Note: 10 new read-report files under .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2e-reads/ (one per independent read, named <ref>-read-<k>.md) are left out of this diff to keep it readable; read them from disk when you need them. They are evidence files of the ledger section.


Codegraph context
index_state: fresh
checked_at: 2026-12-15T21:51:35Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: this task changes skill text and test pin lists, no code symbol, so no dependent outside the diff was listed.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
