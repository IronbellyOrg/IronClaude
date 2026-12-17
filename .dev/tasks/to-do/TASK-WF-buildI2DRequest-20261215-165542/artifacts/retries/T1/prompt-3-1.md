5d6823030a804edeef0ffde972743adaacba3085
Review one task for spec compliance.

Task brief: ## Task 1: Read `S/refs/map.md` against `mapcheck.py` and fix every disagreement

Edit `S/refs/map.md`. Code to read: `S/scripts/lib/mapcheck.py` (every `map_N` function and the runner that collects them), `assignment.py`, `rulings.py`, `workmap.py`. Rows of the verification this task owns: B5 (MAP-10 "never decides a gate" is tested only when the story's gate is not `none`, `mapcheck.py:212`), MS-D1 (every MAP check can also fail with "the check could not read the map", `mapcheck.py:621-637`), MS-D2 (MAP-7 tests every `PLAN.md` line that holds the story's reference, not only its row), MS-D5 (MAP-22 is a substring match, so a short branch name fails on any word containing it, and overviews have no allowed place). Then run the independent read of the Constraints on `S/refs/map.md`, fix, and repeat. Add a key phrase with a paired negative to `MAP_CONDITIONS` for each condition added. Append the ledger section for `map.md`. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/map.md` states the MAP-10 gate condition, the unreadable-map failure, the MAP-7 whole-line test and the MAP-22 substring and overview behaviour as `mapcheck.py` implements them, each re-read at its code line.
- The ledger section for `map.md` lists the code read, the disagreement count of each independent read (at most three reads), what changed per disagreement that held, and what was left; the last read reported no disagreement that matters, or the section says what is left and why.
- Each added condition has a `MAP_CONDITIONS` phrase and a paired negative in `tests/skills/test_iteration_plan_protocol.py`; dropping the phrase from a copy of `map.md` fails the check; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T1.AC1; T1.AC2; T1.AC3; T1.AC4
T1.AC1: `S/refs/map.md` states the MAP-10 gate condition, the unreadable-map failure, the MAP-7 whole-line test and the MAP-22 substring and overview behaviour as `mapcheck.py` implements them, each re-read at its code line.
T1.AC2: The ledger section for `map.md` lists the code read, the disagreement count of each independent read (at most three reads), what changed per disagreement that held, and what was left; the last read reported no disagreement that matters, or the section says what is left and why.
T1.AC3: Each added condition has a `MAP_CONDITIONS` phrase and a paired negative in `tests/skills/test_iteration_plan_protocol.py`; dropping the phrase from a copy of `map.md` fails the check; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
T1.AC4: No `.py` file outside `tests/` changed.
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
Start sha: 5d6823030a804edeef0ffde972743adaacba3085
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
index f3c6851bd..7d7e01175 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
@@ -8,45 +8,45 @@ Two verbs, no worker, both pure functions of the run's files: the same inputs al
 What the map holds:
 
 - Lanes per owner: the connected pieces of one owner's stories over the `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological order. An edge between two owners never shares a lane; it becomes a start check "between people".
