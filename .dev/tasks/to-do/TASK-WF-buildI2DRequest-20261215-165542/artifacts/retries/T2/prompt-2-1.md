66a6a480dace676746ad6a6c7643b683fd922396
Review one task for spec compliance.

Task brief: ## Task 2: Read `S/refs/select.md` against `selection.py` and fix every disagreement

Depends on: Task 1

Edit `S/refs/select.md`. Code to read: `S/scripts/lib/selection.py` (every rule and the loop that applies rules 15 and 16), `rulings.py`, `writeplan.py`, `S/data/vocabulary.json`. Rows this task owns: B4 (rule 3, "an include also lifts the older-iteration rule": `selection.py:164-165` returns `owner-added` at once, so an include skips rules 4 to 14 and only rules 15 and 16 can still put it out), B6 (`select.md:39`: the ruling kinds `exclude`, `gate`, `card`, `person` and `umbrella-real-work` are recorded by the approver or by the session with a cited source; when the approver records one, the approver's quoted words are also required, and the code refuses with exit 4 without them, `rulings.py:250-259`), MS-D13 (the guarantees say "any issue" is out with `no-writer` or `behind-left-out`; rules 15 and 16 act only on issues still in). Run the independent read of the Constraints on `S/refs/select.md`, fix, repeat. Add phrases with paired negatives to `SELECT_CONDITIONS`. Append the ledger section for `select.md`. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/select.md` rule 3, the ruling-kinds sentence and the guarantees say what `selection.py` and `rulings.py` do for an include, for the quoted-words requirement and for rules 15 and 16.
- The ledger section for `select.md` records each independent read's disagreement count and what changed; the last read reported no disagreement that matters, or the section says what is left.
- Each added condition has a `SELECT_CONDITIONS` phrase and a paired negative that fails when the phrase is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T2.AC1; T2.AC2; T2.AC3; T2.AC4
T2.AC1: `S/refs/select.md` rule 3, the ruling-kinds sentence and the guarantees say what `selection.py` and `rulings.py` do for an include, for the quoted-words requirement and for rules 15 and 16.
T2.AC2: The ledger section for `select.md` records each independent read's disagreement count and what changed; the last read reported no disagreement that matters, or the section says what is left.
T2.AC3: Each added condition has a `SELECT_CONDITIONS` phrase and a paired negative that fails when the phrase is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
T2.AC4: No `.py` file outside `tests/` changed.
Global constraints: - `S/` means `src/superclaude/skills/sc-iteration-plan-protocol/`; the refs are `S/refs/<name>.md`, the code is `S/scripts/iterplan.py` and `S/scripts/lib/*.py`, the data is `S/data/*.json`. The command is `src/superclaude/commands/iteration-plan.md`. The protocol test is `tests/skills/test_iteration_plan_protocol.py`.
- Fix the text, never the code. The only Python files that may change are under `tests/`. If a ref disagrees with the code and the code looks wrong against the design, change neither and write the question under "Open questions for the design owner" in `.dev/brainstorms/20261209-iteration-planning-skill/result-build-i2d.md` (a stub exists).
- The verifier's rows are in `.dev/brainstorms/20261209-iteration-planning-skill/verification-planning-2.md`, section 3: table B (B1 to B16, re-read by the verifier) and table U (reviewer-reported, ids MS-, AL-, IA-). The editing task re-reads the code line of every row it owns and decides whether a table U row holds; a row that holds is fixed, a row that does not is recorded with the reason. A claim about a message, exit code or wave is read at the raise site. A statement the code does not show is deleted or written as "not stated", never guessed.
- No size number anywhere as a limit. A count may appear only as a measured fact. A value that lives in `S/data/*.json` (a deadline, a batch size, `quiet_seconds`) is named by its data key and never copied into a ref.
- Do not edit a finished package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Do not touch the ClickUp skill or pull request 1326's branch. The ClickUp skill's tests import eight names from the protocol test: `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows`; each stays importable with the same meaning.
- Never run a live GitHub or ClickUp write. Never stage anything under `.claude/`: edit `src/`, run `make sync-dev`, then `make verify-sync`. `.dev/tasks` is staged. Use `uv run`; ruff is pinned at 0.15.20 (`uv run --with ruff==0.15.20 ruff check src/ tests/` and `ruff format --check src/ tests/`). Plain English, no em dashes, stub-first for every new file.
- Design files: where a design sentence states what a corrected ref or error row says, patch `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and `docs/designs/sc-iteration-plan.md` in place with the same edit, by hand, never by re-copy.
- The independent read, for every ref task below (a new fresh read-only `reflect-reviewer` agent for each read, never a continued one). Its prompt names only the file to read and the code files and functions the task lists for that file, and asks it to read every row, cell and sentence of the file against the whole function it names and list each place where the text omits a condition the code enforces, states a condition the code does not enforce, or misstates a value, order, count, exit code, wave, error code or file, with the text line, the code line and what is wrong, and to say what it compared and found equal. The prompt must not hold the editing task's notes, the verification file or its tables, earlier reads or a list of what was changed. The editing task re-reads the code line of each reported disagreement itself and fixes the ones that hold, in the table or sentence the read named. It repeats with a new agent on the corrected file, three reads at most per ref, until a read finds no disagreement that matters. A disagreement matters when it is a rule table or rule sentence that omits or misstates a condition the code enforces, or a wrong value, order, exit code, wave or error code; wording that changes no condition is a note and never blocks. After the third read it stops and writes down what is left.
- The ledger is `.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md` (a stub exists, first line `Status: STUB`). Each ref task appends one section stub-first and then fills it: the ref, the code read, the number of disagreements each read reported, how many held, for each one that held the text line, the code line, what the text said, what the code does and what changed, what was left after the last read and why. Task 17 sets the first line to `Status: complete`.
- Tests: each condition added to a table or rule sentence gets a named key phrase in the protocol test (`MAP_CONDITIONS`, `SELECT_CONDITIONS`, `ASSIGN_PHRASES`, `REF_PHRASES`, `SKILL_PHRASES`, or the both-ways error-table check) with a paired negative that removes the phrase from a copy and fails. The phrase states the condition and is not a word that stays when the condition is dropped.
Start sha: 66a6a480dace676746ad6a6c7643b683fd922396
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
index 28bf6c337..4ce2e2210 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
@@ -2,7 +2,7 @@
 
 One verb, no worker: `select --run <run dir>`. It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card. It puts every open in-scope issue in or out of the plan with one closed reason and writes `plan/selection.tsv`.
 
-The facts come from the run's own files: the cards, the themes, the link tables, `ongoing.tsv`, the rulings, the config and `facts.json`. When a live read exists, its state and board iteration of an issue replace the snapshot's. The hard prerequisites of rule 16 are the open blocked-by links, the hard dependencies of the cards, of `buckets.md` and of `link-dependencies.tsv`, and the `dependency` rulings. Sixteen rules apply, the first match wins, and rules 15 and 16 repeat until nothing changes. No time or capacity figure is a reason. The reasons are the closed lists `select_reasons_in` and `select_reasons_out` of `data/vocabulary.json`; the table below names each reason beside the one rule that gives it.
+The facts come from the run's own files: the cards, `plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`, `ongoing.tsv`, the pull requests of the current snapshot, the rulings still in force, the config and `facts.json`, and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`. When a live read exists, its state and board iteration of an issue replace the snapshot's. The hard prerequisites of rule 16 are the open blocked-by links, the hard dependencies of the cards, of `buckets.md` and of `link-dependencies.tsv`, and the `dependency` rulings; a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key such as `ABC-12`, so one of another form is ignored without a message (`ruling add` accepts any non-empty value). Sixteen rules apply, the first match wins, and rules 15 and 16 repeat until nothing changes. No time or capacity figure is a reason. The reasons are the closed lists `select_reasons_in` and `select_reasons_out` of `data/vocabulary.json`; the table below names each reason beside the one rule that gives it.
 
 ## The sixteen rules
 
@@ -12,31 +12,31 @@ Rules 1 to 14 look at one issue alone, in this order. Rules 15 and 16 run afterw
 |---|---|---|
 | 1 | The issue is closed. | `closed` (out) |
 | 2 | The latest ruling for the issue among exclude, move and include is an exclude or a move. | `owner-excluded` for an exclude, `moved` for a move (out) |
-| 3 | That latest ruling is an include. It is read before rule 4, so an include also lifts the older-iteration rule. | `owner-added` (in) |
+| 3 | That latest ruling is an include. It is read before rule 4 and returns at once, so an include skips rules 4 to 14 (other iteration, carried over, milestone, held outside the team, umbrella, close-candidate, stale, hold, too-large, not-now, question-too-large and the fit rule 14); only rule 15 can still put it out (rule 16 leaves an owner-added issue in). | `owner-added` (in) |
 | 4 | The board shows an iteration for the issue that is neither the ending iteration nor the target iteration. | `other-iteration` (out) |
 | 5 | The board iteration is the ending iteration. | `carried-over` (in) |
 | 6 | The issue has a milestone and shows no iteration on the board (it is off the board, or on it with the Iteration field empty). | `release-milestone` (out) |
-| 7 | `ongoing.tsv` says the work was picked up, the evidence names a login outside the team, and it names no active person. The evidence is the issue's assignees, the authors of the pull requests that close or name it, and the text before the first slash of each matching branch name (a conventional prefix such as fix is not a login). | `held-outside-team` (out) |
+| 7 | `ongoing.tsv` says the work was picked up, the evidence names a login outside the team, and it names no active person. The evidence is the issue's assignees, the authors of the pull requests that `ongoing.tsv` lists as closing or naming it (read from the pull requests of the current snapshot, so with no current snapshot there are none), and the text before the first slash of each matching branch name (a branch with no slash adds no login, and a conventional prefix such as fix is not a login). | `held-outside-team` (out) |
 | 8 | The issue has open sub-issues and no umbrella-real-work ruling. | `umbrella` (out) |
 | 9 | The card says iteration-fit close-candidate or still-relevant already-done; or iteration-fit stale or still-relevant stale. Both are proposals: nothing is closed. | `close-candidate` for the first, `stale` for the second (out) |
 | 10 | The card's gate is a hold, or its iteration-fit is hold. | `hold` (out) |
 | 11 | The card's architecture-change is large, or its iteration-fit is too-large. | `too-large` (out) |
-| 12 | A question of the card has the answer not-now. | `not-now` (out) |
+| 12 | A question of the card (a line of `open-questions` with exactly three parts separated by a vertical bar) has the answer not-now. | `not-now` (out) |
 | 13 | The card's size is L or XL and a question of the card has the answer issue-owner-decides. | `question-too-large` (out) |
 | 14 | None of the above matched: the issue goes in by the card's iteration-fit (ready, needs-dependency or needs-decision). | `ready`, `after-dependency` or `answered-in-work` (in) |
-| 15 | The issue is in and no person passes the candidate filter: active, write access to the issue's repository (the stricter of the config and the live read) and every capability the card needs. A person ruling leaves only the person it names. | `no-writer` (out) |
-| 16 | The issue is in and one of its hard prerequisites is a row of the selection that is out and is not closed (a prerequisite that is no selection row, or is closed, never puts a story out). Exception: an issue that is in as owner-added or carried-over stays in, and its detail says it starts after the prerequisite. | `behind-left-out` (out) |
+| 15 | The issue is in and no person passes the candidate filter: active, write access to the issue's repository (the stricter of the config and the live read; a live read that is unknown or missing leaves the config value, and a repository that is not in the person's access map counts as none) and every capability the card needs. A person ruling leaves only the person it names. | `no-writer` (out) |
+| 16 | The issue is in and one of its hard prerequisites is a row of the selection that is out and is not closed (a prerequisite that is no selection row, or is closed, never puts a story out). Exception: an issue that is in as owner-added or carried-over stays in, and its detail says it starts after the prerequisite (with several such prerequisites its detail names the last of them in sorted order, which is plain string order, so `X-10` comes before `X-9`). | `behind-left-out` (out) |
 
 What the verb guarantees:
 
 - In plus out equals all: every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row (a closed one gets `closed`).
