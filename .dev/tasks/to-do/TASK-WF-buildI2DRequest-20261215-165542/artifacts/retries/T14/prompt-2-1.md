051add4b623b5e7eeeebcefa1663d2e16bb44fea
Review one task for spec compliance.

Task brief: ## Task 14: Read `S/refs/return-contract.md` against `closeout.py` and the result template and fix every disagreement

Depends on: Task 13

Edit `S/refs/return-contract.md`. Code to read: `S/scripts/lib/closeout.py`, the result template under `S/templates/`, `status` and `_main` in `S/scripts/iterplan.py`. Rows this task owns: B1 (`return-contract.md:7`, Close step 1: the escalation list names only the first unended wave and the unbuilt waves; the code also lists the wave 10 approval wait, unresolved blocking review rows, each failed, interrupted, drifted or restricted write, each story the watcher would skip, and the board counts when any is not clean; `closeout.py:222-257`), IA-D25 and IA-D26 (`return-contract.md:21, 3, 27`: the `board` count mapping is not stated, `drift` and `failed` both count as `mismatches`, `left-alone` and `intent` count nowhere; the exit codes and fixed `next` texts of `status --stop` are not stated). Run the independent read of the Constraints on `S/refs/return-contract.md`, fix, repeat. Pin the sentence that the wait codes print no block (the verification's mutation M15 was not caught) and every added condition with a phrase and a paired negative under the `return-contract.md` key of `REF_PHRASES`, or in `tests/skills/test_iteration_plan_return_contract.py` where that file holds the check. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/return-contract.md` lists every escalation `closeout.py` raises in Close step 1, the board count mapping, and the exit codes and next texts of `status --stop`.
- Removing the "wait codes print no block" sentence from a copy of the ref fails a test.
- The ledger section for `return-contract.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T14.AC1; T14.AC2; T14.AC3; T14.AC4; T14.AC5
T14.AC1: `S/refs/return-contract.md` lists every escalation `closeout.py` raises in Close step 1, the board count mapping, and the exit codes and next texts of `status --stop`.
T14.AC2: Removing the "wait codes print no block" sentence from a copy of the ref fails a test.
T14.AC3: The ledger section for `return-contract.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
T14.AC4: Each added condition has a phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py -q` passes.
T14.AC5: No `.py` file outside `tests/` changed.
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
Start sha: 051add4b623b5e7eeeebcefa1663d2e16bb44fea
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
index ae07d8f11..2aa424442 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
@@ -1,12 +1,12 @@
 # Wave 13: Close and return
 
-`status --run <run dir> --final` closes the run and prints the result block last, once. Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped, and it writes the status report as well as the result block. Only the `status` verb prints the block (for a stop, `status --stop`); a verb that stops prints just its `ITERPLAN` line. Without `--final`, `status --run <run dir>` writes a new status report from live reads and prints the same block. `status --stop <E-ITER code>` prints the block for a stop (leave `--run` out for a stop before any run). A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block, and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block.
+`status --run <run dir> --final` closes the run and prints the result block last, once. Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped, and it writes the status report as well as the result block. Only the `status` verb prints the block (for a stop, `status --stop`); a verb that stops prints just its `ITERPLAN` line. Without `--final`, `status --run <run dir>` writes a new status report from live reads and prints the same block. `status --stop <E-ITER code>` prints the block for a stop and exits 0 (leave `--run` out for a stop before any run, with `--stop` and without `--final`: the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`). With a run, the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`. The result line of `status` with a run carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next` (`status --stop` with no run carries only `outcome` and `stop`). A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block (exit 5; every code with exit 5 in the error table is such a wait), and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block (`status --stop` then exits 2).
 
 ## Close
 
-1. `--final` checks no wave and closes the run in whatever state it is. When no stop is recorded, the first wave that is stale or has not ended by its end check (wave 11: see `refs/apply.md`) is listed in `escalations` with the one next step (a first unended wave 8 or 12 is not listed), and each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own. The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded.
-2. The ClickUp step: when the config field `clickup_skill` is not `none` and that skill is installed (the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second), a later version calls it with the `Skill` tool. This version does not: the record gets the one line `ClickUp: not called (not built in this version)`. That changes no outcome and fails no gate.
-3. `result.md` is written from `templates/build/result.md`; then `record.md` gets `Status: complete` as its first line and the run lock is released; then `result.md` is written again and the status report is written. The lock is gone after this, and the verbs that work on the plan and `worker --take-over` need the run lock (`status` does not), so a run closed with `--final` cannot be resumed or taken over.
+1. `--final` checks no wave and closes the run in whatever state it is. When no stop is recorded, the first wave that is stale or has not ended by its end check (wave 11: see `refs/apply.md`) is listed in `escalations` with the one next step (a first stale or unended wave 8 or 12 is not listed; a stale or unended wave 10 is listed as the approval wait), and each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own. Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero. The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded.
+2. The ClickUp step: when the config field `clickup_skill` is not `none` and that skill is installed (the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second), a later version calls it with the `Skill` tool. This version does not: the record gets the one line `ClickUp: not called (not built in this version)` (once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists). That changes no outcome and fails no gate.
+3. `result.md` is written from `templates/build/result.md`; then, only when the run lock exists (a run with none was already closed: no flip and no ClickUp line), `record.md` gets `Status: complete` as its first line and the run lock is released; then `result.md` is written again and the status report is written. The lock is gone after this, and the verbs that work on the plan and `worker --take-over` need the run lock (`status` does not), so a run closed with `--final` cannot be resumed or taken over.
 
 ## The block
 
@@ -18,7 +18,7 @@ One root key, `iteration_plan_return`, with exactly nine keys, in this order:
 | `wave` | the last wave of the unbroken run of ended waves from 0, 0 to 13, or null |
 | `outcome` | `complete`, `partial` or `stopped` |
 | `plan` | the 12 hex plan code, or null until `plan/map.json` exists |