-- Features and tasks: one task per person and feature that has a story of theirs, named `<feature id>-<person id>`. A `task-merge` proposal exists for a task that holds fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset), and only into that person's largest task (ties go to the feature listed first in the config). The task id must also be unique: the build refuses a task id that two different pairs of feature and person would share. A merge takes effect only with the approver's `task-merge` ruling.
-- Story order in a lane: a story comes after its prerequisites; among stories that are free to go first, the order is the card's priority proposal (Urgent, High, Medium, Low), then its kind (gap-closer, enhancement, bug-fix, docs, test, chore, decision), then the story with the most direct dependents (`hard`, `partial` or `planned-order` edges, any owner), then the board's Complexity (Simple, Medium, Complex), then the size (smallest first), then the key. Two stories joined by a merge-scope link are ordered by that same key unless that would close a cycle. Lanes are listed by their best story.
+- Features and tasks: one task per person and feature that has a story of theirs, named `<feature id>-<person id>`. A `task-merge` proposal exists for a task that holds fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset), and only into that person's largest task (ties go to the feature listed first in the config); the largest task itself never gets a proposal, even when it is below the minimum. The task id must also be unique: the build refuses a task id that two different pairs of feature and person would share. A merge takes effect only with the approver's `task-merge` ruling.
+- Story order in a lane: a story comes after its prerequisites; among stories that are free to go first, the order is the card's priority proposal (Urgent, High, Medium, Low), then its kind (gap-closer, enhancement, bug-fix, docs, test, chore, decision), then the story with the most direct dependents (counted as `hard`, `partial` and `planned-order` edges that point to it from a story of the plan, any owner, so a dependent with two edges to it counts twice), then the board's Complexity (Simple, Medium, Complex), then the size (smallest first), then the key. A story with no Priority proposal, or one outside the four, sorts after Low; a card with no kind counts as `chore` and a kind outside the list sorts last; a story with no Complexity on the board sorts after Complex; a size outside the list sorts last. Two stories joined by a merge-scope link are ordered by that same key unless that would close a cycle. Lanes are listed by their best story.
 - Write intents: only the assignee changes the plan needs. An `assignee-add` for a story whose owner is not assigned yet, and an `assignee-remove` only for a login the approver's `assignee-remove` ruling names; every other login that is assigned stays and becomes a start check. Each intent says whether the writer account lacks write access to the repository and who could make the write instead. The other board writes are planned at wave 10, not here.
-- Start lines: a story starts now only when nothing blocks it. Blocking is the story before it in its lane, a `hard` or `planned-order` prerequisite that is not planned (an outside item), a prerequisite of another owner (a start check "between people"), a world state, or another assigned login. Edges to a closed story are ignored, a `completion` or `conditional` edge only adds a note, and for a merge-scope pair across two owners only the later story waits.
+- Start lines: a story starts now only when nothing blocks it. Blocking is the story before it in its lane (the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner; otherwise it names that prerequisite), a `hard` or `planned-order` prerequisite that is not planned (an outside item), a prerequisite of another owner (a start check "between people"), a world state, or another assigned login. Edges to a closed story are ignored, a `completion` or `conditional` edge only adds a note, a `partial` edge adds a note and, when the other story has another owner, a start check "between people", and for a merge-scope pair across two owners only the later story waits.
 - Also in `plan/map.json`: each theme with its feature, reason and proposed owner, the owners each story has had in earlier builds (the previous `plan/map.json` is an input of the build), the task-merge proposals and merges, and a `problems` list.
 - Counts: `plan/map.json` holds the counts of stories, tasks, features and lanes, and per owner the stories and the lanes that start now, and the stories by size over all owners. Each overview repeats its owner's story count, size counts and lane counts. `PLAN.md` has no count block.
 
-Owner-facing text goes through `lib/render.py`: every issue and pull request is named as repository, number and title, never as a bare number (a bare number fails `build map` and MAP-19), and no wide dash is used.
+Owner-facing text goes through `lib/render.py`: every issue and pull request is named as repository, number and title, never as a bare number, and no wide dash is used. `build map` first rewrites a bare `#123` to `number 123`, a bare `PR 123` to `pull request 123` and a wide dash to a hyphen, and refuses (exit 1, nothing written) when a bare number is still left in the text; MAP-19 repeats the bare-number test over the written texts (MAP-18 tests the dashes).
 
-MAP-2 (every story is open and on the board in this iteration, the ending one or none) honours an approver's `include` ruling for a story still on an older iteration, as select rule 3 does; a later `exclude` or `move` ruling overrules it.
+MAP-2 (every story is open and on the board in this iteration, the ending one or none) reads the state of a story from the snapshot's `keys.tsv` (a live read does not change it, as it does for `select`, and a story `keys.tsv` does not hold counts as open), takes the board iteration from the live read when one exists, and honours an approver's `include` ruling for a story still on an older iteration, as select rule 3 does; a later `exclude` or `move` ruling overrules it.
 