-- No closed issue is in, and a second pass changes nothing.
-- An issue with no person who can own it (active, with write access to its repository and the capabilities its card needs) is out with `no-writer`.
-- An issue whose hard prerequisite is a selection row that is out (and not closed) is out with `behind-left-out`. The exception is an issue the owner added or that carried over: it stays in, and the plan tells its owner to start it after the prerequisite.
+- No closed issue is in, every row carries a reason from the closed list of its side (in or out), and a second pass changes nothing; a row that breaks one of these fails the accounting.
+- An issue that is still in and has no person who can own it (active, with write access to its repository and the capabilities its card needs) is out with `no-writer`. Rules 15 and 16 act only on issues that are still in, so an issue that is already out keeps its earlier reason.
+- An issue that is still in and whose hard prerequisite is a selection row that is out (and not closed) is out with `behind-left-out`. The exception is an issue the owner added or that carried over: it stays in, and the plan tells its owner to start it after the prerequisite.
 
 ## Rulings that change it
 
-`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's own words); `exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source); and `dependency` (the session). A `person` ruling is read by rule 15, where it leaves only the person it names. An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it: the answers it uses are those written in the card's open questions. A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand (one of the two writes over a set value; the other is a ruled `assignee-remove`).
+`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's own words); `exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source); and `dependency` (the session). A `person` ruling is read by rule 15, where it leaves only the person it names; it marks wave 6 stale and does not mark this wave stale (the data lists the kind under wave 6 only), so `select` is rerun by hand after one is recorded. An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it: the answers it uses are those written in the card's open questions. When the approver is the one who records an `exclude`, `umbrella-real-work`, `gate`, `card`, `person` or `answer` ruling, the approver's quoted words are required as its source too (`ruling add` exits 4 without them). A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand, and only when the Iteration write is switched on in the config and the issue is open in the live read (a `board-add` row is planned first when that write is on, as a re-read row when the issue is already on the board). It is one of the two writes over a set value, the other being a ruled `assignee-remove` login; the Status is also written when it holds `Backlog`, which the code counts as not set.
 
 ## Ends when
 