-| `board` | `written`, `unchanged`, `closed`, `restricted`, `mismatches` as counts |
+| `board` | `written`, `unchanged`, `closed`, `restricted`, `mismatches` as counts, from the last state of each action of the apply journal: `verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere |
 | `published` | `publish/<name>` of the first sub-folder (in sorted order) of the run's `publish/` folder, or null; nothing in this version creates one |
 | `escalations` | a list of one sentence each: why it waits on a person and the one next step |
 | `stop` | the E-ITER code of a stop, or null |

diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 2fcb04b2e..728d45262 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -722,13 +722,34 @@ REF_PHRASES: dict[str, list[str]] = {
         "The `intake` verb prints only its `ITERPLAN` line for a stop (`code=` and `message=`) and never the result block",
         "the session gets the block of `refs/return-contract.md` by calling `status --stop <code>`",
         "`E-ITER-USAGE` has no block even from `status --stop`",
+        "an unknown or a missing key",
+        "a time zone that is not an IANA zone",
+        "a repository key, person id or login, capability tag or feature id that is not unique",
+        "a repository owner that is not the organization",
+        "not exactly one repository that is the handoff home, or a handoff home that is not in scope",
+        "a `branch_issue_pattern` without `{number}`",
+        "for a pointer file, any key besides `schema` and `config_path`",
+        "(the pointer file when the run was made through one)",
+        "(both are `E-ITER-REPO-REFUSED`, exit 4)",
+        "the Status field with an option for the planned Status word",
+        "the organization's Approved field with the configured option",
+        "`yes` when the writer's account id is on a list read there",
+        "a verb that opens a run takes the group and other permission bits off an older, wider folder",
+        "(adding or removing a repository entry is refused too)",
+        "(leave `--run` out when the stop came before any run)",
+        "a name that does not resolve only makes a watched repository not watcher-ready",
+        "so the folder is closed to other local users and every file in it is private to the owner",
+        "`intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded",
     ],
     "snapshot.md": [
         "On a mismatch `pull` reads everything once more by itself",
         "`keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv` and `known.tsv`",
         "The newest comment that holds the closeout marker with the verdict `not_done`",
-        "a pull request of the snapshot closes or names it by exact number",
+        "a pull request of the snapshot, from the issue's own repository only, closes or names it by exact number",
+        "yes when a merged pull request of the issue's own repository closes or names the issue by number, or has a head branch that holds the repository's branch pattern with the number put in",
         "`E-ITER-RUN-NOT-FOUND` (the run has no `facts.json`: run intake first)",
+        "followed by `-` or the end of the name (with the pattern `feature/{number}`, a head branch `feature/123-x` does not count for issue 12)",
+        "a board item that is an issue of a configured repository and whose field values spill onto a second page also gives this code, with exit 1; pull request items and items of other repositories are skipped before that check",
     ],
     "cards.md": [
         "needs the wave 1 snapshot",
@@ -829,16 +850,17 @@ REF_PHRASES: dict[str, list[str]] = {
         "writes an empty `plan/pairs.tsv`, skips the guard preflight",
         "when a pair exists the guard preflight runs first (a failure is `E-ITER-WORKER-STALLED`, exit 4, and no plan file is written)",
         "With no pair, `check links` and `apply links` return ok and write none of the five files, `plan/questions.tsv` included",
-        "(four or more letters or digits, not all digits, not stop words)",
+        "(letters or digits, at least the minimum length `title_words` of `lib/links.py` sets, not all digits, not stop words)",
         "they name the same path text (one with a directory part and an extension, written the same way: `./src/a.py` is not `src/a.py`, and a path that follows a slash, dot, hyphen or word character, such as an absolute path or the path inside a URL, is not seen)",
-        "the same backtick-quoted identifier (letters, digits and underscore, starting with a letter or underscore, five characters or more)",
+        "the same backtick-quoted identifier (letters, digits and underscore, starting with a letter or underscore, at least the minimum length `IDENT` of `lib/links.py` sets)",
         "a pair belongs to the slice that holds its first key (the smaller one)",
         "A report fails when the file is missing, still a stub, has no recorded stub or has text outside the fill markers changed (the recorded stub is the file as the wave 4 snapshot saved it: once a links review round has started, that is the filled, flipped report, so any later edit of it fails here), and when its ISSUE blocks are not exactly the slice's issues or its PAIR blocks are not exactly the slice's pairs (a PAIR-block mismatch also skips the judging of that file's pairs; an ISSUE-block mismatch does not)",
         "A type that is not a link type fails too",
         "a word that starts with one of the verbs lift, clear, release, waive, grant, approve, remove, drop, set, decide or override (so settle, setup or clearly count too) before the word gate, hold, permission, spend or removal (a short stretch with no full stop or semicolon between them, case ignored, the noun a whole word)",
         "followed, within the same kind of short stretch, by lifted, cleared, released, waived, granted, approved, removed, dropped, overridden or decided (the exact pattern is `GATE_DECIDES` in `lib/links.py`)",
         "`E-ITER-NO-REVIEW-ENGINE` is raised at intake (wave 0) and never in this wave",
-        "an adjustment is one line (a continuation line after text on the first line makes it fail; text that starts on the line after the colon passes)",
+        "an adjustment is one line (an indented continuation line after text on the first line makes it fail; text that starts on an indented line after the form's colon passes)",
+        "`apply links --dry-run` writes no plan file",
         "A call that is only waiting, or that put a status line back, exits 1 and prints `waiting`, `why` and `file`; a report unchanged since its worker was registered for `worker_deadline_minutes` does not flip either",
         "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`",
         "and `E-ITER-GH-READ` (exit 3, from the live reads of `prepare qa`)",
@@ -863,11 +885,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "a claim that is empty or longer than the claim length `check_finding` allows",
         "an `anchor`, or an `anchor2` when it is present, that is not one line, within the anchor length range `check_finding` allows, copied from the candidate",
         "or with a status other than `resolved`, `open` or `regressed`, or saying `open` or `regressed` when no finding is anchored in that row's text",
-        "a candidate hash recorded in the stub that differs from the candidate now and, for `plan`, a plan hash that differs from the plan now",
+        "a candidate hash recorded in the stub that is missing or differs from the candidate now and, for `plan`, a plan hash that is missing or differs from the plan now",
         "a first line that is not a status line",
         "(its round or reviewer entry is missing, the report file is missing, its hash differs from the one recorded at the merge, or its finding is no longer in the report, or its category is none of the four)",
         "for `links` it also refuses when there are no link reports at all",
-        "it runs the guard preflight (a failure is `E-ITER-WORKER-STALLED`, exit 4), then the overwrite check below",
+        "After the cap check, the plan staleness check and the check that every part of the candidate exists, it runs the guard preflight (a failure is `E-ITER-WORKER-STALLED`, exit 4), then the overwrite check below",
+        "Once the approval is recorded, the session runs `superclaude review ledger defer",
         "`ruling approve` also the approver, relayed-name, `--at` time, approval-line format, run, plan code and `accept-findings` token checks",
         "when the plan review is in state `escalate`, `ruling approve` also refuses with `E-ITER-REVIEW-STALE` unless every open Decision row of the plan review is named, and a plan review already in state `pass` or `accepted-at-cap` needs no token",
         "refuse with `E-ITER-REVIEW-STALE` (exit 4) when the plan review has not run, has not passed, ended without a Decision row to accept, or went stale (the plan or the candidate changed after the last round",
@@ -891,6 +914,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
         "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
         "a row counts as unresolved in any status but `resolved`",
+        "It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no successful `plan-writes` receipt, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand)",
+        "After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4)",
+        "(a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first)",
         "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
         "a `move` to an iteration title (not to a person)",
         "`--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
@@ -920,6 +946,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "Four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
         "it also names the drifted rows and wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
         "a story's target is the run's iteration, or the title of its `move` ruling",
+        "A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list",
+        "so a clean `ready-check` after a repeat run judges nothing for that story",
+        "The one row that can still be written again is the `approved` row whose earlier state was `already-correct`: it has no read-only branch, so when the Approved field has been cleared since, the guarded write runs and can approve the issue again",
+        "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
+        "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
+        "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
@@ -928,19 +960,38 @@ REF_PHRASES: dict[str, list[str]] = {
         "so a run closed with `--final` cannot be resumed or taken over",
         "or null until `plan/map.json` exists",
         "`stop` holds the code and `escalations` is empty",
+        "A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block (exit 5; every code with exit 5 in the error table is such a wait)",
+        "and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block (`status --stop` then exits 2)",
+        "`status --stop <E-ITER code>` prints the block for a stop and exits 0",
+        "the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`",
+        "the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`",
+        "The result line of `status` with a run carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next` (`status --stop` with no run carries only `outcome` and `stop`)",
+        "only when the run lock exists (a run with none was already closed: no flip and no ClickUp line)",
+        "a stale or unended wave 10 is listed as the approval wait",
+        "Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
+        "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
+        "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
     ],
     "refresh.md": [
         "`pull --refresh` and `pairs --new` need `--run`",
         "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not)",
+        "a run that an installed-file change stopped is not resumed, start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`",
+        "An issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
+        "but only with a `--run` this session holds (without `--run` they give `E-ITER-USAGE`, exit 2; with a run another session holds, `E-ITER-RUN-LOCKED`, exit 4); they add a line to `record.md` and a receipt",
     ],
     "handoffs.md": [
         "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
         "its files are covered the same way, so the plan code then changes",
-        "The hash already covers the fenced body of every file under `handoff/` in this version, so a file put there by hand changes the plan code, and no verb of this version makes one",
+        "The hash already covers the fenced body of every file under `handoff/` in this version (the lines between a line holding `BUILT-START` and one holding `BUILT-END`; a file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path), so a file put there by hand changes the plan code, and no verb of this version makes one",
+        "but only with a `--run` this session holds (without `--run` they give `E-ITER-USAGE`, exit 2; with a run another session holds, `E-ITER-RUN-LOCKED`, exit 4); they add a line to `record.md` and a receipt, and never the wave 8 line",
+        "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
     ],
     "publish.md": [
         "(0 to 3, default 3)",
         "`published` in the result block is null while the run has no `publish/` sub-folder",
+        "`intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's, so the wave ends and wave 13 reports it without any call of `publish-prep`",
+        "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
+        "that is, no folder inside `publish/`",
     ],
     "dependencies.md": [
         "a `partial` line needs its scope and a `conditional` line needs its condition",
@@ -1040,6 +1091,29 @@ SKILL_PHRASES: list[str] = [
     "raise it while a `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved",
     "a verb that stops prints only its `ITERPLAN` line",
     "the two waits (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) print no block",
+    "ruling names; a Status of `Backlog` counts as not set), never approves",
+    "an `assignee-remove` ruling names (a Status of `Backlog` counts as not set), and `Approved`",
+    "ruling names; a Status of `Backlog` counts as not set), or write to ClickUp",
+    "its result line carries `wave=` and `next=`, and the status report `status/<stamp>.md` it writes says where the run resumes",
+    "(`refs/cards.md` lists every cause of that stop)",
+    "it refuses a person who is not the approver (`E-ITER-NOT-APPROVER`), a relay without a coordinator's name, `--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
+    "(the config loader gives each field a default when it is absent)",
+    "`brief`, `ruling approve` and `apply --approved` raise it while",
+    "for `status --final`, for `status --stop <code>` and for a plain `status --run`",
+    "`gh auth status` fails: gh is not signed in, is missing or timed out (no token scope is checked)",
+    "a repository's live full name differs from the configured one, or its node id differs from the one the run recorded",
+    "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field",
+    "the gh wrapper refuses a call (a repository the config does not name, a command or a write this skill does not use)",
+    "or a worker call names a bad id, a missing stub or a path outside the run folder",
+    "a key or table refusal prints this code too, with exit 1",
+    "or a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none",
+    "a stub a worker started would be overwritten without `--rebuild`",
+    "(also in `prepare qa --target plan`, wave 9)",
+    "the plan review has not run, has not passed, or went stale after a PASS",
+    "names an `accept-findings` token that is not an open Decision row at its cap",
+    "or `approval-brief.md` is missing or was built for another plan code",
+    "`superclaude --version` does not run",
+    "the run has no lock, or a new run folder name already exists",
 ]
 
 

diff --git a/tmp/i2d/startcopy-.dev_brainstorms_20261209-iteration-planning-skill_drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
index 930cc5225..48147c986 100644
--- a/tmp/i2d/startcopy-.dev_brainstorms_20261209-iteration-planning-skill_drift-sweep-i2d.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
@@ -181,7 +181,9 @@ Disagreements reported by read 1: 5, by read 2: 5, by read 3: 0 (three reads). A
 
 Fixes made from the notes part of read 2: the title-word clause now says four or more letters or digits, not all digits; the identifier clause now names its character set; "nothing is written" after a failed preflight now says no plan file is written (a record line and a receipt are still written).
 
-Left after the last read (notes only): an adjustment whose text starts on the line after the colon passes because the pattern's whitespace takes the line break (`links.py:233-250`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).
+Fixes made after the QA review of this task (not one of the three independent reads; no independent read followed them): the gate sentence now says the verb comes before the noun in the first branch and that the participle branch has the same kind of short stretch (`links.py:33-34`); a sentence says `pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists (`iterplan.py:1282-1283`); a sentence gives the `waiting`, `why` and `file` output and the deadline rule of the flip (`iterplan.py:1410-1421`, `state.py:754-759`); the one-line adjustment sentence says an indented continuation line after text fails and that text on an indented line after the form's colon passes (`links.py:219-220, 233`); a phrase pins the dry run's "writes no plan file". The "left" note about the adjustment is therefore replaced by the text.
+
+Left after the last read (notes only): an unindented line after the field label `adjustment:` is not joined to it (`links.py:219`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).
 
 ## refs/review.md (Task 7)
 
@@ -207,7 +209,9 @@ Fixes made after the QA review of this task (a model review that is not one of t
 
 Fixes made from the notes part of read 3: the end condition of wave 4 now names the states `pass` and `accepted-at-cap`. Read 2 notes (the exact-line format check of `ruling approve`) were added to the list of earlier checks.
 
-Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the findings heading may be any level from 1 to 6 in any letter case, and a missing candidate or plan hash line in the stub fails `check qa`; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
+Fixes made after the second and third QA reviews of this task (not independent reads; no independent read followed them): the stub-hash refusal now says a missing hash fails too, the order prefix of the `prepare qa` preflight sentence has its own phrase, the defer step is its own sentence that starts once the approval is recorded, the not-valid-JSON clause has its own phrase, and the findings heading is stated as any level and any letter case. The design files (`docs/designs/sc-iteration-plan.md:615, 782`) say the cap trips on ESCALATE "with rows still blocking"; the code trips on ESCALATE alone (`qa.py:125`). That is looser than the ref and is handled with the design copies in Task 15.
+
+Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
 
 ## refs/cards.md (Task 8)
 
@@ -225,6 +229,113 @@ Disagreements reported by read 1: 3, by read 2: 0 (two reads; the last found non
 
 Fixes made from the notes part of read 1: `open-questions` may be `none` and the leading dash is optional; the machine lines only have to be present; the end check stops the wave, and only the installed-file stop marks the run stopped; a restart after `--take-over` does not use up the one replacement; a stub already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4), not exit 2. From read 2 (an observation, not a disagreement): with no open in-scope issue no `manifest.tsv` exists, so wave 2 never ends; a sentence says so.
 
-Fixes made after the QA review of this task (a model review that is not one of the independent reads): the replacement id rule now says the id is also limited in length (by `register_worker`, no number copied); the preflight list now holds the front matter that is not wrapped by `---` lines, the missing `hooks` key and the copy that cannot be read; the deadline sentence now says the clock starts at the current worker's registration (`prepare` or a replacement) and that a stub with no `started` or `filled` row has none; four added conditions got their own phrases (the overlap item form, the question kind, the group order, the first-line flip).
+Fixes made after the QA review of this task (a model review that is not one of the independent reads): the replacement id rule now says the id is also limited in length (by `register_worker`, no number copied); the preflight list now holds the front matter that is not wrapped by `---` lines, the missing `hooks` key and the copy that cannot be read; the deadline sentence now says the clock starts at the current worker's registration (`prepare` or a replacement) and that a stub with no `started` or `filled` row has none; four added conditions got their own phrases (the overlap item form, the question kind, the group order, the first-line flip). No independent read followed these fixes; the second QA review of the task read them and found no disagreement.
 
 Left after the last read (notes only): the first failing worker reported by the end check is the guard-log fault when a worker has both faults; every worker line is cut by the worker text cap and the characters backtick, angle bracket and square bracket are replaced when a filled file is parsed; `why` names the reset only when the first waiting file is the reset one.
+
+## refs/intake.md (Task 9)
+
+Code read: `scripts/lib/intake.py` (all), `scripts/lib/config.py` (`load`, `validate`, the amend lists), `scripts/lib/branches.py`, `scripts/lib/gh.py` (`auth_status`), `scripts/lib/rulings.py` (`add`, the `branch-role` check), `scripts/lib/state.py` (`create_run`, `open_run`, `tighten`, `hold`, `refuse_if_stopped`, `ends_0`), `scripts/lib/closeout.py` (`NO_BLOCK`, `WAIT_CODES`, `prints_block`), the `intake`, `status` and `ruling add` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
+
+Verification rows owned: B14 (intake prints no result block, `status --stop <code>` does; with `--run` a `--config` on the command line wins): held, fixed. IA-D27 to D32 (the config refusals, the approver rule results, the watcher-ready conditions, a malformed identity file, umask and run folder permissions, `intake --run` re-reading everything): held, fixed. IA-D37 (a relative `run_root` is taken from the folder the command runs in): held, fixed. M10 (the default run root sentence was pinned by no test): a phrase now pins it with its neighbours. Text lines are the lines of the ref before the fix of that read.
+
+Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.
+
+| read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| 1 | 6 | `intake.py:53-59`, `gh.py:353-358` | `gh` is signed in "with the scopes this skill needs" | only `gh auth status` is run; no scope is read, and the same code covers `gh` missing or timing out | sentence rewritten |
+
+Fixes made from the notes part of read 1: the per-repository order (unreadable, owner, rename, node id, then the fork parent after the loop); the `DECISION NEEDED:` line names every open repository and role; `E-ITER-OVERWRITE-REFUSED` joined the stop list (`intake --run` on a stopped run).
+
+Fixes made after read 2, from the QA reviews of this task (not independent reads; no independent read followed them): the unique-id wording says repository key, person id or login; the amend sentence says adding or removing a repository entry is refused too; a sentence says `intake --run` reads every live fact again and rewrites `facts.json`; eleven added conditions got their own phrases (the line 5 refusals, the Status, Approved and `yes` clauses, the permission tightening, the pointer and exit-4 parentheses, the unresolved-name rule and the `--run` out clause).
+
+Left after the last read (notes only): a non-user writer account gives approver rule `no` before any list is read, even when its id is on a list; the writer's own access comes from the repository's `push` flag and a failed access read of another person is recorded as `unknown` and not as a difference; the milestones and the organization issue fields are also read (a failure is `E-ITER-GH-READ`); a failed read of the approver directory listing stops with `E-ITER-GH-READ` and is not `unknown`; an empty `branches` object beside an identity file is accepted; `E-ITER-RUN-LOCKED` also arises from another session's lock; `--run` without `--config` falls back to the install default when the run has no `facts.json`; a failing `intake --run` prints no `dir=`.
+
+## refs/snapshot.md (Task 10)
+
+Code read: `scripts/lib/snapshot.py` (`pull`, `write_pull`, `read_open_issues`, `read_pulls`, `live_open_count`, `read_board`, `read_blocked_by`, `board_rows`, `ongoing_rows`, `carryover_rows`, `pr_link`, `branch_matches`, `read_branches`, `closeout_note`), `scripts/iterplan.py` (`_pull`, `_carryover`, `_ongoing`, `_no_snapshot`, `_main`), `scripts/lib/state.py` (`ends_1`, `hold`, `refuse_if_stopped`), `scripts/lib/gh.py`, `scripts/lib/keys.py`, `scripts/lib/intake.py` (`pick_iteration`), `scripts/lib/tables.py`, `data/tsv-schemas.json`, `data/error-codes.json`.
+
+Verification rows owned: none (no row of table B or U names this ref). The task asked for an independent read and for the three codes the reader needs (`E-ITER-RUN-LOCKED`, `E-ITER-RUN-NOT-FOUND`, `E-ITER-OVERWRITE-REFUSED`); the ref already lists all three.
+
+Disagreements reported by read 1: 0 (one read; it listed six notes and counted none). The QA review of this task then found two of those notes to be disagreements that matter (the reader's own rule: a rule sentence that omits or widens an enforced condition), so they were fixed and a second independent read was run (its count is in the table below).
+
+| read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| QA after read 1 | 7 | `snapshot.py:409-424` | a pull request's head branch counts when it holds the branch pattern with the number | the same rule as for remote branches: the number is followed by `-` or the end of the name | clause and example added |
+| QA after read 1 | 19 | `snapshot.py:171-192` | a board item whose field values spill onto a second page gives `E-ITER-GH-READ` | only an issue of a configured repository is checked; pull request items and items of other repositories are skipped first | sentence rewritten |
+
+Left after the last read (notes only): a blocker read that fails after three tries is recorded as `unknown` and does not stop the run; `E-ITER-RUN-NOT-FOUND` also arises from a missing run folder or `state.json` and from a missing `config.lock.json`; a key table or schema refusal in `pull` prints as `E-ITER-USAGE` with exit 1; `carryover` also gives `E-ITER-SNAPSHOT-COUNT` when `board.tsv` is missing.
+
+## refs/approve.md (Task 12)
+
+Code read: `scripts/iterplan.py` (`_live`, `_plan_writes`, `_brief`, `_ruling_approve`, `_approve`), `scripts/lib/live.py`, `scripts/lib/writeplan.py`, `scripts/lib/brief.py`, `scripts/lib/review.py` (`loop_state`, `blocking_rows`, `refuse_while_blocking`, `open_decision_rows`, `acceptance_problems`), `scripts/lib/qa.py` (`plan_stale`), `scripts/lib/rulings.py`, `scripts/lib/state.py` (`plan_inputs`, `ends_10`), `data/release-pieces.json`, `data/thresholds.json`, `data/error-codes.json`, `data/vocabulary.json`, `templates/build/approval-brief.md`.
+
+Verification rows owned: B2 (the `E-ITER-REVIEW-CAP` wait also counts an unreadable row, `review.py:23-28, 233-268`): held, fixed. B15 (the `E-ITER-LIVE-DRIFT` line carries the count and the first difference only; the full list is in the receipt and `live/<stamp>.json`, `iterplan.py:1770-1780`): held, fixed. IA-D40, the part for `approve.md:10` (links review rows also count at the cap): held, fixed (the `handoffs.md` part is in Task 13).
+
+Disagreements reported by read 1: 0 (one read; it found none that matters). The first edit pass (before read 1) made the changes of the rows above, as the rows of this table (the text line is the line of the ref before the fix):
+
+| read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| before read 1 (B2) | 10 | `review.py:23-28, 233-268` | the cap wait needs an unresolved `safety`, `data-loss` or `missing-requirement` row | an unreadable row counts too (the strictest kind) | `unreadable` added |
+| before read 1 (B15) | 7 | `iterplan.py:1770-1780` | the message lists each difference | the printed line carries the count and the first one; the full list is in the receipt and `live/<stamp>.json` | sentence rewritten |
+| before read 1 (IA-D40) | 10 | `review.py:390-411` | the plan review rows | the links review rows count too, in any status but `resolved` | clause added |
+
+Fixes made after the QA review of this task (not an independent read): step 4 now says the first refusal is a stale live read or a stale write plan and lists the four causes of the second (`qa.py:62-81`).
+
+Fixes made from the notes part of read 1: the comparison of `apply-plan.tsv` with a fresh plan is stated after the review checks (it comes last in `brief`); a changed map also changes the plan code, so an old line gets `E-ITER-APPROVAL-STALE` first.
+
+Left after the last read (notes only): a story that is already approved, or whose approval cannot be read, is never counted or deferred by the trigger-label cap although it lacks the label (the next bullet says such a story gets no label row).
+
+## refs/handoffs.md, refs/publish.md and refs/refresh.md (Task 13)
+
+Code read: `scripts/iterplan.py` (`not_built`, `_loose`, `_main`, `_finish`, `_prepare_qa`, `_check_qa`, `_live`, `_status`, the `register` calls), `scripts/lib/state.py` (`hold`, `refuse_if_stopped`, `take_over`, `has_unbuilt_line`, `ends_8`, `ends_12`, `ends_13`, `plan_inputs`, `_files_under`, `_fenced_body`, `stale_waves`, `next_wave`), `scripts/lib/closeout.py` (`escalations`, `unbuilt_waves`, `outcome_of`, `values_for`, `close`, `published`), `scripts/lib/intake.py` (`record_stub`, `ensure_unbuilt_lines`), `scripts/lib/live.py` (`read`, `drift`, `previous_projection`), `scripts/lib/qa.py` (`unbuilt_message`), `scripts/lib/config.py`, `data/vocabulary.json`, `data/qa-reads.json`.
+
+Verification rows owned: IA-D40, the part for `handoffs.md:9` (any file already under `handoff/` joins the plan hash): held, fixed. No other row names these three refs.
+
+Disagreements reported by read 1: handoffs.md 1, publish.md 1, refresh.md 2; by read 2 (the three refs together): 0. Of the four of read 1, three held; one held in part (see the table). Text lines are the lines of the ref before the fix of that read.
+
+| ref and read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| handoffs, before read 1 (IA-D40) | 9 | `state.py:334-368` | the fenced bodies of its files join the hash when this wave is built | they join it now: any file under `handoff/` changes the plan code, and no verb makes one | sentence rewritten |
+| handoffs, 1 | 7 | `iterplan.py:1876-1879, 2013-2016, 390-400` | `prepare qa --target handoffs` and `check qa --target handoffs` "also" print the not-built line and exit 2 | only with a `--run` this session holds (no `--run`: `E-ITER-USAGE`; another session's run: `E-ITER-RUN-LOCKED`); they add a record line and a receipt and never the wave 8 line | clause added |
+| publish, 1 | 11 | `closeout.py:102-103, 250-261`, `iterplan.py:320-338` | wave 13 reports `partial` with the sentence `wave 12 is not built` | held in part: the reader's case (no `publish-prep` call, no record line) does not arise, because `intake` writes the line into every run; two sentences now say so, and that a stopped run reports `stopped` with no escalation | two clauses added (also in handoffs line 11) |
+| refresh, 1 | 8 | `live.py:250-263`, `iterplan.py:1772-1779` | `live` compares with the previous `live` read | an issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time and is reported on every `live` until `pull` runs again | sentence added |
+| refresh, 1 | 8 | `state.py:179-192, 687-705` | an unclosed run is resumed | a run an installed-file change stopped is not resumed, and another session's run needs `worker --take-over` first | clause added |
+
+Fixes made from the notes part of the reads: publish.md says `published` is null while there is no folder inside `publish/`.
+
+Left after the last read (notes only): `live` needs the plan files of waves 1 to 6, not the wave 7 map; `prepare qa --target refresh` and `check qa --target refresh` also need `--run` and the lock and add a record line and a receipt; `live` compares nine columns of `live/plan-facts.tsv`, which keeps the last row of a key that left the plan; a skill name in `publish_skill` starts with a letter, holds lower-case letters, digits and hyphens and is limited in length; a stopped run gets no appended wave line; `open_run` changes file modes under the run folder (a permission change, not content).
+
+## refs/return-contract.md (Task 14)
+
+Code read: `scripts/lib/closeout.py` (all), `scripts/lib/state.py` (lock functions, `next_wave`, `ends_*`), `scripts/lib/journal.py`, `scripts/lib/review.py` (`blocking_rows`, `loop_state`, `TARGETS`), `scripts/lib/readycheck.py` (the two section headings), `scripts/lib/intake.py` (the unbuilt lines), `scripts/iterplan.py` (`_status`, `_write_status`, `_main`, `emit`), `data/error-codes.json`, `data/vocabulary.json`, `templates/build/result.md`, `templates/build/status.md`.
+
+Verification rows owned: B1 (the escalation list names only the first unended wave and the unbuilt waves; the code also lists the approval wait, unresolved blocking review rows, each failed, interrupted, drifted or restricted write, each story the watcher would skip and the board counts when any is not clean, `closeout.py:222-257`): held, fixed. IA-D25 (the `board` count mapping: `drift` and `failed` both count as `mismatches`, `left-alone` and `intent` count nowhere): held, fixed. IA-D26 (the exit codes and fixed `next` texts of `status --stop`): held, fixed. M15 (the "wait codes print no block" sentence was pinned by no test): a phrase now pins it with its neighbours.
+
+Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.
+
+| read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| 1 | 8 | `closeout.py:478-490` | the record gets the ClickUp line when `clickup_skill` is not `none` and the skill is installed | `close` never reads the config field or looks for the skill: the line is written once, whenever the run lock exists | clause added |
+
+Fixes made after the QA review of this task (not an independent read): the result-line sentence now says the full set is for a call with a run and `status --stop` without a run carries only `outcome` and `stop`; the review rows are stated as one sentence naming every row; step 3 says the record flip, lock release and ClickUp line happen only when the run lock exists; "stale or unended" for waves 8, 10 and 12; the order prefix of the escalation list has a phrase.
+
+Left after the last read (notes only): `check_lock` tests the stop recorded in the run's state, not one passed as `--stop`; `wave` counts only end checks, so a wave listed as stale can still count as ended; `next` is never null in this version unless a stop supplies it.
+
+## refs/apply.md (Task 11)
+
+Code read: `scripts/lib/apply.py` (all), `scripts/lib/gh.py` (`approved_refusals`, `set_approved`, `write`), `scripts/lib/journal.py`, `scripts/lib/writeplan.py` (`piece`, `classify`, the `Backlog` rule), `scripts/lib/live.py`, `scripts/lib/readycheck.py`, `scripts/lib/review.py`, `scripts/lib/qa.py`, `scripts/lib/intake.py`, `scripts/lib/state.py` (`ends_11`), `scripts/lib/closeout.py`, the `apply` and `ready-check` verbs of `scripts/iterplan.py`, `data/error-codes.json`, `data/release-pieces.json`.
+
+Verification rows owned: B3 (a row an earlier run verified is read again and a settled row is never written again): held, fixed. B13, the part for `apply.md:9` (the Status is written over `Backlog` too, and the sentence then repeated "two rulings are the only exceptions"): held, fixed. IA-D33 to D35 (the `approved` guard needs the label's event time and GitHub's clock; a 403 or 404 on a write reads as `restricted`; a timed-out write is re-read, never repeated; four failed-before-call cases; the target iteration of the count rule; `E-ITER-WRITE-FAILED` wins over `-DRIFT`): held, fixed. Text lines are the lines of the ref before the fix of that read.
+
+Disagreements reported by read 1: 1, by read 2: 1, by read 3: 1 (three reads). All 3 held. The first edit pass (before read 1) made the changes of the rows above.
+
+| read | text line | code | what the text said | what the code does | what changed |
+|---|---|---|---|---|---|
+| 1 | 10 and 8 | `apply.py:478, 693-719` | a repeat of `apply --approved` reads settled rows again and gives `already-correct` | the first repeat only: the second run's `approved` row is `already-correct`, not `verified`, so on a third run the story's watcher rows and its `approved` row read as `drift`, exit 1, and wave 11 does not end | sentence added |
+| 2 | 30 | `readycheck.py:344-357` | `ready-check` lists each approved story the watcher would skip | it judges only a story whose `approved` row last ended `verified`; one that ended `already-correct` goes to the left-to-a-person list and is not checked | sentence added |
+| 3 | 10 | `apply.py:477-499, 500-558` | a settled row is never written again | the `approved` row whose earlier state was `already-correct` has no read-only branch: with the Approved field cleared since, the guarded write runs and can approve again | sentence added |
+
+Fixes made from the notes part of the reads: the journal values keep their text with whitespace runs folded to one space (not their real text); an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs.
+
+Left after the last read (notes only): a dropped row that an earlier run journaled as settled does not stop the guard; `refuse_while_blocking` still refuses a deferred strict row and not an open Decision row; the verdict message gives a count of drifted rows, not their names (a sentence of the ref says "names"); the count rule checks one way only; other rows also end `failed` before a call (a required row that did not end well, a guard refusal, a failed read); `decide` returns `left-alone` from the plan's `blocks approved` flag before it reads the value; a missing `apply-plan.tsv` gives exit 1 with no error code; the dry run does not read the rows of closed issues or switched-off kinds; `E-ITER-GH-READ` (exit 3) can come from the board reads and skip the verdict and `restricted-writes.md`; `assignee-add` is `verified` only when the login is in GitHub's answer, unless the call timed out.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
deleted file mode 100644
index 5c123b1a0..000000000
--- a/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
+++ /dev/null
@@ -1,319 +0,0 @@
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
-| 3n | 3 | `iterplan.py:1549-1562` | `assign` writes `plan/assignment.tsv` and `plan/themes.tsv` | on `E-ITER-NO-OWNER` it returns before either write | sentence says both are written only when every story has a candidate |
-
-Left after the last read (notes, or a code question for the owner): the `permission` light tag never changes a result because any gate other than `none` already fails the light profile (`assignment.py:83-84, 96-99`); `LIGHT_TAGS` in `assignment.py:20-22` is defined and not used; `assignment.py:128` handles a null `max_stories` that the config refuses; G7 appears in `SKILL.md` and the ref with no code behind the name.
-
-## refs/dependencies.md (Task 4)
-
-Code read: `scripts/lib/themes.py` (`parse_dependencies`, `find_cycle`, `check_text`), `selection.py` (hard-edge loading, rule 16), `workmap.py` (`load_inputs`, `lanes_for`, `start_info`), `live.py` (`planned_keys`, `projection`, `drift`, `read`, `write`), the `check buckets`, `build map` and `live` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B10 (a `merge-scope` pair orders two stories only when that closes no cycle, otherwise it is skipped, `workmap.py:148-160`): held, fixed. AL-D9 (the drift compares every plan-facts column except `evidence`, not only open blockers, `live.py:32, 125-145`): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 6, by read 2: 0 (two reads; the last found none that matters). All 6 of read 1 held.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 35 | `themes.py:290-291, 300-304` | a line that does not parse or names an unknown key fails | a story that waits for itself also fails (`a story cannot wait for itself`) and, for a kind of the cycle check, gives `E-ITER-CYCLE` | sentence added |
-| 1 | 38 | `workmap.py:619-621, 634-667, 207-209` | each edge adds a note, a wait or a start line | the map keeps one edge per story, prerequisite and kind; the first source read wins and a later copy loses its scope, condition and evidence; two `after-state` lines keep the first | sentence added |
-| 1 | 38 | `workmap.py:244-259` | an edge to another owner becomes a start check "between people" | a `merge-scope` pair between two owners adds that check for the later story only | sentence added |
-| 1 | 39 | `live.py:39-58` | `live` reads each planned story | it reads the stories of `plan/map.json` (or the selected rows without a map), every open issue assigned to a login whose person has left, and every key a `move` ruling sends to another iteration | list added |
-| 1 | 39 | `live.py:246, 255-263`, `iterplan.py:1759-1777` | a change is reported once | an issue opened since the snapshot is reported on every `live` until a new snapshot is pulled, because a live read does not update `keys.tsv` | sentence rewritten |
-| 1 | 39 | `live.py:246, 259` | an issue has opened since the snapshot | only an issue of a repository in scope | clause added |
-
-Fixes made from the notes part of read 1: none; the notes concern wording that changes no condition, or detail that `refs/map.md` states.
-
-Left after the last read (notes only): the spacing around the bar in a dependency line is not enforced (the code splits on a bare bar and strips); the cycle message lists every story the lane build could not place, not only the cycle members (`workmap.py:190`); `check buckets` stops at once when the Themes section has no theme block, so the dependency checks do not run then (`themes.py:212-213`); `live` also writes the full read files and fails with exit 1 when `keys.tsv` or a plan file is missing (`iterplan.py:1731-1742`), and `--require-fresh` exits 4 with `E-ITER-LIVE-STALE`.
-
-## refs/themes.md (Task 5)
-
-Code read: `scripts/lib/themes.py` (`check_file`, `check_text`, `parse_themes`, `parse_dependencies`, `find_cycle`, `stub_text`), `cards.py` (`batch_state`, `flip_when_quiet`), `workers.py` (the byte-for-byte flip check), `state.py` (`check_overwrite`, `quiet_status`, `ends_3`), `config.py` (feature ids and listed themes), `rulings.py` (`feature` ruling), the `prepare merge` and `check buckets` verbs of `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B11 (what `check buckets` refuses and the quiet and deadline rule): held, fixed. AL-D10 (the theme and dependency rules the checker applies that the ref left out): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 4, by read 2: 4, by read 3: 2 (three reads, the most allowed; read 3 found two Medium items, both fixed, and no Blocking one). All 10 held. The per-read split of the first eight is by change group below, because I wrote this section after the fact and did not keep each read's own numbering.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 or 2 | 5 | `iterplan.py:401-403, 1118-1131`, `state.py:640-659` | `prepare merge` refuses until wave 2 has ended, then the overwrite check | the overwrite check runs first (exit 4), and only for a worker record that is `started` or `filled` | order and exit code added |
-| 1 or 2 | 6 | `themes.py:310-320`, `cards.py:356-364`, `workers.py:435-462` | `check buckets` flips after quiet time | it refuses when the file is missing, a fill marker is left, no stub was recorded, or the text outside the markers changed (the first-line flip is the one allowed change) | refusal list added |
-| 1 or 2 | 6 | `state.py:754-762`, `cards.py:436-451` | flips only after quiet | it exits 1 while the file is changing (`quiet_seconds`) and when the file is unchanged since the worker started for `worker_deadline_minutes`; a foreign `Status: complete` is put back to `Status: incomplete` | quiet, deadline and reset rules added |
-| 1 or 2 | 10 | `themes.py:211-213, 228-236, 117-127` | every issue in exactly one theme, as a row with a rank | at least one `### Theme:` block; a key in two themes or in none fails; the same key twice in one theme fails; rank has no leading zero; the row starts with `- ` and has exactly three parts | clauses added |
-| 1 or 2 | 11 | `themes.py:111, 114, 263-266` | one `feature` and one `feature_reason` | also at most one `evidence` line (a second line of any of the three fails) | clause added |
-| 1 or 2 | 12 | `themes.py:254-262, 267-270` | a listed theme is never in another feature; a theme in `other` has reason `none` | a listed theme keeps reason `listed`; `listed` is refused for an unlisted theme; a theme is in `other` exactly when its reason is `none` | sentence rewritten |
-| 1 or 2 | 14 | `themes.py:174-201, 288-289, 321-329` | there is no cycle; keys of this run | keys of the form of a story key that the snapshot knows (`manifest.tsv`, `keys.tsv`, `known.tsv`); the cycle check covers `hard`, `partial`, `completion` and `planned-order` only, so a loop of `conditional` or `after-state` lines passes | two clauses added |
-| 1 or 2 | 16 | `iterplan.py:1194-1199`, `state.py:500-529` | a failed check prints each problem | it prints `problems`, `first` and `code`; the full list is in the `errors` of the receipt | sentence rewritten |
-| 3 | 5 | `iterplan.py:1130-1131`, `state.py:640-659` | `--rebuild` backs the file up and resets the wave 3 worker records | only the backup depends on `--rebuild`; the reset runs whenever any wave 3 worker record exists, in any state | clause rewritten |
-| 3 | 6 | `cards.py:436-443`, `iterplan.py:1193-1200` | a foreign `Status: complete` is put back to `Status: incomplete` | only on a call where every content check passed; a failed content check leaves the first line alone | clause added |
-
-Fixes made from the notes part of read 3: the garbled deadline clause ("`worker_deadline_minutes` of the same file have passed") now says the file has not changed since the worker started and the deadline has passed since the worker started.
-
-Fixes made after the QA review of this task (a model review that is not one of the three independent reads): the duplicate-line sentence now says a second line fails only when the first held text (`themes.py:114`), and a sentence says a waiting or reset call prints `waiting`, `why` and `file`. The QA reviewer's note that the first eight rows carry "1 or 2" instead of one read number stands: the split was not kept.
-
-Left after the last read (notes only): an indented `- ` line in `## Dependencies` is skipped silently; an `after-state` line with an empty field reports "does not parse" (an edge line with five parts and an empty evidence field gives the evidence message); any theme name ending in `/<digits>` counts as a part and parts share one feature and reason even when no theme was split (`themes.py:271-275`); when no theme block exists the single problem is reported and the dependency checks do not run; the wait and reset failures of `check buckets` print `waiting`, `why` and `file` instead of `problems` and `first` (`iterplan.py:1202-1209`).
-
-## refs/links.md (Task 6)
-
-Code read: `scripts/lib/links.py` (`candidate_pairs`, `make_slices`, `title_words`, `PATH`, `IDENT`, `GATE_DECIDES`, `parse_report`, `parse_adjustment`, `check_slices`, `check_pair`, `plan_rows`, `apply_links`, `repeat_safe`), `cards.py` (`BODY_CHARS`, `COMMENT_CHARS`, `batch_state`, `flip_when_quiet`), `workers.py`, `state.py` (`check_overwrite`, `worker_started`, `ends_4`), `qa.py` (`_qa_round`, `candidate_parts`, `run_reads`), `review.py`, `intake.py` (`check_review_engine`), the `pairs`, `check links`, `apply links`, `prepare qa` and `worker` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/thresholds.json`, `data/error-codes.json`.
-
-Verification rows owned: B8 (`E-ITER-NO-REVIEW-ENGINE` is raised only at intake, wave 0, never in wave 4): held, fixed. AL-D13 (the candidate-pair signals, their cuts and the slice rule) and AL-D14 (the report failure modes, the gate-word pattern, the no-pairs behaviour and the preflight order): held, fixed. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 5, by read 2: 5, by read 3: 0 (three reads). All 10 held.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 5 | `links.py:89-103`, `cards.py:25-26, 73, 117` | a pair is a candidate when the issues mention each other | the signal reads the body and the comments only (not the title), each cut at `BODY_CHARS` and `COMMENT_CHARS`; a key or `#<number>` past the cut is not seen; `#<number>` counts only for the same repository | signal list rewritten |
-| 1 | 7 | `links.py:325-332` | a report fails when its blocks do not match | an ISSUE-block mismatch does not skip the pair judging, a PAIR-block mismatch does | parenthesis added |
-| 1 | 11 | `links.py:31-35` | the gate words need a verb close to them | the verbs match as word prefixes (settle, setup and clearly count), the noun is a whole word, the stretch holds no full stop or semicolon, and a second branch takes the noun followed by a participle | sentence rewritten |
-| 1 | 8 | `iterplan.py:1387-1388, 1443-1449` | `apply links` writes five files | with no pair `check links` and `apply links` write none of the five, `plan/questions.tsv` included | sentence added |
-| 1 | 5 | `iterplan.py:1265-1277` | the preflight runs, then the stubs are written | with no pair the preflight is skipped; with a pair it runs before any write and its failure is `E-ITER-WORKER-STALLED` (exit 4) | order added |
-| 2 | 5 | `links.py:28` | they name the same file path | the pattern needs a path not preceded by a slash, dot, hyphen or word character, so an absolute path and the path in a URL are not seen, and `./src/a.py` is not `src/a.py` | clause rewritten |
-| 2 | 5 | `iterplan.py:1280-1281, 1963-1964`, `state.py:640-659` | a stub a worker started is refused unless `--rebuild` | only a worker row that is `started` or `filled` refuses; a links review round abandons the wave 4 rows, so a later `pairs` overwrites the filled reports | clause added |
-| 2 | 7 | `links.py:311`, `cards.py:356-364`, `iterplan.py:1963-1965` | the recorded stub is the one the driver wrote | after a review round the wave 4 snapshot holds the filled, flipped report, so a later edit fails the check | parenthesis added |
-| 2 | 7 | `links.py:219-221, 229-251` | the adjustment forms with `<text>` | a continuation line makes an adjustment fail the full-line match | clause added |
-| 2 | 19 | `qa.py:567-597`, `gh.py:289-315` | the stops list | `prepare qa` also stops with `E-ITER-GH-READ` (exit 3) after three failed live reads | stop added |
-
-Fixes made from the notes part of read 2: the title-word clause now says four or more letters or digits, not all digits; the identifier clause now names its character set; "nothing is written" after a failed preflight now says no plan file is written (a record line and a receipt are still written).
-
-Fixes made after the QA review of this task (not one of the three independent reads; no independent read followed them): the gate sentence now says the verb comes before the noun in the first branch and that the participle branch has the same kind of short stretch (`links.py:33-34`); a sentence says `pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists (`iterplan.py:1282-1283`); a sentence gives the `waiting`, `why` and `file` output and the deadline rule of the flip (`iterplan.py:1410-1421`, `state.py:754-759`); the one-line adjustment sentence says an indented continuation line after text fails and that text on an indented line after the form's colon passes (`links.py:219-220, 233`); a phrase pins the dry run's "writes no plan file". The "left" note about the adjustment is therefore replaced by the text.
-
-Left after the last read (notes only): an unindented line after the field label `adjustment:` is not joined to it (`links.py:219`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).
-
-## refs/review.md (Task 7)
-
-Code read: `scripts/lib/qa.py`, `scripts/lib/review.py`, `scripts/lib/brief.py` (`parse_line`), `rulings.py`, `workers.py`, `state.py` (`ends_4`, `ends_9`, `check_overwrite`), `apply.py` (`check_approved`), `data/qa-reads.json`, `data/vocabulary.json`, `data/error-codes.json`, the `prepare qa`, `check qa`, `brief`, `ruling approve` and `worker` verbs of `scripts/iterplan.py`, and the engine commands under `src/superclaude/cli/review/` (`merge`, `ledger revise`, `defer`, `verdict`).
-
-Verification rows owned: B7 (the `check qa` refusal list at `review.md:10`, `review.py:38-196`, `iterplan.py:2025-2052`): held, fixed. AL-D25 (a member that cannot be read back counts as unreadable), AL-D26 (`accept-findings` takes `<target>:<id>` and needs the target's state `escalate`) and AL-D27 (the cap also trips on ESCALATE and the plan cap check runs first): held, fixed.
-
-Disagreements reported by read 1: 7, by read 2: 1, by read 3: 1 (three reads). All 9 held.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 7 | `iterplan.py:1896-1911`, `qa.py:144-180` | `prepare qa` for `links` needs every link report complete and `link-dependencies.tsv` | it also refuses (exit 1) when there are no link reports at all | clause added |
-| 1 | 10 | `review.py:32, 209-222` and the `check qa` verb | `check qa` refuses a report that fails its checks | the full refusal list: no round, missing stub or candidate, changed loop hash, fill marker, heading, block, JSON, id, severity, `blocking`, category, claim, anchors, `prior` lines, hashes, first line | list added |
-| 1 | 13 | `review.py:246-256` | a member whose report cannot be read back counts as unreadable | a category outside the four counts as unreadable too | clause added |
-| 1 | 19 | `iterplan.py:2143-2164, 2242-2308`, `review.py:399-411` | `brief` and `ruling approve` raise `E-ITER-REVIEW-CAP` after their earlier checks | the earlier checks of `ruling approve` are the approver, relayed name, `--at` time, line format, run, plan code and token checks; after the cap check both refuse with `E-ITER-REVIEW-STALE` unless the plan review is `pass`, `accepted-at-cap` or `escalate` with open Decision rows (and, for `ruling approve`, every open row named) | refusals and order added |
-| 1 | 19 | `iterplan.py:2300-2308` | every open Decision row must be named | only for a plan review in state `escalate`; a review in `pass` or `accepted-at-cap` needs no token | sentence rewritten |
-| 1 | 23 | `state.py:846-847`, `review.py:323-326` | wave 9 ends on PASS, or when the wait was answered | it ends on state `pass` or `accepted-at-cap`; an answered wait alone ends nothing | sentence rewritten |
-| 1 | 7 | `iterplan.py:1912-1916` | the guard preflight was not mentioned for `prepare qa` | it runs after the candidate parts exist: a failure is `E-ITER-WORKER-STALLED` (exit 4), then the overwrite check runs | clause added |
-| 2 | 19 | `iterplan.py:2152-2158, 2144, 2294`, `review.py:312-315` | `E-ITER-REVIEW-STALE` also when the plan review is blocked | a blocked review always gives `E-ITER-REVIEW-CAP` first, so the case never reaches the stale refusal | clause removed, sentence added |
-| 3 | 19 | `review.py:312-319`, `iterplan.py:2147-2164, 2295-2308` | the plan review "went stale" refusal covers the cap case | the staleness test runs only when the last verdict is PASS; at the cap only the plan code and `plan-writes` checks catch a later change | clause added |
-
-Fixes made after the QA review of this task (a model review that is not one of the three independent reads): the three length numbers of the `check qa` list (id, claim and anchor length) are replaced by what `check_finding` allows, because the plan forbids a size number as a limit; the not-valid-JSON clause has its own pinned phrase; the findings heading is stated as any level and any letter case; the row-ownership sentence above was wrong and is corrected. The review engine's round cap (three rounds, `CAP` in the engine, `cap_reviews` in a ledger) is kept as written: it is a count of review rounds the user's own rule sets, not a size of the plan. This is listed in the result file as a point for Clay to confirm.
-
-Fixes made from the notes part of read 3: the end condition of wave 4 now names the states `pass` and `accepted-at-cap`. Read 2 notes (the exact-line format check of `ruling approve`) were added to the list of earlier checks.
-
-Fixes made after the second and third QA reviews of this task (not independent reads; no independent read followed them): the stub-hash refusal now says a missing hash fails too, the order prefix of the `prepare qa` preflight sentence has its own phrase, the defer step is its own sentence that starts once the approval is recorded, the not-valid-JSON clause has its own phrase, and the findings heading is stated as any level and any letter case. The design files (`docs/designs/sc-iteration-plan.md:615, 782`) say the cap trips on ESCALATE "with rows still blocking"; the code trips on ESCALATE alone (`qa.py:125`). That is looser than the ref and is handled with the design copies in Task 15.
-
-Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
-
-## refs/cards.md (Task 8)
-
-Code read: `scripts/lib/cards.py` (all), `scripts/lib/workers.py` (all), `scripts/lib/state.py` (`quiet_status`, `check_overwrite`, `worker_started`, `check_install`, `refuse_if_stopped`, `hold`, `take_over`, `ends_2`), the `prepare`, `check cards` and `worker` verbs of `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`, `data/error-codes.json`, `templates/card-file.md`, `templates/prompts/prompt-card.md`.
-
-Verification rows owned: the table U rows for this ref (the copied quiet-time number, the scope of "only other keys", the extra `check cards` refusals, the batching rule, the replacement id pattern and the extra preflight causes): all held and fixed. No table B row names this ref. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 3, by read 2: 0 (two reads; the last found none that matters). All 3 of read 1 held. The first edit pass (before read 1) made the changes of the pre-read list: the copied number `90 seconds` is gone (the text names `quiet_seconds`); the `check cards` order and every card refusal were written out; the batching rule, the overwrite order, the replacement rules and the end-check order were added.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 5, 7, 9 | `workers.py:419-429`, `iterplan.py:1030-1040, 1054-1068`, `state.py:640-659` | a stub "a worker started" is refused, and the deadline runs from "the worker started" | the row is `started` from the moment `prepare` registers the worker, so a second plain `prepare` is refused at once and the deadline clock starts at registration; a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild` | three sentences rewritten |
-| 1 | 7 | `cards.py:303-311` | a gate other than `none` must carry its text | the word before the colon must also be a word of `card_gate_kinds` | clause added |
-| 1 | 5 | `cards.py:25-26, 62-75, 117` | `prepare` reads the issue and its comments | the body and the comments are cut at fixed lengths; a worker never sees the rest and `check cards` does not check that a linked comment exists | clause added |
-
-Fixes made from the notes part of read 1: `open-questions` may be `none` and the leading dash is optional; the machine lines only have to be present; the end check stops the wave, and only the installed-file stop marks the run stopped; a restart after `--take-over` does not use up the one replacement; a stub already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4), not exit 2. From read 2 (an observation, not a disagreement): with no open in-scope issue no `manifest.tsv` exists, so wave 2 never ends; a sentence says so.
-
-Fixes made after the QA review of this task (a model review that is not one of the independent reads): the replacement id rule now says the id is also limited in length (by `register_worker`, no number copied); the preflight list now holds the front matter that is not wrapped by `---` lines, the missing `hooks` key and the copy that cannot be read; the deadline sentence now says the clock starts at the current worker's registration (`prepare` or a replacement) and that a stub with no `started` or `filled` row has none; four added conditions got their own phrases (the overlap item form, the question kind, the group order, the first-line flip). No independent read followed these fixes; the second QA review of the task read them and found no disagreement.
-
-Left after the last read (notes only): the first failing worker reported by the end check is the guard-log fault when a worker has both faults; every worker line is cut by the worker text cap and the characters backtick, angle bracket and square bracket are replaced when a filled file is parsed; `why` names the reset only when the first waiting file is the reset one.
-
-## refs/intake.md (Task 9)
-
-Code read: `scripts/lib/intake.py` (all), `scripts/lib/config.py` (`load`, `validate`, the amend lists), `scripts/lib/branches.py`, `scripts/lib/gh.py` (`auth_status`), `scripts/lib/rulings.py` (`add`, the `branch-role` check), `scripts/lib/state.py` (`create_run`, `open_run`, `tighten`, `hold`, `refuse_if_stopped`, `ends_0`), `scripts/lib/closeout.py` (`NO_BLOCK`, `WAIT_CODES`, `prints_block`), the `intake`, `status` and `ruling add` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.
-
-Verification rows owned: B14 (intake prints no result block, `status --stop <code>` does; with `--run` a `--config` on the command line wins): held, fixed. IA-D27 to D32 (the config refusals, the approver rule results, the watcher-ready conditions, a malformed identity file, umask and run folder permissions, `intake --run` re-reading everything): held, fixed. IA-D37 (a relative `run_root` is taken from the folder the command runs in): held, fixed. M10 (the default run root sentence was pinned by no test): a phrase now pins it with its neighbours. Text lines are the lines of the ref before the fix of that read.
-
-Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 6 | `intake.py:53-59`, `gh.py:353-358` | `gh` is signed in "with the scopes this skill needs" | only `gh auth status` is run; no scope is read, and the same code covers `gh` missing or timing out | sentence rewritten |
-
-Fixes made from the notes part of read 1: the per-repository order (unreadable, owner, rename, node id, then the fork parent after the loop); the `DECISION NEEDED:` line names every open repository and role; `E-ITER-OVERWRITE-REFUSED` joined the stop list (`intake --run` on a stopped run).
-
-Left after the last read (notes only): a non-user writer account gives approver rule `no` before any list is read, even when its id is on a list; the writer's own access comes from the repository's `push` flag and a failed access read of another person is recorded as `unknown` and not as a difference; the milestones and the organization issue fields are also read (a failure is `E-ITER-GH-READ`); a failed read of the approver directory listing stops with `E-ITER-GH-READ` and is not `unknown`; an empty `branches` object beside an identity file is accepted; `E-ITER-RUN-LOCKED` also arises from another session's lock; `--run` without `--config` falls back to the install default when the run has no `facts.json`; adding or removing a repository entry is refused too; a failing `intake --run` prints no `dir=`.
-
-## refs/snapshot.md (Task 10)
-
-Code read: `scripts/lib/snapshot.py` (`pull`, `write_pull`, `read_open_issues`, `read_pulls`, `live_open_count`, `read_board`, `read_blocked_by`, `board_rows`, `ongoing_rows`, `carryover_rows`, `pr_link`, `branch_matches`, `read_branches`, `closeout_note`), `scripts/iterplan.py` (`_pull`, `_carryover`, `_ongoing`, `_no_snapshot`, `_main`), `scripts/lib/state.py` (`ends_1`, `hold`, `refuse_if_stopped`), `scripts/lib/gh.py`, `scripts/lib/keys.py`, `scripts/lib/intake.py` (`pick_iteration`), `scripts/lib/tables.py`, `data/tsv-schemas.json`, `data/error-codes.json`.
-
-Verification rows owned: none (no row of table B or U names this ref). The task asked for an independent read and for the three codes the reader needs (`E-ITER-RUN-LOCKED`, `E-ITER-RUN-NOT-FOUND`, `E-ITER-OVERWRITE-REFUSED`); the ref already lists all three.
-
-Disagreements reported by read 1: 0 (one read; it listed six notes and counted none). The QA review of this task then found two of those notes to be disagreements that matter (the reader's own rule: a rule sentence that omits or widens an enforced condition), so they were fixed and a second independent read was run (its count is in the table below).
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| QA after read 1 | 7 | `snapshot.py:409-424` | a pull request's head branch counts when it holds the branch pattern with the number | the same rule as for remote branches: the number is followed by `-` or the end of the name | clause and example added |
-| QA after read 1 | 19 | `snapshot.py:171-192` | a board item whose field values spill onto a second page gives `E-ITER-GH-READ` | only an issue of a configured repository is checked; pull request items and items of other repositories are skipped first | sentence rewritten |
-
-Left after the last read (notes only): a blocker read that fails after three tries is recorded as `unknown` and does not stop the run; `E-ITER-RUN-NOT-FOUND` also arises from a missing run folder or `state.json` and from a missing `config.lock.json`; a key table or schema refusal in `pull` prints as `E-ITER-USAGE` with exit 1; `carryover` also gives `E-ITER-SNAPSHOT-COUNT` when `board.tsv` is missing.
-
-## refs/approve.md (Task 12)
-
-Code read: `scripts/iterplan.py` (`_live`, `_plan_writes`, `_brief`, `_ruling_approve`, `_approve`), `scripts/lib/live.py`, `scripts/lib/writeplan.py`, `scripts/lib/brief.py`, `scripts/lib/review.py` (`loop_state`, `blocking_rows`, `refuse_while_blocking`, `open_decision_rows`, `acceptance_problems`), `scripts/lib/qa.py` (`plan_stale`), `scripts/lib/rulings.py`, `scripts/lib/state.py` (`plan_inputs`, `ends_10`), `data/release-pieces.json`, `data/thresholds.json`, `data/error-codes.json`, `data/vocabulary.json`, `templates/build/approval-brief.md`.
-
-Verification rows owned: B2 (the `E-ITER-REVIEW-CAP` wait also counts an unreadable row, `review.py:23-28, 233-268`): held, fixed. B15 (the `E-ITER-LIVE-DRIFT` line carries the count and the first difference only; the full list is in the receipt and `live/<stamp>.json`, `iterplan.py:1770-1780`): held, fixed. IA-D40, the part for `approve.md:10` (links review rows also count at the cap): held, fixed (the `handoffs.md` part is in Task 13).
-
-Disagreements reported by read 1: 0 (one read; it found none that matters). The first edit pass (before read 1) made the changes of the rows above, as the rows of this table (the text line is the line of the ref before the fix):
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| before read 1 (B2) | 10 | `review.py:23-28, 233-268` | the cap wait needs an unresolved `safety`, `data-loss` or `missing-requirement` row | an unreadable row counts too (the strictest kind) | `unreadable` added |
-| before read 1 (B15) | 7 | `iterplan.py:1770-1780` | the message lists each difference | the printed line carries the count and the first one; the full list is in the receipt and `live/<stamp>.json` | sentence rewritten |
-| before read 1 (IA-D40) | 10 | `review.py:390-411` | the plan review rows | the links review rows count too, in any status but `resolved` | clause added |
-
-Fixes made after the QA review of this task (not an independent read): step 4 now says the first refusal is a stale live read or a stale write plan and lists the four causes of the second (`qa.py:62-81`).
-
-Fixes made from the notes part of read 1: the comparison of `apply-plan.tsv` with a fresh plan is stated after the review checks (it comes last in `brief`); a changed map also changes the plan code, so an old line gets `E-ITER-APPROVAL-STALE` first.
-
-Left after the last read (notes only): a story that is already approved, or whose approval cannot be read, is never counted or deferred by the trigger-label cap although it lacks the label (the next bullet says such a story gets no label row).
-
-## refs/handoffs.md, refs/publish.md and refs/refresh.md (Task 13)
-
-Code read: `scripts/iterplan.py` (`not_built`, `_loose`, `_main`, `_finish`, `_prepare_qa`, `_check_qa`, `_live`, `_status`, the `register` calls), `scripts/lib/state.py` (`hold`, `refuse_if_stopped`, `take_over`, `has_unbuilt_line`, `ends_8`, `ends_12`, `ends_13`, `plan_inputs`, `_files_under`, `_fenced_body`, `stale_waves`, `next_wave`), `scripts/lib/closeout.py` (`escalations`, `unbuilt_waves`, `outcome_of`, `values_for`, `close`, `published`), `scripts/lib/intake.py` (`record_stub`, `ensure_unbuilt_lines`), `scripts/lib/live.py` (`read`, `drift`, `previous_projection`), `scripts/lib/qa.py` (`unbuilt_message`), `scripts/lib/config.py`, `data/vocabulary.json`, `data/qa-reads.json`.
-
-Verification rows owned: IA-D40, the part for `handoffs.md:9` (any file already under `handoff/` joins the plan hash): held, fixed. No other row names these three refs.
-
-Disagreements reported by read 1: handoffs.md 1, publish.md 1, refresh.md 2; by read 2 (the three refs together): 0. Of the four of read 1, three held; one held in part (see the table). Text lines are the lines of the ref before the fix of that read.
-
-| ref and read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| handoffs, before read 1 (IA-D40) | 9 | `state.py:334-368` | the fenced bodies of its files join the hash when this wave is built | they join it now: any file under `handoff/` changes the plan code, and no verb makes one | sentence rewritten |
-| handoffs, 1 | 7 | `iterplan.py:1876-1879, 2013-2016, 390-400` | `prepare qa --target handoffs` and `check qa --target handoffs` "also" print the not-built line and exit 2 | only with a `--run` this session holds (no `--run`: `E-ITER-USAGE`; another session's run: `E-ITER-RUN-LOCKED`); they add a record line and a receipt and never the wave 8 line | clause added |
-| publish, 1 | 11 | `closeout.py:102-103, 250-261`, `iterplan.py:320-338` | wave 13 reports `partial` with the sentence `wave 12 is not built` | held in part: the reader's case (no `publish-prep` call, no record line) does not arise, because `intake` writes the line into every run; two sentences now say so, and that a stopped run reports `stopped` with no escalation | two clauses added (also in handoffs line 11) |
-| refresh, 1 | 8 | `live.py:250-263`, `iterplan.py:1772-1779` | `live` compares with the previous `live` read | an issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time and is reported on every `live` until `pull` runs again | sentence added |
-| refresh, 1 | 8 | `state.py:179-192, 687-705` | an unclosed run is resumed | a run an installed-file change stopped is not resumed, and another session's run needs `worker --take-over` first | clause added |
-
-Fixes made from the notes part of the reads: publish.md says `published` is null while there is no folder inside `publish/`.
-
-Left after the last read (notes only): `live` needs the plan files of waves 1 to 6, not the wave 7 map; `prepare qa --target refresh` and `check qa --target refresh` also need `--run` and the lock and add a record line and a receipt; `live` compares nine columns of `live/plan-facts.tsv`, which keeps the last row of a key that left the plan; a skill name in `publish_skill` starts with a letter, holds lower-case letters, digits and hyphens and is limited in length; a stopped run gets no appended wave line; `open_run` changes file modes under the run folder (a permission change, not content).
-
-## refs/return-contract.md (Task 14)
-
-Code read: `scripts/lib/closeout.py` (all), `scripts/lib/state.py` (lock functions, `next_wave`, `ends_*`), `scripts/lib/journal.py`, `scripts/lib/review.py` (`blocking_rows`, `loop_state`, `TARGETS`), `scripts/lib/readycheck.py` (the two section headings), `scripts/lib/intake.py` (the unbuilt lines), `scripts/iterplan.py` (`_status`, `_write_status`, `_main`, `emit`), `data/error-codes.json`, `data/vocabulary.json`, `templates/build/result.md`, `templates/build/status.md`.
-
-Verification rows owned: B1 (the escalation list names only the first unended wave and the unbuilt waves; the code also lists the approval wait, unresolved blocking review rows, each failed, interrupted, drifted or restricted write, each story the watcher would skip and the board counts when any is not clean, `closeout.py:222-257`): held, fixed. IA-D25 (the `board` count mapping: `drift` and `failed` both count as `mismatches`, `left-alone` and `intent` count nowhere): held, fixed. IA-D26 (the exit codes and fixed `next` texts of `status --stop`): held, fixed. M15 (the "wait codes print no block" sentence was pinned by no test): a phrase now pins it with its neighbours.
-
-Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.
-
-| read | text line | code | what the text said | what the code does | what changed |
-|---|---|---|---|---|---|
-| 1 | 8 | `closeout.py:478-490` | the record gets the ClickUp line when `clickup_skill` is not `none` and the skill is installed | `close` never reads the config field or looks for the skill: the line is written once, whenever the run lock exists | clause added |
-
-Fixes made from the notes part of read 1: none that changes a condition. Left after the last read (notes only): the result line of `status --stop` with no run carries only `outcome` and `stop`; `--final` on a run with no lock writes `result.md` and the report but no ClickUp line and no record flip; `check_lock` tests the stop recorded in the run's state, not one passed as `--stop`; `wave` counts only end checks, so a wave listed as stale can still count as ended; `next` is never null in this version unless a stop supplies it; the review rows are one escalation sentence naming every row.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
index 4da50cc38..2aa424442 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md
@@ -1,12 +1,12 @@
 # Wave 13: Close and return
 
-`status --run <run dir> --final` closes the run and prints the result block last, once. Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped, and it writes the status report as well as the result block. Only the `status` verb prints the block (for a stop, `status --stop`); a verb that stops prints just its `ITERPLAN` line. Without `--final`, `status --run <run dir>` writes a new status report from live reads and prints the same block. `status --stop <E-ITER code>` prints the block for a stop and exits 0 (leave `--run` out for a stop before any run, with `--stop` and without `--final`: the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`). With a run, the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`. The result line of `status` carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next`. A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block (exit 5; every code with exit 5 in the error table is such a wait), and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block (`status --stop` then exits 2).
+`status --run <run dir> --final` closes the run and prints the result block last, once. Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped, and it writes the status report as well as the result block. Only the `status` verb prints the block (for a stop, `status --stop`); a verb that stops prints just its `ITERPLAN` line. Without `--final`, `status --run <run dir>` writes a new status report from live reads and prints the same block. `status --stop <E-ITER code>` prints the block for a stop and exits 0 (leave `--run` out for a stop before any run, with `--stop` and without `--final`: the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`). With a run, the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`. The result line of `status` with a run carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next` (`status --stop` with no run carries only `outcome` and `stop`). A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block (exit 5; every code with exit 5 in the error table is such a wait), and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block (`status --stop` then exits 2).
 
 ## Close
 
-1. `--final` checks no wave and closes the run in whatever state it is. When no stop is recorded, the first wave that is stale or has not ended by its end check (wave 11: see `refs/apply.md`) is listed in `escalations` with the one next step (a first unended wave 8 or 12 is not listed; an unended wave 10 is listed as the approval wait), and each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own. Between them, in this order, come: each unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero. The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded.
+1. `--final` checks no wave and closes the run in whatever state it is. When no stop is recorded, the first wave that is stale or has not ended by its end check (wave 11: see `refs/apply.md`) is listed in `escalations` with the one next step (a first stale or unended wave 8 or 12 is not listed; a stale or unended wave 10 is listed as the approval wait), and each unbuilt wave that has its record line `wave <n> not built in this version` adds a sentence of its own. Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero. The outcome is `partial` when any entry is listed, and `stopped` when a stop is recorded.
 2. The ClickUp step: when the config field `clickup_skill` is not `none` and that skill is installed (the installed command file `~/.claude/commands/sc/<value>.md` first, the project `.claude/commands/sc/<value>.md` second), a later version calls it with the `Skill` tool. This version does not: the record gets the one line `ClickUp: not called (not built in this version)` (once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists). That changes no outcome and fails no gate.
-3. `result.md` is written from `templates/build/result.md`; then `record.md` gets `Status: complete` as its first line and the run lock is released; then `result.md` is written again and the status report is written. The lock is gone after this, and the verbs that work on the plan and `worker --take-over` need the run lock (`status` does not), so a run closed with `--final` cannot be resumed or taken over.
+3. `result.md` is written from `templates/build/result.md`; then, only when the run lock exists (a run with none was already closed: no flip and no ClickUp line), `record.md` gets `Status: complete` as its first line and the run lock is released; then `result.md` is written again and the status report is written. The lock is gone after this, and the verbs that work on the plan and `worker --take-over` need the run lock (`status` does not), so a run closed with `--final` cannot be resumed or taken over.
 
 ## The block
 
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 3e4f4ff6b..728d45262 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -736,6 +736,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "`yes` when the writer's account id is on a list read there",
         "a verb that opens a run takes the group and other permission bits off an older, wider folder",
         "(adding or removing a repository entry is refused too)",
+        "(leave `--run` out when the stop came before any run)",
+        "a name that does not resolve only makes a watched repository not watcher-ready",
+        "so the folder is closed to other local users and every file in it is private to the owner",
         "`intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded",
     ],
     "snapshot.md": [
@@ -945,6 +948,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "a story's target is the run's iteration, or the title of its `move` ruling",
         "A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list",
         "so a clean `ready-check` after a repeat run judges nothing for that story",
+        "The one row that can still be written again is the `approved` row whose earlier state was `already-correct`: it has no read-only branch, so when the Approved field has been cleared since, the guarded write runs and can approve the issue again",
         "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
         "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
         "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
@@ -961,9 +965,10 @@ REF_PHRASES: dict[str, list[str]] = {
         "`status --stop <E-ITER code>` prints the block for a stop and exits 0",
         "the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`",
         "the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`",
-        "The result line of `status` carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next`",
-        "an unended wave 10 is listed as the approval wait",
-        "each unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
+        "The result line of `status` with a run carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next` (`status --stop` with no run carries only `outcome` and `stop`)",
+        "only when the run lock exists (a run with none was already closed: no flip and no ClickUp line)",
+        "a stale or unended wave 10 is listed as the approval wait",
+        "Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
         "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
         "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
     ],
@@ -972,11 +977,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not)",
         "a run that an installed-file change stopped is not resumed, start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`",
         "An issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
+        "but only with a `--run` this session holds (without `--run` they give `E-ITER-USAGE`, exit 2; with a run another session holds, `E-ITER-RUN-LOCKED`, exit 4); they add a line to `record.md` and a receipt",
     ],
     "handoffs.md": [
         "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
         "its files are covered the same way, so the plan code then changes",
-        "The hash already covers the fenced body of every file under `handoff/` in this version, so a file put there by hand changes the plan code, and no verb of this version makes one",
+        "The hash already covers the fenced body of every file under `handoff/` in this version (the lines between a line holding `BUILT-START` and one holding `BUILT-END`; a file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path), so a file put there by hand changes the plan code, and no verb of this version makes one",
         "but only with a `--run` this session holds (without `--run` they give `E-ITER-USAGE`, exit 2; with a run another session holds, `E-ITER-RUN-LOCKED`, exit 4); they add a line to `record.md` and a receipt, and never the wave 8 line",
         "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
     ],

Earlier blocking findings of this start (empty on the first review): F1.1 ac=T14.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md:3 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:2519-2523 chk=n,y,n,n family=status-result-line fix=limit the result line sentence to a call with a run [covers="status --stop texts"]: status --stop with no run carries only outcome and stop
F1.2 ac=T14.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md:7 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:239-248 chk=n,y,n,n family=escalation-count fix=say the review rows make one sentence naming every row [covers="the escalation list"]: one entry for all review rows
F1.3 ac=T14.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md:9 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:480-482 chk=n,y,n,n family=close-lock-condition fix=say the flip and lock release happen only when the lock exists [covers="Close steps"]: step 3 stated the flip unconditionally
F1.4 ac=T14.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/return-contract.md:7 anchor=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:598-601 chk=n,y,n,n family=stale-wave-wording fix=write stale or unended [covers="the escalation list"]: wording
F1.5 ac=T14.AC4 at=tests/skills/test_iteration_plan_protocol.py:966 anchor=`Between them, in this order, come:` chk=n,n,n,n family=unpinned-order fix=pin the order prefix [covers="phrases"]: not pinned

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