-A failed MAP check prints one result line with the number of problems and the first one, which starts with its check id (`MAP-1` to `MAP-26`); every problem, one per line with its check id, is in the `errors` list of that call's receipt file in the run's `receipts/` folder. Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.
+A failed MAP check prints one result line with the number of problems and the first one, which starts with its check id (`MAP-1` to `MAP-26`); every problem, one per line with its check id, is in the `errors` list of that call's receipt file in the run's `receipts/` folder. Any MAP check can also fail with the problem `the check could not read the map` and the name of the error (a `KeyError`, `IndexError`, `TypeError`, `ValueError` or `StopIteration` inside the check, for example a key missing from `plan/map.json` or from another run file, or a value of the wrong type): that is a failure of that check, not a crash. An error of any other kind is not caught. Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.
 
 ## The 26 checks
 
 | MAP check | What it checks |
 |---|---|
 | `MAP-1` | The selected issues, the stories of the map and the assignment rows are the same set. |
-| `MAP-2` | Every story is open. Its board iteration is empty, the plan's iteration or the ending one; an issue the approver's include ruling put in is exempt. |
+| `MAP-2` | Every story is open (by `keys.tsv`). Its board iteration is empty, the plan's iteration or the ending one; an issue the approver's include ruling put in is exempt from this iteration test, not from the open test. |
 | `MAP-3` | Sections 1 and 5 of `PLAN.md` equal what `plan/map.json` rebuilds (story, link, start line, lane, gate). |
 | `MAP-4` | Two stories of one owner joined by a lane edge (hard, partial or planned-order) sit in one lane, the prerequisite first. |
 | `MAP-5` | A story that starts now is first in its lane and waits for nothing (no earlier story, no other person, no outside item, no world state, no assignee check); a story that waits for a world state names who settles it. |
-| `MAP-6` | The start line of a story makes only its owner the actor; the people named in a between-people check and the writer of an assignee check are the exceptions. |
-| `MAP-7` | A story that changed owner during the run no longer shows the earlier owner's name on its row, except inside a between-people mention. |
+| `MAP-6` | The start line of a story makes only its owner the actor; the people named in a between-people check and the writer of an assignee check are the exceptions. The test is a plain substring match of every other configured person's name over the whole start text, so a resolver or a scope that holds such a name fails too. |
+| `MAP-7` | A story that changed owner during the run no longer shows the earlier owner's name on any `PLAN.md` line that holds the story's reference (not only its row), except inside a between-people mention. Only `PLAN.md` is tested, not the overviews. |
 | `MAP-8` | For each dependency between two planned stories, the dependent story is named in section 4 or 5 of `PLAN.md`; for each overlap between two planned stories, both issues are named in section 7. |
 | `MAP-9` | The gate of a story in the map is its card's gate, a gate other than none shows in section 11 of `PLAN.md`, and no gate sits on a selected issue that is outside the map. |