@@ -44,4 +44,4 @@ What the verb guarantees:
 
 ## Stops
 
-`E-ITER-OVERWRITE-REFUSED`, `E-ITER-RULING-INVALID` (a ruling outside its list, or a missing approver quote), `E-ITER-RUN-LOCKED`.
+`E-ITER-RUN-LOCKED`. `E-ITER-OVERWRITE-REFUSED` appears only when the run already holds a stop, because `select` checks no file it writes. `E-ITER-RULING-INVALID` (a ruling outside its list, or a missing approver quote) is raised by `ruling add`, not by `select`. A missing or unreadable `config.lock.json`, a run folder that does not exist and a run without `facts.json` are each `E-ITER-RUN-NOT-FOUND` (exit 2); a missing `--run` is `E-ITER-USAGE`.

diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 4f9363dd0..e1f0abc07 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -340,23 +340,51 @@ def _vocab(skill: Path) -> dict:
 # One key phrase per condition the code of a selection rule enforces, and per ruling kind the sentence under
 # "Rulings that change it" names with who may record it. The rule numbers and reason words below cannot see a changed condition.
 SELECT_CONDITIONS = {
-    "15": ["A person ruling leaves only the person it names"],
+    "3": [
+        "an include skips rules 4 to 14",
+        "only rule 15 can still put it out (rule 16 leaves an owner-added issue in)",
+        "(other iteration, carried over, milestone, held outside the team",
+    ],
+    "12": [
+        "a line of `open-questions` with exactly three parts separated by a vertical bar"
+    ],
+    "7": [
+        "the pull requests that `ongoing.tsv` lists as closing or naming it",
+        "so with no current snapshot there are none",
+        "a branch with no slash adds no login",
+    ],
+    "15": [
+        "A person ruling leaves only the person it names",
+        "a live read that is unknown or missing leaves the config value",
+        "a repository that is not in the person's access map counts as none",
+    ],
     "16": [
         "a row of the selection that is out and is not closed",
         "a prerequisite that is no selection row, or is closed, never puts a story out",
         "owner-added or carried-over",
+        "with several such prerequisites its detail names the last of them in sorted order",
+        "which is plain string order, so `X-10` comes before `X-9`",
     ],
 }
 SELECT_RULING_PHRASES = [
+    "it marks wave 6 stale and does not mark this wave stale (the data lists the kind under wave 6 only)",
     "`include` and `move` (the approver only",
     "`exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source)",
     "`dependency` (the session)",
     "A `person` ruling is read by rule 15",
     "An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it",
+    "the approver's quoted words are required as its source too (`ruling add` exits 4 without them)",
+    "It is one of the two writes over a set value, the other being a ruled `assignee-remove` login",
+    "the Status is also written when it holds `Backlog`, which the code counts as not set",
+    "a `board-add` row is planned first when that write is on, as a re-read row when the issue is already on the board",
 ]
 # the guarantees list restates rule 16, so it is pinned too
 SELECT_TEXT_PHRASES = [
     "hard prerequisite is a selection row that is out (and not closed)",
+    "Rules 15 and 16 act only on issues that are still in, so an issue that is already out keeps its earlier reason",
+    "An issue that is still in and has no person who can own it",
+    "An issue that is still in and whose hard prerequisite",
+    "every row carries a reason from the closed list of its side (in or out)",
 ]
 
 
