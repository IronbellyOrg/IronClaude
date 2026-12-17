a55d6d0d9e19225b3cf534248b1bed2bdefeb93b
Review one task for spec compliance.

Task brief: ## Task 3: Read `S/refs/assign.md` against `assignment.py` and fix every disagreement

Depends on: Task 2

Edit `S/refs/assign.md`. Code to read: `S/scripts/lib/assignment.py` (every rule and split row), `rulings.py`, `S/data/vocabulary.json`. Rows this task owns: B9 (the `dependency` tag: a hard prerequisite counts as unmet in any state that is not `closed`, including no state, `assignment.py:67-71`; the ref says "is still open"), AL-D2 and AL-D3 (rule 5 depends on pair order; rule 6 ties break by theme name and count only selected stories), AL-D4 (a `theme-owner` ruling needs a key and an active person; assign ignores one whose person is not active). Run the independent read of the Constraints on `S/refs/assign.md`, fix, repeat. Add phrases with paired negatives to `ASSIGN_PHRASES`. Append the ledger section for `assign.md`. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/assign.md` states the unmet-prerequisite condition, the rule 5 order dependence, the rule 6 tie-break and count, and the `theme-owner` ruling conditions as `assignment.py` implements them.
- The ledger section for `assign.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has an `ASSIGN_PHRASES` entry and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T3.AC1; T3.AC2; T3.AC3; T3.AC4
T3.AC1: `S/refs/assign.md` states the unmet-prerequisite condition, the rule 5 order dependence, the rule 6 tie-break and count, and the `theme-owner` ruling conditions as `assignment.py` implements them.
T3.AC2: The ledger section for `assign.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
T3.AC3: Each added condition has an `ASSIGN_PHRASES` entry and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
T3.AC4: No `.py` file outside `tests/` changed.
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
Start sha: a55d6d0d9e19225b3cf534248b1bed2bdefeb93b
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
index 8ff13692f..5aca41f3f 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
@@ -1,21 +1,21 @@
 # Wave 6: Assignment
 
-One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. It refuses unless wave 5 ended. It writes `plan/assignment.tsv` and `plan/themes.tsv`.
+One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. It refuses unless wave 5 ended. It writes `plan/assignment.tsv` and `plan/themes.tsv`, both only when every story has a candidate (on `E-ITER-NO-OWNER` it writes neither).
 
 ## Candidate owners
 
 A candidate owner for a story is a person who:
 
 - is active (a leaving or left person is never a candidate, and nothing is removed from any issue here);
-- holds write access to the story's repository: the stricter of the config and the live read (a live read that failed counts as unknown and the config decides, and the receipt of the call lists such owner and repository pairs as "access not verified", and the story's `detail` says so);
+- holds write access to the story's repository: the stricter of the config and the live read (a live read that failed counts as unknown and the config decides, and the receipt of the call lists such owner and repository pairs as "access not verified", only for the owner a story was finally given, and the story's `detail` says so);
 - holds every capability the card's needs list names;
 - and, for a person on a light load, passes the light profile below.
 
 ## The light profile
 
-A light person only gets a story the profile allows: the story's size is one of the profile sizes, its gate is none, and none of the exclusions that the profile's `exclude` list names applies; a profile with an empty list excludes nothing. The list can name these tags: architecture-change (the card names an architecture change), dependency (a hard prerequisite is still open), shared-scope (the story sits in a same-owner or merge-scope pair), permission (its gate is a permission gate), owned-by-other (its area has another owner), and the capability tags design-shaping, security, ruleset and worker-contract. Any other tag the list names is read as a capability tag too. A capability tag excludes a story whose card needs that capability.
+A light person only gets a story the profile allows: the story's size is one of the profile sizes, its gate is none, and none of the exclusions that the profile's `exclude` list names applies; a profile with an empty list excludes nothing. The list can name these tags: architecture-change (the card names an architecture change), dependency (a hard prerequisite of the story is not closed: any state but `closed` counts, a prerequisite with no known state included; the hard prerequisites are those named in `refs/select.md`), shared-scope (the story sits in a same-owner or merge-scope pair), permission (its gate is a permission gate), owned-by-other (its area has another owner), and the capability tags design-shaping, security, ruleset and worker-contract. Any other tag the list names is read as a capability tag too. A capability tag excludes a story whose card needs that capability.
 
-The ceiling for a light person is the lower of the profile's maximum share of the selected stories (in percent, rounded down) and its maximum number of stories when one is set. Rules 6 and 7 stop at the ceiling, with two exceptions. A ruling (a person ruling or a theme-owner ruling) is not stopped by the ceiling. And a story whose theme owner cannot take it goes to the lowest ratio among the candidates still under the ceiling; when every candidate is at the ceiling, the lowest ratio among all of them takes it, because every story needs an owner.
+The ceiling for a light person is the lower of the profile's maximum share of the selected stories (in percent, rounded down) and its maximum number of stories (the config requires both). Rules 6 and 7 stop at the ceiling, with two exceptions. A ruling (a person ruling or a theme-owner ruling) is not stopped by the ceiling. And a story whose theme owner cannot take it goes to the lowest ratio among the candidates still under the ceiling; when every candidate is at the ceiling, the lowest ratio among all of them takes it, because every story needs an owner.
 
 ## The seven rules
 
@@ -24,11 +24,11 @@ The first rule that gives the story an owner wins. The rules are the closed list
 | # | Rule | Gives the story to |
 |---|---|---|
 | 1 | `person-ruling` | the person a `person` ruling names (recorded by the approver, or by the session with a cited source), when that person is a candidate |
-| 2 | `picked-up` | the candidate whose login is in the evidence that the work was picked up (`ongoing.tsv`): the issue's assignees, the authors of the pull requests that close or name it, and the text before the first slash of a matching branch name, read in that order; the first login that is a candidate wins, and a conventional prefix such as fix is not a login |
+| 2 | `picked-up` | the candidate whose login is in the evidence that the work was picked up (`ongoing.tsv`): the issue's assignees, the authors of the pull requests that close or name it, and the text before the first slash of a matching branch name, read in that order; the first login that is a candidate wins, and a conventional prefix such as fix is not a login; the authors are read from the current snapshot, as in `refs/select.md` (with no current snapshot there are none); login matching ignores case; the logins inside each group come in plain sorted order (upper case before lower case), not in GitHub's order: the assignees and the authors of several pull requests by login, the matching branches by full branch name |
 | 3 | `area-owner` | the owner of the story's area (the card names the area, the config names its owner), when that person is a candidate |
-| 4 | `github-assignee` | the first candidate who is already assigned to the issue on GitHub |
-| 5 | `same-owner` | the owner of the partner story of a same-owner pair of wave 4, once that partner is placed (by rules 1 to 4, or by this rule for another partner), when that person is a candidate; repeated until nothing changes |
-| 6 | `theme-owner` | the owner of the story's theme (themes are taken largest first, and a theme in parts such as `name/2` counts as one theme; a theme-owner ruling names an active person, otherwise the owner is proposed as described below); a story whose theme owner is not a candidate goes to a candidate by the lowest ratio (see the light profile for the ceiling) and is recorded as a split story |
+| 4 | `github-assignee` | the first candidate, in plain sorted order of login (upper case before lower case; the snapshot keeps the assignees sorted, not in GitHub's order), who is already assigned to the issue on GitHub |
+| 5 | `same-owner` | the owner of the partner story of a same-owner pair of wave 4, once that partner is placed (by rules 1 to 4, or by this rule for another partner), when that person is a candidate; repeated until nothing changes; the pairs of `plan/same-owner.tsv` are swept in file order, and a story takes the owner of the first partner that is already placed when its pair is met and whose owner is a candidate (a partner placed only later in the same repeat does not count for an earlier pair) |
+| 6 | `theme-owner` | the owner of the story's theme (themes are taken largest first by their number of selected stories, ties by theme name, and a theme in parts such as `name/2` counts as one theme; a theme-owner ruling names an active person, otherwise the owner is proposed as described below); a story whose theme owner is not a candidate goes to a candidate by the lowest ratio (see the light profile for the ceiling) and is recorded as a split story |
 | 7 | `light-rule` | a light person, moved from the stories that rule 6 placed with someone else and that this person may take: a group is the stories of one theme that the person may take and that rule 6 placed with someone else, with its largest story and its story count measured over those stories only; whole themes (every story movable) first, then the group whose largest story is smaller, then the group with fewer stories, then by theme name, and light people are handled in config order; a group moves only when the person stays within the ceiling, and a person is never padded up to it |
 
 The ratio is the stories a person already holds divided by their share; equal ratios keep the order of the config. No time or capacity figure is read: `share` only orders the owners.
@@ -52,11 +52,11 @@ A story whose owner is not its theme's owner is a split story, and its row recor
 | `no-access` | the theme owner has no write access to its repository, or the theme has no owner |
 | `no-capability` | the theme owner has write access but is not a candidate for the story: a capability the card needs is missing, or the light profile does not allow it |
 
-The result line gives the counts of stories, themes, split stories, access-not-verified pairs and start checks; `plan/themes.tsv` also records each theme's feature, feature reason and how its owner was chosen. A story still assigned to a leaving or left login gets a start check and the note that an `assignee-remove` ruling would clear it. A story with no candidate is `E-ITER-NO-OWNER` (exit 1, not a stop): the message names the first story. Fix the input (a `person` ruling, the card's needs or the config's people) and rerun from wave 5.
+The result line gives the counts of stories, themes, split stories, access-not-verified pairs and start checks; `plan/themes.tsv` also records each theme's feature, feature reason and how its owner was chosen. A story still assigned to a leaving or left login gets a start check and the note that an `assignee-remove` ruling would clear it. A story with no candidate is `E-ITER-NO-OWNER` (exit 1, not a stop): the result line names the first story. Fix the input (the card's needs or the config's people, or the light profile; a `person` ruling does not make anyone a candidate) and rerun from wave 5. The result line gives `stories` (the count) and `first` (the first story key); the receipt lists every story.
 
 ## Rulings that change it
 
-`person` (one story, one owner) is recorded with `ruling add` by the approver, or by the session with a cited source. `theme-owner` (one theme, one owner) is recorded by the approver only, with the approver's own words. A `person` ruling names an active person of the config. Whether that person holds access is not checked when it is recorded: `assign` ignores the ruling when the person is not a candidate, and `select` puts the story out as `no-writer` when the named person cannot write.
+`person` (one story, one owner) is recorded with `ruling add` by the approver, or by the session with a cited source; when the approver records it, the approver's quoted words are required as its source too (`ruling add` exits 4 without them). `theme-owner` (one theme, one owner) is recorded by the approver only, with the approver's own words. The key of a `theme-owner` ruling is the theme's name without a part suffix, and `assign` ignores a ruling whose person is not active. A `person` ruling names an active person of the config. Whether that person holds access is not checked when it is recorded: `assign` ignores the ruling when the person is not a candidate, and `select` puts the story out as `no-writer` when the named person is not active, cannot write or lacks a capability the card needs (the light profile is not tested there). The key of a `theme-owner` ruling is not checked against any theme when it is recorded, so a name no theme has is ignored by `assign`.
 
 ## Ends when
 
@@ -64,4 +64,4 @@ The result line gives the counts of stories, themes, split stories, access-not-v
 
 ## Stops
 
-`E-ITER-NO-OWNER` (exit 1, not a stop), `E-ITER-RULING-INVALID`, `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RUN-LOCKED`.
+`E-ITER-NO-OWNER` (exit 1, not a stop) and `E-ITER-RUN-LOCKED`. `E-ITER-OVERWRITE-REFUSED` appears only when the run already holds a stop, because `assign` checks no file it writes and has no `--rebuild`. `E-ITER-RULING-INVALID` is raised by `ruling add`, not by `assign`. A missing run folder or `state.json`, a missing `config.lock.json` or one that is not valid JSON, and a run without `facts.json` are each `E-ITER-RUN-NOT-FOUND`, and a missing `--run` is `E-ITER-USAGE` (both exit 2); a `config.lock.json` that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2). These are checked before wave 5; wave 5 not ended is exit 1 with no code.

diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index f48298d03..651ecf3c5 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -537,6 +537,30 @@ ASSIGN_PHRASES = [
     "is not stopped by the ceiling",
     "none of the exclusions that the profile's `exclude` list names applies",
     "Any other tag the list names is read as a capability tag too",
+    "a hard prerequisite of the story is not closed: any state but `closed` counts, a prerequisite with no known state included; the hard prerequisites are those named in `refs/select.md`",
+    "the pairs of `plan/same-owner.tsv` are swept in file order, and a story takes the owner of the first partner that is already placed when its pair is met and whose owner is a candidate",
+    "themes are taken largest first by their number of selected stories, ties by theme name",
+    "the approver's quoted words are required as its source too (`ruling add` exits 4 without them)",
+    "The key of a `theme-owner` ruling is the theme's name without a part suffix, and `assign` ignores a ruling whose person is not active",
+    "come in plain sorted order (upper case before lower case), not in GitHub's order: the assignees and the authors of several pull requests by login, the matching branches by full branch name",
+    "the authors are read from the current snapshot, as in `refs/select.md` (with no current snapshot there are none); login matching ignores case",
+    "`select` puts the story out as `no-writer` when the named person is not active, cannot write or lacks a capability the card needs",
+    "the config's people, or the light profile; a `person` ruling does not make anyone a candidate",
+    "both only when every story has a candidate (on `E-ITER-NO-OWNER` it writes neither)",
+    "the receipt lists every story",
+    "(a partner placed only later in the same repeat does not count for an earlier pair)",
+    "(the light profile is not tested there)",
+    "A missing run folder or `state.json`, a missing `config.lock.json` or one that is not valid JSON",
+    "These are checked before wave 5; wave 5 not ended is exit 1 with no code",
+    "and its maximum number of stories (the config requires both)",
+    "`E-ITER-OVERWRITE-REFUSED` appears only when the run already holds a stop, because `assign` checks no file it writes and has no `--rebuild`",
+    "`E-ITER-RULING-INVALID` is raised by `ruling add`, not by `assign`",
+    "a run without `facts.json` are each `E-ITER-RUN-NOT-FOUND`, and a missing `--run` is `E-ITER-USAGE` (both exit 2)",
+    "a `config.lock.json` that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2)",
+    "The result line gives `stories` (the count) and `first` (the first story key)",
+    "the first candidate, in plain sorted order of login (upper case before lower case; the snapshot keeps the assignees sorted, not in GitHub's order)",
+    "only for the owner a story was finally given",
+    "so a name no theme has is ignored by `assign`",
 ]
 
 
@@ -771,6 +795,10 @@ REF_PHRASES: dict[str, list[str]] = {
         "is a row of the selection that is out and is not closed",
         "the message `<person>: a cycle among <keys>`, with no `E-ITER-CYCLE` code",
         "the `merge-scope` pairs of `plan/overlaps.tsv`",
+        "only when that closes no cycle, otherwise the pair is skipped without a message",
+        "state, assignees, board value, milestone, open blockers, whether the blockers could be read, pull requests, carry-over and picked-up",
+        "only the evidence column is not compared",
+        "when a story is not in the earlier read (unless a `move` ruling added it), or when an issue has opened since the snapshot",
     ],
     "map.md": [
         "fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset)",

diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index 44dd8eaf1..000000000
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
-Verification rows owned: B4 (rule 3, an include skips rules 4 to 14, `selection.py:164-165`): held, fixed (the read then showed that rule 16 leaves an owner-added issue in, so only rule 15 can put it out). B6 (the approver's quoted words are also required when the approver records an approver-or-cited kind, `rulings.py:250-259`): held, fixed; `answer` is in the same list (`vocabulary.json:39-46`). MS-D13 (rules 15 and 16 act only on issues still in, `selection.py:237-238`): held, fixed. Sibling sentence of B13 at `select.md:39` ("the other is a ruled `assignee-remove`"): held, fixed: the Iteration of a `move` ruling and a ruled `assignee-remove` login are the two writes over a set value, and the Status is also written over `Backlog`, which the code counts as not set (`writeplan.py:4-7, 409`); a first fix of this task said three writes over a set value, and the task review showed that false against `writeplan.py:4-7`, so it was corrected. Text lines are the lines of the ref before the fix of that read.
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
-| 3 | 5 | `selection.py:353-358, 379-383`, `rulings.py:197-221` | card dependencies and `dependency` rulings are hard prerequisites | only a card's `hard-depends-on` token or a `dependency` ruling value of the form of a story key counts; another form is ignored without a message (the other sources are not filtered by form) | clause added |
-| 3 | 39 (rulings) | `writeplan.py:488-490, 492-508, 556-558` | a `move` ruling writes the Iteration at `apply` | only when the Iteration write is on and the issue is open in the live read; a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board (`writeplan.py:488-508`) | clause added |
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

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index b1dd20958..000000000
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
+++ /dev/null
@@ -1,110 +0,0 @@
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
-Verification rows owned: B4 (rule 3, an include skips rules 4 to 14, `selection.py:164-165`): held, fixed (the read then showed that rule 16 leaves an owner-added issue in, so only rule 15 can put it out). B6 (the approver's quoted words are also required when the approver records an approver-or-cited kind, `rulings.py:250-259`): held, fixed; `answer` is in the same list (`vocabulary.json:39-46`). MS-D13 (rules 15 and 16 act only on issues still in, `selection.py:237-238`): held, fixed. Sibling sentence of B13 at `select.md:39` ("the other is a ruled `assignee-remove`"): held, fixed: the Iteration of a `move` ruling and a ruled `assignee-remove` login are the two writes over a set value, and the Status is also written over `Backlog`, which the code counts as not set (`writeplan.py:4-7, 409`); a first fix of this task said three writes over a set value, and the task review showed that false against `writeplan.py:4-7`, so it was corrected. Text lines are the lines of the ref before the fix of that read.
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
-| 3 | 5 | `selection.py:353-358, 379-383`, `rulings.py:197-221` | card dependencies and `dependency` rulings are hard prerequisites | only a card's `hard-depends-on` token or a `dependency` ruling value of the form of a story key counts; another form is ignored without a message (the other sources are not filtered by form) | clause added |
-| 3 | 39 (rulings) | `writeplan.py:488-490, 492-508, 556-558` | a `move` ruling writes the Iteration at `apply` | only when the Iteration write is on and the issue is open in the live read; a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board (`writeplan.py:488-508`) | clause added |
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
-
-## refs/assign.md (Task 3)
-
-Code read: `scripts/lib/assignment.py` (all of it), `rulings.py`, `selection.py` (`effective_access`, `writers`, `evidence_logins`, `pull_authors`, `latest`, `load_inputs`), `snapshot.py` (how assignees and branches are written), `config.py` (light profile), `state.py`, the `assign` verb of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B9 (the `dependency` tag counts any state but `closed`, a prerequisite with no state included, `assignment.py:67-71`): held, fixed. AL-D2 (rule 5 depends on pair order, `assignment.py:216-226`): held, fixed. AL-D3 (rule 6 ties break by theme name and count only selected stories, `assignment.py:233-235`): held, fixed. AL-D4 (a `theme-owner` ruling needs a key and an active person, `assignment.py:238-243`): held, fixed. Sibling sentence from the review of the plan (`assign.md:26, 59` omit the approver's quoted words for a `person` ruling, `rulings.py:255-259`): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 6, by read 2: 3, by read 3: 4 (three reads, the cap). All 13 held. Fixes made after read 3 have no read after them.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 27 (rule 2) | `selection.py:62-64, 309-316` | the evidence is read in that order, the first candidate login wins | the authors of several pull requests come sorted by login | clause added |
-| 1 | 59 | `selection.py:131-148`, `rulings.py:160-166` | `select` puts the story out as `no-writer` when the named person cannot write | also when the person is not active or lacks a capability the card needs; the light profile is not tested | sentence rewritten |
-| 1 | 55 | `assignment.py:202-207, 103-117` | fix the input with a `person` ruling | candidates never read a ruling, so a `person` ruling does not make anyone a candidate | remedy rewritten |
-| 1 | 18 | `config.py:446-457`, `assignment.py:124-128` | the maximum number of stories "when one is set" | the config requires both light-profile maxima as integers | wording says the config requires both |
-| 1 | 67 (Stops) | `iterplan.py:1537-1579`, `rulings.py:55` | `E-ITER-RULING-INVALID` is a stop of `assign` | raised by `ruling add` only | sentence rewritten |
-| 1 | 67 (Stops) | `iterplan.py:253, 401-402`, `state.py:716-723` | `E-ITER-OVERWRITE-REFUSED` is a stop of `assign` | `assign` checks no file it writes and has no `--rebuild`; the code appears only with an earlier stop; `E-ITER-RUN-NOT-FOUND` and `E-ITER-USAGE` are not listed | sentence rewritten |
-| 2 | 29 (rule 4) | `snapshot.py:62-63`, `assignment.py:159-162` | the first candidate already assigned on GitHub | the assignees are kept sorted, not in GitHub's order | clause added |
-| 2 | 27 (rule 2) | `snapshot.py:436, 464, 478` | order of the groups only | the assignees and the matching branches are sorted too | clause added |
-| 2 | 67 (Stops) | `iterplan.py:199-204, 647-653`, `state.py:111-112` | a missing run folder or `config.lock.json` is `E-ITER-RUN-NOT-FOUND` | a missing `state.json` and a missing `facts.json` give it too | list completed |
-| 3 | 67 (Stops) | `iterplan.py:199-204`, `config.py:90-102`, `iterplan.py:61-71` | an invalid `config.lock.json` is `E-ITER-RUN-NOT-FOUND` | one that is not valid JSON is; one that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2); both are checked before wave 5 | sentence rewritten |
-| 3 | 30 (rule 5) | `assignment.py:216-226` | a story with two placed partners of different owners follows the first pair whose owner is a candidate | the pairs are swept in file order and a story takes the first partner already placed when its pair is met | clause rewritten |
-| 3 | 29, 27 (rules 4, 2) | `snapshot.py:62-63, 434-436`, `selection.py:309-316` | alphabetical order of login | plain sorted order (upper case before lower case); branches by full branch name | clause rewritten |
-| 3 | 27 (rule 2) | `selection.py:299-319` | where the authors come from not stated | read from the current snapshot (none without one); login matching ignores case | clause added |
-
-Fixes made from the notes part of the reads (each re-read at its code line):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1n | 55 | `iterplan.py:1556-1557` | the message names the first story | the result line gives `first` and the count; the message holds no key | wording says the result line |
-| 1n | 10 | `assignment.py:298-300, 324-327` | the receipt lists such owner and repository pairs | only for the owner a story was finally given | clause added |
-| 1n | 59 | `rulings.py:167-171` | a `theme-owner` ruling names a theme | the key is only checked as non-empty; a name no theme has is ignored by `assign` | sentence added |
-| 2n | 16 | `selection.py:353-383` | a hard prerequisite of the story | the sources are those of `refs/select.md` | pointer added |
-
-Left after the last read (notes, or a code question for the owner): `assign` writes no file on `E-ITER-NO-OWNER` (the text says it writes both files); the `permission` light tag never changes a result because any gate other than `none` already fails the light profile (`assignment.py:83-84, 96-99`); `LIGHT_TAGS` in `assignment.py:20-22` is defined and not used; `assignment.py:128` handles a null `max_stories` that the config refuses; G7 appears in `SKILL.md` and the ref with no code behind the name.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
index 161ceb61d..5aca41f3f 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/assign.md
@@ -1,6 +1,6 @@
 # Wave 6: Assignment
 
-One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. It refuses unless wave 5 ended. It writes `plan/assignment.tsv` and `plan/themes.tsv`.
+One verb, no worker: `assign --run <run dir>`. It gives every selected story one owner and proposes theme owners. It refuses unless wave 5 ended. It writes `plan/assignment.tsv` and `plan/themes.tsv`, both only when every story has a candidate (on `E-ITER-NO-OWNER` it writes neither).
 
 ## Candidate owners
 
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index d243fbdcd..651ecf3c5 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -545,7 +545,13 @@ ASSIGN_PHRASES = [
     "come in plain sorted order (upper case before lower case), not in GitHub's order: the assignees and the authors of several pull requests by login, the matching branches by full branch name",
     "the authors are read from the current snapshot, as in `refs/select.md` (with no current snapshot there are none); login matching ignores case",
     "`select` puts the story out as `no-writer` when the named person is not active, cannot write or lacks a capability the card needs",
-    "a `person` ruling does not make anyone a candidate",
+    "the config's people, or the light profile; a `person` ruling does not make anyone a candidate",
+    "both only when every story has a candidate (on `E-ITER-NO-OWNER` it writes neither)",
+    "the receipt lists every story",
+    "(a partner placed only later in the same repeat does not count for an earlier pair)",
+    "(the light profile is not tested there)",
+    "A missing run folder or `state.json`, a missing `config.lock.json` or one that is not valid JSON",
+    "These are checked before wave 5; wave 5 not ended is exit 1 with no code",
     "and its maximum number of stories (the config requires both)",
     "`E-ITER-OVERWRITE-REFUSED` appears only when the run already holds a stop, because `assign` checks no file it writes and has no `--rebuild`",
     "`E-ITER-RULING-INVALID` is raised by `ruling add`, not by `assign`",
@@ -789,6 +795,10 @@ REF_PHRASES: dict[str, list[str]] = {
         "is a row of the selection that is out and is not closed",
         "the message `<person>: a cycle among <keys>`, with no `E-ITER-CYCLE` code",
         "the `merge-scope` pairs of `plan/overlaps.tsv`",
+        "only when that closes no cycle, otherwise the pair is skipped without a message",
+        "state, assignees, board value, milestone, open blockers, whether the blockers could be read, pull requests, carry-over and picked-up",
+        "only the evidence column is not compared",
+        "when a story is not in the earlier read (unless a `move` ruling added it), or when an issue has opened since the snapshot",
     ],
     "map.md": [
         "fewer stories than `tasks.min_stories` in the config (none when it is 0 or unset)",

Earlier blocking findings of this start (empty on the first review): F1.1 ac=T3.AC3 at=tests/skills/test_iteration_plan_protocol.py:531 anchor="Each added condition has an `ASSIGN_PHRASES` entry and a paired negative that fails when it is dropped" chk=amiss:y,false:n,harm:n,constraint:n family=assign-phrase-coverage fix=add phrases for the unpinned conditions: several added conditions of assign.md had no key phrase

Saved-probe re-check hit locations (may be empty): 531:ASSIGN_PHRASES = [
577:    for phrase in ASSIGN_PHRASES:
1761:@pytest.mark.parametrize("phrase", ASSIGN_PHRASES)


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