-| `MAP-10` | A recommended answer to an open question never decides a gate and never says to start now against the story's start line. |
+| `MAP-10` | A recommended answer to an open question never decides a gate (tested only when the story's gate is not `none`) and never says to start now against the story's start line (tested for every story in the map). |
 | `MAP-11` | A between-people start check names the real owner of the story it waits for. |
 | `MAP-12` | Every planned `assignee-remove` has an approved `assignee-remove` ruling; the owner of each story is assigned or planned to be; every other assigned login stays only with a ruled removal or a start check. |
 | `MAP-13` | The owner of each story is active, has write access to its repository, has every capability the card needs and, for a person on a light load, the story fits the light profile (the owner must pass the candidate test of `assign`, except that the `shared-scope` exclusion of the light profile is not tested here). |
 | `MAP-14` | A story given to someone other than its area owner got there by a person ruling or by picked-up work, or the area owner is not a candidate (tested as in MAP-13, without the light profile's `shared-scope` exclusion). |
 | `MAP-15` | The link slices have no problems and an `apply links` dry run changes no file (it passes when the run has no link slices, and is skipped when the check has no run folder). |
-| `MAP-16` | Each overview's story count, lane counts (and how many start now), size counts and table rows match the map, and every owner has an overview. |
-| `MAP-17` | Every story has a repository and a number to link, and no note is cut off with an ellipsis (a text the build shortened on purpose is exempt). |
+| `MAP-16` | Each overview's story count, lane counts (and how many start now), size counts match the map (the `By size` line is found by a plain substring test, so extra text after the expected counts passes), the number of table rows equals the owner's story count (the rows are counted, not compared), and every owner of a story has an overview. |
+| `MAP-17` | Every story has a number to link and a repository the config names, and no note is cut off with an ellipsis (a text the build shortened on purpose is exempt, and so is a fenced worker text that ends in `...` before its closing sign). |
 | `MAP-18` | No dash wider than a hyphen appears in `PLAN.md` or an overview. |
 | `MAP-19` | The owner-facing texts pass the render rules of `lib/render.py` (every issue named as repository, number and title). |
-| `MAP-20` | Every time in the texts is followed by its zone label, and the label is the configured zone. |
-| `MAP-21` | No number with a time unit (minutes, hours, days, weeks, months, or h, d, w after a number) is used as a reason (selection, assignment, rulings, cards, answers). |
-| `MAP-22` | No branch name of 3 or more characters that the run knows (the role branches of the repositories in the facts and the branches in `ongoing.tsv`) appears in `PLAN.md` or an overview; the generated branch-role lines of `PLAN.md` are the one allowed place. |
+| `MAP-20` | Every time in the texts (a stamp of the form `2026-12-12 05:56` or `2026-12-12T05:56`, with optional seconds and offset) is followed at once by its zone label, a short name and the zone in brackets, and the zone is the configured one. |
+| `MAP-21` | No number with a time unit (minutes or min, hours or hr, days, weeks, months, or h, d, w after a number; a decimal such as 1.5 hours counts) is used as a reason. The texts read are the detail and reason of each selection row, the detail of each assignment row, the reason of each ruling in force, the `fit-reason` field of the card of each story in the map (no other card field), and the answer of each question. |
+| `MAP-22` | No branch name of 3 or more characters that the run knows (the role branches of the repositories in the facts and the branches in `ongoing.tsv`) appears in `PLAN.md` or an overview; the one allowed place is a `PLAN.md` line of the form `- <text> is <text> (from <text>)`, which the generated branch-role lines have, and an overview has no allowed place. The test is a plain substring match, so a short branch name fails on any word that contains it. |
 | `MAP-23` | Every ruling in force has a known kind, a reason, a source and a known person (or the session) as author; a ruling kind only the approver may record is recorded by the approver and its source carries the approver's quoted words. |
 | `MAP-24` | Each lane holds stories of its one owner. |
 | `MAP-25` | The tasks are consistent: ids are unique and each id is `<feature id>-<person id>`; each task's person has a story in the plan; a merged task is named by one host, is not also a task and ends with its host's person (no merge across people); each person and feature with stories has a task or a host that merged it; every story sits in its own person's task or in the host that merged it, and the stories of the tasks are the stories of the plan, with every story's task one of the plan's tasks; each merge in the record matches the host's list and has a task-merge ruling. |
@@ -62,4 +62,4 @@ Only the approver can record `feature`, `task-merge`, `assignee-remove`, `pipeli
 
 ## Stops
 
-`E-ITER-RULING-INVALID` (from `ruling add`), `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`. A cycle among one owner's stories makes `build map` fail with exit 1 and the message `<person>: a cycle among <keys>`, with no error code; no code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`.
+`E-ITER-RULING-INVALID` (from `ruling add`), `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`. A cycle among one owner's stories makes `build map` fail with exit 1 and the message `<person>: a cycle among <keys>`, with no error code; no code of this wave raises `E-ITER-ROUTE-MISSING` or `E-ITER-NO-OWNER`. A task id that two pairs of feature and person would share also makes `build map` fail with exit 1 and no error code (the problem names both pairs).

diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 219f161a5..4f9363dd0 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -395,12 +395,54 @@ def check_select_rules(skill: Path) -> None:
 # One key phrase per condition the code of that check enforces. A row that drops a condition fails the map check, because the
 # id comparison below cannot see a changed condition that keeps its id.
 MAP_CONDITIONS = {
+    "MAP-2": [
+        "Every story is open (by `keys.tsv`)",
+        "is exempt from this iteration test, not from the open test",
+    ],
+    "MAP-6": [
+        "The test is a plain substring match of every other configured person's name over the whole start text"
+    ],
+    "MAP-7": [
+        "on any `PLAN.md` line that holds the story's reference (not only its row)",
+        "Only `PLAN.md` is tested, not the overviews",
+    ],
+    "MAP-10": [
+        "(tested only when the story's gate is not `none`)",
+        "(tested for every story in the map)",
+    ],
     "MAP-13": [
         "is active",
         "has write access to its repository",
         "has every capability the card needs",
         "the story fits the light profile",
     ],
+    "MAP-16": [
+        "the number of table rows equals the owner's story count",
+        "so extra text after the expected counts passes",
+        "(the rows are counted, not compared)",
+        "and every owner of a story has an overview",
+    ],
+    "MAP-17": [
+        "a repository the config names",
+        "a fenced worker text that ends in `...` before its closing sign",
+    ],
+    "MAP-20": [
+        "or `2026-12-12T05:56`",
+        "is followed at once by its zone label, a short name and the zone in brackets",
+    ],
+    "MAP-21": [
+        "minutes or min, hours or hr",
+        "a decimal such as 1.5 hours counts",
+        "the detail of each assignment row",
+        "the reason of each ruling in force",
+        "and the answer of each question",
+        "the `fit-reason` field of the card of each story in the map (no other card field)",
+    ],
+    "MAP-22": [
+        "a `PLAN.md` line of the form `- <text> is <text> (from <text>)`, which the generated branch-role lines have",
+        "and an overview has no allowed place",
+        "The test is a plain substring match, so a short branch name fails on any word that contains it",
+    ],
     "MAP-23": [
         "a known kind",
         "a reason, a source",
@@ -718,6 +760,27 @@ REF_PHRASES: dict[str, list[str]] = {
         "`task-merge` ruling names the small task and the host proposed by the last `build map`",
         "with no error code; no code of this wave raises `E-ITER-ROUTE-MISSING`",
         "for a merge-scope pair across two owners only the later story waits",
+        "Any MAP check can also fail with the problem `the check could not read the map`",
+        "An error of any other kind is not caught",
+        "`build map` first rewrites a bare `#123` to `number 123`",
+        "reads the state of a story from the snapshot's `keys.tsv`",
+        "takes the board iteration from the live read when one exists",
+        "the largest task itself never gets a proposal, even when it is below the minimum",
+        "a card with no kind counts as `chore` and a kind outside the list sorts last",
+        "with no Priority proposal, or one outside the four, sorts after Low",
+        "a story with no Complexity on the board sorts after Complex",
+        "a size outside the list sorts last",
+        "a story `keys.tsv` does not hold counts as open",
+        "a live read does not change it, as it does for `select`",
+        "refuses (exit 1, nothing written) when a bare number is still left in the text",
+        "MAP-19 repeats the bare-number test over the written texts (MAP-18 tests the dashes)",
+        "otherwise it names that prerequisite",
+        "from another run file, or a value of the wrong type",
+        "a `KeyError`, `IndexError`, `TypeError`, `ValueError` or `StopIteration` inside the check",
+        "so a dependent with two edges to it counts twice",
+        "the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner",
+        "a `partial` edge adds a note and, when the other story has another owner, a start check",
+        "also makes `build map` fail with exit 1 and no error code (the problem names both pairs)",
     ],
     "select.md": [
         "It refuses (exit 1, nothing written) unless wave 4 ended, and when an issue has no card",

diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index 64e2b9a55..000000000
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
+++ /dev/null
@@ -1,5 +0,0 @@
-Status: STUB
-
-# Drift sweep, I-2d: independent reads of each ref
-
-<!-- TODO: one section per ref -->

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index 996b9c455..000000000
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
+++ /dev/null
@@ -1,35 +0,0 @@
-Status: STUB
-
-# Drift sweep, I-2d: independent reads of each ref
-
-
-Method: for each ref the editing task re-reads the code line of every verification row it owns (table B, table U) and decides whether a table U row holds; then a fresh read-only `reflect-reviewer` reads the ref against the code with no edit notes and no verification tables; every disagreement it reports is re-read at the code line by the editing task and fixed when it holds; a new fresh reader repeats, three reads at most per ref.
-
-
-Method: for each ref the editing task re-reads the code line of every verification row it owns (table B, table U) and decides whether a table U row holds; then a fresh read-only `reflect-reviewer` reads the ref against the code with no edit notes and no verification tables; every disagreement it reports is re-read at the code line by the editing task and fixed when it holds; a new fresh reader repeats, three reads at most per ref.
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
-Also fixed from the notes of the reads (each re-read at its code line): MAP-16 "table rows match" (`mapcheck.py:346-356` counts rows only); MAP-17 "a repository" (the config's repository, `:365-372`) and the fenced-text exemption (`:374`); MAP-22 allowed place (any line of the shape `- ... is ... (from ...)`, `:473-475`); MAP-6 substring test (`:133`); MAP-19 repeats the bare-number test only (`:419`); MAP-2 `include` exempts the iteration test only (`:59-67`); Stops lacks the task-id collision (`workmap.py:313-316`).
-
-Left after the last read (notes, or a code question for the owner): MAP-3's parenthetical copies the code's own message wording; `E-ITER-OVERWRITE-REFUSED` reaches these verbs only after an earlier stop (`state.py:179-192`); `ruling add` checks an `assignee-remove` login against `ongoing.tsv` while `build map` and MAP-12 read `issues.tsv` (code question); MAP-19 drops any problem whose 25-character context holds the word "dash" (`mapcheck.py:419`, code question); MAP-4 would flag a self-edge that `lanes_for` ignores (code question).
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 288a72abc..4f9363dd0 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -419,6 +419,8 @@ MAP_CONDITIONS = {
     "MAP-16": [
         "the number of table rows equals the owner's story count",
         "so extra text after the expected counts passes",
+        "(the rows are counted, not compared)",
+        "and every owner of a story has an overview",
     ],
     "MAP-17": [
         "a repository the config names",
@@ -431,9 +433,13 @@ MAP_CONDITIONS = {
     "MAP-21": [
         "minutes or min, hours or hr",
         "a decimal such as 1.5 hours counts",
+        "the detail of each assignment row",
+        "the reason of each ruling in force",
+        "and the answer of each question",
         "the `fit-reason` field of the card of each story in the map (no other card field)",
     ],
     "MAP-22": [
+        "a `PLAN.md` line of the form `- <text> is <text> (from <text>)`, which the generated branch-role lines have",
         "and an overview has no allowed place",
         "The test is a plain substring match, so a short branch name fails on any word that contains it",
     ],
@@ -765,6 +771,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "a story with no Complexity on the board sorts after Complex",
         "a size outside the list sorts last",
         "a story `keys.tsv` does not hold counts as open",
+        "a live read does not change it, as it does for `select`",
+        "refuses (exit 1, nothing written) when a bare number is still left in the text",
+        "MAP-19 repeats the bare-number test over the written texts (MAP-18 tests the dashes)",
+        "otherwise it names that prerequisite",
+        "from another run file, or a value of the wrong type",
+        "a `KeyError`, `IndexError`, `TypeError`, `ValueError` or `StopIteration` inside the check",
         "so a dependent with two edges to it counts twice",
         "the start line names it only when the story has no `hard` or `planned-order` prerequisite of the same owner",
         "a `partial` edge adds a note and, when the other story has another owner, a start check",

Earlier blocking findings of this start (empty on the first review): F2.1 ac=T1.AC3 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md:20 anchor="Each added condition has a `MAP_CONDITIONS` phrase and a paired negative" chk=amiss:y,false:n,harm:n,constraint:y family=missing-phrase fix=add REF_PHRASES entries for the live-read clause (map.md:20) and the bare-number refusal clause (map.md:18): two added clauses still had no key phrase

Saved-probe re-check hit locations (may be empty): 425:    "MAP-17": [
429:    "MAP-20": [
433:    "MAP-21": [
697:        "when no live read exists, or when the map or the rulings changed after the last one",
767:        "takes the board iteration from the live read when one exists",
770:        "with no Priority proposal, or one outside the four, sorts after Low",
771:        "a story with no Complexity on the board sorts after Complex",
773:        "a story `keys.tsv` does not hold counts as open",
774:        "a live read does not change it, as it does for `select`",
787:        "When a live read exists, its state and board iteration of an issue replace the snapshot's",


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