@@ -788,6 +816,13 @@ REF_PHRASES: dict[str, list[str]] = {
         "every issue of `manifest.tsv` that `keys.tsv` knows has exactly one row",
         "(active, with write access to its repository and the capabilities its card needs)",
         "all problems are in the `errors` list of the receipt for that call",
+        "and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`",
+        "appears only when the run already holds a stop, because `select` checks no file it writes",
+        "is raised by `ruling add`, not by `select`",
+        "are each `E-ITER-RUN-NOT-FOUND` (exit 2); a missing `--run` is `E-ITER-USAGE`",
+        "a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key",
+        "`plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`",
+        "and only when the Iteration write is switched on in the config and the issue is open in the live read",
     ],
     "assign.md": [
         "the receipt of the call lists such owner and repository pairs",

diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index 60dfc2917..000000000
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
+++ /dev/null
@@ -1,43 +0,0 @@
-Status: STUB
-
-# Drift sweep, I-2d: independent reads of each ref
-
-
-Method: for each ref the editing task re-reads the code line of every verification row it owns (table B, table U) and decides whether a table U row holds; then a fresh read-only `reflect-reviewer` reads the ref against the code with no edit notes and no verification tables; every disagreement it reports is re-read at the code line by the editing task and fixed when it holds; a new fresh reader repeats, three reads at most per ref. Row columns: read number, text line (of the ref before that read's fix), code (file and lines), what the text said, what the code does, what changed. A fix made from a read's "notes" part is a row too, with read number followed by "n".
-
-## refs/map.md (Task 1)
-
-Code read: `scripts/lib/mapcheck.py` (every `map_N` and `check`), `workmap.py`, `planrecord.py`, `render.py`, `assignment.py`, `rulings.py`, `selection.py`, the `build map` and `check map` verbs of `scripts/iterplan.py`.
-
-Verification rows owned: B5 (MAP-10 gate test only when the gate is not `none`, `mapcheck.py:212`): held, fixed. MS-D1 (every check can fail with "the check could not read the map", `mapcheck.py:621-637`): held, fixed. MS-D2 (MAP-7 tests every `PLAN.md` line that holds the story's reference, `mapcheck.py:149-154`): held, fixed. MS-D5 (MAP-22 substring match, overviews have no allowed place, `mapcheck.py:473-480`): held, fixed. Text lines below are the lines of `refs/map.md` before the fix of that read.
-
-Disagreements reported by read 1: 4, by read 2: 4, by read 3: 3 (three reads, the cap). All 11 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 20, 29 (MAP-2) | `mapcheck.py:59` | every story is open | open is read from `keys.tsv`; a story it does not hold counts as open | row says "(by `keys.tsv`)"; sentence says it |
-| 1 | 48 (MAP-21) | `mapcheck.py:17-19, 442-449` | minutes, hours, days, weeks, months, h, d, w; sources "cards" | also min, hr and decimals; "cards" is only `fit-reason` of a story in the map | row lists the forms and the five texts read |
-| 1 | 22 | `mapcheck.py:627-633` | a failed read is never a crash | only `KeyError`, `IndexError`, `TypeError`, `ValueError`, `StopIteration` are caught | sentence names them and says others are not caught |
-| 1 | 18 | `planrecord.py:82-108` | a bare number fails `build map` and MAP-19 | `build map` rewrites `#123`, `PR 123` and wide dashes, then refuses only a bare number that is left | sentence rewritten |
-| 2 | 20 | `selection.py:333-347` | board iteration source not stated | the live read overrides the snapshot's board iteration | sentence says so |
-| 2 | 47 (MAP-20) | `mapcheck.py:20-22` | a stamp with a space | the stamp may have `T` between date and time | row names both forms |
-| 2 | 12 | `workmap.py:463-466` | most direct dependents (edges, any owner) | counts one per edge, so a dependent with two edges counts twice | wording says so |
-| 2 | 14 | `workmap.py:219-229, 230-232, 260-263` | blocking is the story before it in its lane | the start line names the lane predecessor only with no same-owner prerequisite; a `partial` edge adds a note and, across owners, a between-people check | sentence rewritten |
-| 3 | 12 | `workmap.py:23-31, 103-113` | order by the listed values only | no Priority sorts after Low, no kind counts as `chore`, an unknown kind or size sorts last, no Complexity sorts after Complex | sentence added |
-| 3 | 11 | `workmap.py:331-336` | a proposal exists for a task below `tasks.min_stories`, into the largest task | the largest task itself never gets a proposal | clause added |
-| 3 | 43 (MAP-16) | `mapcheck.py:344` | size counts match the map | the `By size` line is found by a substring test, so extra text after the counts passes | clause added |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 43 (MAP-16) | `mapcheck.py:346-356` | table rows match the map | only the row count is compared with the story count | row says the rows are counted, not compared |
-| 1n | 44 (MAP-17) | `mapcheck.py:365-372` | a repository to link | a repository the config names | row says so |
-| 1n | 49 (MAP-22) | `mapcheck.py:473-475` | the generated branch-role lines are the one allowed place | any `PLAN.md` line of the shape `- ... is ... (from ...)` is exempt | row names the shape |
-| 1n | 46 (MAP-19) | `mapcheck.py:419` | repeats the render test | a problem whose context holds "dash" is dropped, so only the bare-number test remains | sentence says so |
-| 1n | 65 (Stops) | `workmap.py:313-316` | only a cycle fails with no code | a task id two pairs would share also fails with exit 1 and no code | sentence added |
-| 2n | 44 (MAP-17) | `mapcheck.py:374` | a text the build shortened is exempt | a fenced worker text ending in `...` before its closing sign is exempt too | row says so |
-| 2n | 33 (MAP-6) | `mapcheck.py:133` | people in a between-people check are the exceptions | a plain substring test over the whole start text | row says so |
-| 3n | 29 (MAP-2) | `mapcheck.py:59-67` | an `include` ruling exempts the issue | the exemption is from the iteration test only | row says so |
-
-Left after the last read (notes, or a code question for the owner): MAP-3's parenthetical copies the code's own message wording; `E-ITER-OVERWRITE-REFUSED` reaches these verbs only after an earlier stop (`state.py:179-192`); `ruling add` checks an `assignee-remove` login against `ongoing.tsv` while `build map` and MAP-12 read `issues.tsv` (code question); MAP-19 drops any problem whose 25-character context holds the word "dash" (`mapcheck.py:419`, code question); MAP-4 would flag a self-edge that `lanes_for` ignores (code question).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index 93f5ebefd..000000000
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
+++ /dev/null
@@ -1,75 +0,0 @@
-Status: STUB
-
-# Drift sweep, I-2d: independent reads of each ref
-
-
-Method: for each ref the editing task re-reads the code line of every verification row it owns (table B, table U) and decides whether a table U row holds; then a fresh read-only `reflect-reviewer` reads the ref against the code with no edit notes and no verification tables; every disagreement it reports is re-read at the code line by the editing task and fixed when it holds; a new fresh reader repeats, three reads at most per ref. Row columns: read number, text line (of the ref before that read's fix), code (file and lines), what the text said, what the code does, what changed. A fix made from a read's "notes" part is a row too, with read number followed by "n".
-
-## refs/map.md (Task 1)
-
-Code read: `scripts/lib/mapcheck.py` (every `map_N` and `check`), `workmap.py`, `planrecord.py`, `render.py`, `assignment.py`, `rulings.py`, `selection.py`, the `build map` and `check map` verbs of `scripts/iterplan.py`.
-
-Verification rows owned: B5 (MAP-10 gate test only when the gate is not `none`, `mapcheck.py:212`): held, fixed. MS-D1 (every check can fail with "the check could not read the map", `mapcheck.py:621-637`): held, fixed. MS-D2 (MAP-7 tests every `PLAN.md` line that holds the story's reference, `mapcheck.py:149-154`): held, fixed. MS-D5 (MAP-22 substring match, overviews have no allowed place, `mapcheck.py:473-480`): held, fixed. Text lines below are the lines of `refs/map.md` before the fix of that read.
-
-Disagreements reported by read 1: 4, by read 2: 4, by read 3: 3 (three reads, the cap). All 11 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 20, 29 (MAP-2) | `mapcheck.py:59` | every story is open | open is read from `keys.tsv`; a story it does not hold counts as open | row says "(by `keys.tsv`)"; sentence says it |
-| 1 | 48 (MAP-21) | `mapcheck.py:17-19, 442-449` | minutes, hours, days, weeks, months, h, d, w; sources "cards" | also min, hr and decimals; "cards" is only `fit-reason` of a story in the map | row lists the forms and the five texts read |
-| 1 | 22 | `mapcheck.py:627-633` | a failed read is never a crash | only `KeyError`, `IndexError`, `TypeError`, `ValueError`, `StopIteration` are caught | sentence names them and says others are not caught |
-| 1 | 18 | `planrecord.py:82-108` | a bare number fails `build map` and MAP-19 | `build map` rewrites `#123`, `PR 123` and wide dashes, then refuses only a bare number that is left | sentence rewritten |
-| 2 | 20 | `selection.py:333-347` | board iteration source not stated | the live read overrides the snapshot's board iteration | sentence says so |
-| 2 | 47 (MAP-20) | `mapcheck.py:20-22` | a stamp with a space | the stamp may have `T` between date and time | row names both forms |
-| 2 | 12 | `workmap.py:463-466` | most direct dependents (edges, any owner) | counts one per edge, so a dependent with two edges counts twice | wording says so |
-| 2 | 14 | `workmap.py:219-229, 230-232, 260-263` | blocking is the story before it in its lane | the start line names the lane predecessor only with no same-owner prerequisite; a `partial` edge adds a note and, across owners, a between-people check | sentence rewritten |
-| 3 | 12 | `workmap.py:23-31, 103-113` | order by the listed values only | no Priority sorts after Low, no kind counts as `chore`, an unknown kind or size sorts last, no Complexity sorts after Complex | sentence added |
-| 3 | 11 | `workmap.py:331-336` | a proposal exists for a task below `tasks.min_stories`, into the largest task | the largest task itself never gets a proposal | clause added |
-| 3 | 43 (MAP-16) | `mapcheck.py:344` | size counts match the map | the `By size` line is found by a substring test, so extra text after the counts passes | clause added |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 43 (MAP-16) | `mapcheck.py:346-356` | table rows match the map | only the row count is compared with the story count | row says the rows are counted, not compared |
-| 1n | 44 (MAP-17) | `mapcheck.py:365-372` | a repository to link | a repository the config names | row says so |
-| 1n | 49 (MAP-22) | `mapcheck.py:473-475` | the generated branch-role lines are the one allowed place | any `PLAN.md` line of the shape `- ... is ... (from ...)` is exempt | row names the shape |
-| 1n | 46 (MAP-19) | `mapcheck.py:419` | repeats the render test | a problem whose context holds "dash" is dropped, so only the bare-number test remains | sentence says so |
-| 1n | 65 (Stops) | `workmap.py:313-316` | only a cycle fails with no code | a task id two pairs would share also fails with exit 1 and no code | sentence added |
-| 2n | 44 (MAP-17) | `mapcheck.py:374` | a text the build shortened is exempt | a fenced worker text ending in `...` before its closing sign is exempt too | row says so |
-| 2n | 33 (MAP-6) | `mapcheck.py:133` | people in a between-people check are the exceptions | a plain substring test over the whole start text | row says so |
-| 3n | 29 (MAP-2) | `mapcheck.py:59-67` | an `include` ruling exempts the issue | the exemption is from the iteration test only | row says so |
-
-Left after the last read (notes, or a code question for the owner): MAP-3's parenthetical copies the code's own message wording; `E-ITER-OVERWRITE-REFUSED` reaches these verbs only after an earlier stop (`state.py:179-192`); `ruling add` checks an `assignee-remove` login against `ongoing.tsv` while `build map` and MAP-12 read `issues.tsv` (code question); MAP-19 drops any problem whose 25-character context holds the word "dash" (`mapcheck.py:419`, code question); MAP-4 would flag a self-edge that `lanes_for` ignores (code question).
-
-## refs/select.md (Task 2)
-
-Code read: `scripts/lib/selection.py` (all of it), `rulings.py`, `writeplan.py`, `state.py`, `snapshot.py`, the `select` verb of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B4 (rule 3, an include skips rules 4 to 14, `selection.py:164-165`): held, fixed (the read then showed that rule 16 leaves an owner-added issue in, so only rule 15 can put it out). B6 (the approver's quoted words are also required when the approver records an approver-or-cited kind, `rulings.py:250-259`): held, fixed; `answer` is in the same list (`vocabulary.json:39-46`). MS-D13 (rules 15 and 16 act only on issues still in, `selection.py:237-238`): held, fixed. Sibling sentence of B13 at `select.md:39` ("the other is a ruled `assignee-remove`"): held, fixed (three writes over a set value, `writeplan.py:409`). Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 5, by read 2: 1, by read 3: 3 (three reads, the cap). All 9 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 15 (rule 3) | `selection.py:251-256` | only rules 15 and 16 can still put an include out | rule 16 leaves an `owner-added` issue in; only rule 15 can put it out | row says so |
-| 1 | 27 (rule 15) | `selection.py:113-119` | the stricter of the config and the live read | an unknown or missing live read leaves the config value; a repository missing from the access map counts as none | clause added |
-| 1 | 33 (guarantees) | `selection.py:270-274` | accounting: in plus out is all, no closed issue in, second pass equal | also every reason is in the closed list of its side | clause added |
-| 1 | 19 (rule 7) | `selection.py:59-69, 299-319` | authors of the pull requests that close or name it | only those `ongoing.tsv` lists as `closes:` or `names:`, read from the current snapshot (none without one); a branch with no slash adds no login | clause added |
-| 1 | 47 (Stops) | `iterplan.py:1534`, `state.py:179-192, 716-723`, `rulings.py:55` | `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RULING-INVALID`, `E-ITER-RUN-LOCKED` are stops of `select` | `select` checks no file it writes, so the overwrite code appears only with an earlier stop; the ruling code is raised by `ruling add`; a missing `facts.json` is `E-ITER-RUN-NOT-FOUND` | sentence rewritten |
-| 2 | 39 (rulings) | `vocabulary.json:382-411`, `state.py:410` | a `person` ruling is read by rule 15 | the kind is listed under wave 6 only, so it marks wave 6 stale and not wave 5 | clause added |
-| 3 | 5 | `selection.py:353-358, 379-383`, `rulings.py:197-221` | card dependencies and `dependency` rulings are hard prerequisites | only a value of the form of a story key counts; another form is ignored without a message | clause added |
-| 3 | 39 (rulings) | `writeplan.py:488-490, 492-508, 556-558` | a `move` ruling writes the Iteration at `apply` | only when the Iteration write is on and the issue is open in the live read; a `board-add` row comes first when it is off the board | clause added |
-| 3 | 47 (Stops) | `iterplan.py:192-204, 391-393` | a run without `facts.json` is `E-ITER-RUN-NOT-FOUND` | a missing or unreadable `config.lock.json` and a missing run folder give it too (exit 2); a missing `--run` is `E-ITER-USAGE` | sentence rewritten |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 15 (rule 3) | `selection.py:167-170` | "older iteration" and a list of skipped rules without carried over and the fit rule | rule 4 is any other iteration; rules 5 and 14 are skipped too | list completed |
-| 1n | 5 | `selection.py:322-401` | the facts come from the cards, themes, link tables and a few files | also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv`, `live/plan-facts.tsv` | list completed |
-| 2n | 24, 25 (rules 12, 13) | `selection.py:100-110` | a question of the card | only a line of `open-questions` with exactly three parts separated by a bar counts | clause added to rule 12 |
-| 2n | 28 (rule 16) | `selection.py:244-256` | the detail says it starts after the prerequisite | with several prerequisites the detail names the last in plain string order | clause added |
-| 3n | 5 | `selection.py:353-378` | the link tables | `plan/buckets.md`, `plan/link-dependencies.tsv` and `blocked-by.tsv` | files named |
-
-Left after the last read (notes, or a code question for the owner): the verb refuses with exit 1 and no `plan/selection.tsv`, but a record line and a receipt are still written (wording of "nothing written"); `ruling add` neither requires a cited source nor limits `dependency` to the session (`rulings.py:243-259`); a `person` ruling does not mark wave 5 stale although `select` reads it (`data/vocabulary.json:382-411`, code question M-4 for the owner); rule 5 and rule 3 return at once so later rules never run for them (the text states it for rule 3 only).
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
index e99d50634..4ce2e2210 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md
@@ -2,7 +2,7 @@
 
 One verb, no worker: `select --run <run dir>`. It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card. It puts every open in-scope issue in or out of the plan with one closed reason and writes `plan/selection.tsv`.
 
-The facts come from the run's own files: the cards, `plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`, `ongoing.tsv`, the pull requests of the current snapshot, the rulings still in force, the config and `facts.json`, and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`. When a live read exists, its state and board iteration of an issue replace the snapshot's. The hard prerequisites of rule 16 are the open blocked-by links, the hard dependencies of the cards, of `buckets.md` and of `link-dependencies.tsv`, and the `dependency` rulings; a prerequisite counts only when it has the form of a story key such as `ABC-12`, so a card token or a `dependency` ruling value of another form is ignored without a message (`ruling add` accepts any non-empty value). Sixteen rules apply, the first match wins, and rules 15 and 16 repeat until nothing changes. No time or capacity figure is a reason. The reasons are the closed lists `select_reasons_in` and `select_reasons_out` of `data/vocabulary.json`; the table below names each reason beside the one rule that gives it.
+The facts come from the run's own files: the cards, `plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`, `ongoing.tsv`, the pull requests of the current snapshot, the rulings still in force, the config and `facts.json`, and also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv` and `live/plan-facts.tsv`. When a live read exists, its state and board iteration of an issue replace the snapshot's. The hard prerequisites of rule 16 are the open blocked-by links, the hard dependencies of the cards, of `buckets.md` and of `link-dependencies.tsv`, and the `dependency` rulings; a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key such as `ABC-12`, so one of another form is ignored without a message (`ruling add` accepts any non-empty value). Sixteen rules apply, the first match wins, and rules 15 and 16 repeat until nothing changes. No time or capacity figure is a reason. The reasons are the closed lists `select_reasons_in` and `select_reasons_out` of `data/vocabulary.json`; the table below names each reason beside the one rule that gives it.
 
 ## The sixteen rules
 
@@ -36,7 +36,7 @@ What the verb guarantees:
 
 ## Rulings that change it
 
-`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's own words); `exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source); and `dependency` (the session). A `person` ruling is read by rule 15, where it leaves only the person it names; it marks wave 6 stale and does not mark this wave stale (the data lists the kind under wave 6 only), so `select` is rerun by hand after one is recorded. An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it: the answers it uses are those written in the card's open questions. When the approver is the one who records an `exclude`, `umbrella-real-work`, `gate`, `card`, `person` or `answer` ruling, the approver's quoted words are required as its source too (`ruling add` exits 4 without them). A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand, and only when the Iteration write is switched on in the config and the issue is open in the live read (a `board-add` row comes first when the issue is not on the board and that write is on) (one of three writes over a set value: this Iteration, a ruled `assignee-remove` login and the Status over `Backlog`).
+`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move` (the approver only, with the approver's own words); `exclude`, `umbrella-real-work`, `gate`, `card` and `person` (the approver, or the session with a cited source); and `dependency` (the session). A `person` ruling is read by rule 15, where it leaves only the person it names; it marks wave 6 stale and does not mark this wave stale (the data lists the kind under wave 6 only), so `select` is rerun by hand after one is recorded. An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it: the answers it uses are those written in the card's open questions. When the approver is the one who records an `exclude`, `umbrella-real-work`, `gate`, `card`, `person` or `answer` ruling, the approver's quoted words are required as its source too (`ruling add` exits 4 without them). A `move` ruling to an iteration takes the story out of the plan and writes the Iteration of that one issue at `apply`, by hand, and only when the Iteration write is switched on in the config and the issue is open in the live read (a `board-add` row is planned first when that write is on, as a re-read row when the issue is already on the board). It is one of the two writes over a set value, the other being a ruled `assignee-remove` login; the Status is also written when it holds `Backlog`, which the code counts as not set.
 
 ## Ends when
 
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index e51a23e5a..e1f0abc07 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -374,7 +374,9 @@ SELECT_RULING_PHRASES = [
     "A `person` ruling is read by rule 15",
     "An `answer` ruling (the approver, or the session with a cited source) marks this wave stale, but `select` reads no value from it",
     "the approver's quoted words are required as its source too (`ruling add` exits 4 without them)",
-    "one of three writes over a set value: this Iteration, a ruled `assignee-remove` login and the Status over `Backlog`",
+    "It is one of the two writes over a set value, the other being a ruled `assignee-remove` login",
+    "the Status is also written when it holds `Backlog`, which the code counts as not set",
+    "a `board-add` row is planned first when that write is on, as a re-read row when the issue is already on the board",
 ]
 # the guarantees list restates rule 16, so it is pinned too
 SELECT_TEXT_PHRASES = [
@@ -818,7 +820,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "appears only when the run already holds a stop, because `select` checks no file it writes",
         "is raised by `ruling add`, not by `select`",
         "are each `E-ITER-RUN-NOT-FOUND` (exit 2); a missing `--run` is `E-ITER-USAGE`",
-        "so a card token or a `dependency` ruling value of another form is ignored without a message",
+        "a card's `hard-depends-on` token or a `dependency` ruling value counts only when it has the form of a story key",
         "`plan/buckets.md` (the themes and their dependencies), `plan/link-dependencies.tsv`, `blocked-by.tsv`",
         "and only when the Iteration write is switched on in the config and the issue is open in the live read",
     ],

Earlier blocking findings of this start (empty on the first review): F1.1 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md:39 anchor=writeplan.py:4-7 chk=amiss:n,false:y,harm:n,constraint:n family=set-value-writes fix=restore two writes over a set value and say the Status over Backlog separately: the new text said three writes over a set value, counting the Status over Backlog, but the code counts Backlog as not set

Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md:39:`select` reads the rulings recorded with `ruling add`, on the next run: `include` and `move`
src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md:9:- A row is never written over a value that is already set. A write row is written only when th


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
