5b15e426e00457b66e596cfddd723e961a7b58e5
Review one task for spec compliance.

Task brief: ## Task 13: Read `S/refs/publish.md`, `S/refs/handoffs.md` and `S/refs/refresh.md` against `iterplan.py` and `state.py` and fix every disagreement

Depends on: Task 12

Edit the three refs. Code to read: the not-built verbs and `_main` in `S/scripts/iterplan.py`, `S/scripts/lib/state.py`, and for `handoffs.md` the plan hash code that reads the handoff folder. Row this task owns: IA-D40 (`handoffs.md:9`: any file already under `handoff/` joins the plan hash). Run one independent read per ref of the Constraints, fix, repeat, three reads at most per ref. Add phrases with paired negatives to `REF_PHRASES` under each ref's key for each condition added. Append one ledger section per ref. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/handoffs.md` states which files under `handoff/` join the plan hash; each of the three refs matches the code of the verb or state it names.
- The ledger has one section each for `publish.md`, `handoffs.md` and `refresh.md` recording each independent read's disagreement count and the changes; the last read of each reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T13.AC1; T13.AC2; T13.AC3; T13.AC4
T13.AC1: `S/refs/handoffs.md` states which files under `handoff/` join the plan hash; each of the three refs matches the code of the verb or state it names.
T13.AC2: The ledger has one section each for `publish.md`, `handoffs.md` and `refresh.md` recording each independent read's disagreement count and the changes; the last read of each reported none that matters, or the section says what is left.
T13.AC3: Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
T13.AC4: No `.py` file outside `tests/` changed.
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
Start sha: 5b15e426e00457b66e596cfddd723e961a7b58e5
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md
index 27c79f998..40a829416 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md
@@ -4,10 +4,10 @@ Scaffolding: this wave is not built in this version. It is declared here so that
 
 What happens instead:
 
-- The verbs `build handoffs` and `check handoffs` print a not-built line and exit 2. They write nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it. `prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2.
+- The verbs `build handoffs` and `check handoffs` print a not-built line and exit 2. They write nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it. `prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2, but only with a `--run` this session holds (without `--run` they give `E-ITER-USAGE`, exit 2; with a run another session holds, `E-ITER-RUN-LOCKED`, exit 4); they add a line to `record.md` and a receipt, and never the wave 8 line.
 - The wave ends when `record.md` holds the one line `wave 8 not built in this version`. The driver writes it when it takes in the run.
-- Plan files stay in the run folder (`PLAN.md` and `overview/`). An empty or missing `handoff/` folder adds nothing to the plan hash; when this wave is built, the fenced bodies of its files join the hash, so the plan code then changes.
+- Plan files stay in the run folder (`PLAN.md` and `overview/`). An empty or missing `handoff/` folder adds nothing to the plan hash. The hash already covers the fenced body of every file under `handoff/` in this version, so a file put there by hand changes the plan code, and no verb of this version makes one; when this wave is built, its files are covered the same way, so the plan code then changes.
 - Until it is built, the approval brief names each story's launch route; for a manual story it says to claim it by hand.
-- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`.
+- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`, while the run is not stopped (a stopped run reports `stopped` and lists no escalation).
 
 Do not write owner files, feature files or story files by hand, and do not call the generators of a later version.

diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md
index 5688f167d..9e1b404e9 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md
@@ -5,9 +5,9 @@ Scaffolding: this wave is not built in this version. It is declared here so that
 What happens instead:
 
 - The verb `publish-prep` prints a not-built line and exits 2. It writes nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 12 not built in this version`, the verb appends it.
-- The wave ends when `record.md` holds the one line `wave 12 not built in this version`.
-- The fourth wait (the publication hand-off) does not occur, and `published` in the result block is null while the run has no `publish/` sub-folder (nothing in this version creates one).
+- The wave ends when `record.md` holds the one line `wave 12 not built in this version`. `intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's, so the wave ends and wave 13 reports it without any call of `publish-prep`.
+- The fourth wait (the publication hand-off) does not occur, and `published` in the result block is null while the run has no `publish/` sub-folder, that is, no folder inside `publish/` (nothing in this version creates one).
 - When this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names (the config loader gives it a default when the field is absent; `none` or a lower-case skill name is accepted), at the monitor level of `publish_monitor` (0 to 3, default 3), and only after the person answers that the session should publish. With `publish_skill` set to `none` it calls nothing. In this version nothing is called.
-- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 12 is not built`.
+- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 12 is not built`, while the run is not stopped (a stopped run reports `stopped` and lists no escalation).
 
 Do not open, push or publish anything from this skill in this version.

diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
index 29dda3aeb..7b01c52a1 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
@@ -5,7 +5,7 @@ Scaffolding: this wave is not built in this version. It is declared here so that
 What happens instead:
 
 - The command flag `--refresh` is answered by the session with a not-built message; the driver has no verb for it. The flags `pull --refresh` and `pairs --new` need `--run` (without it: `E-ITER-USAGE`, exit 2) and the run lock; they print a not-built line and exit 2. They change no plan file, but the driver adds one line to `record.md` and one receipt.
-- Wave R has no end check of its own and no record line. A run that has not been closed with `status --final` is resumed (`--resume <run-id>`): changed inputs make the waves they feed stale, and the waves run again from the first stale one. A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not). `live` compares GitHub now with the previous `live` read (with the wave 1 snapshot when there was none), needs the plan built and exits 1 on a difference.
+- Wave R has no end check of its own and no record line. A run that has not been closed with `status --final` is resumed (`--resume <run-id>`; a run that an installed-file change stopped is not resumed, start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`): changed inputs make the waves they feed stale, and the waves run again from the first stale one. A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not). `live` compares GitHub now with the previous `live` read (with the wave 1 snapshot when there was none), needs the plan built and exits 1 on a difference. An issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again.
 - A refresh review (target `refresh`) is not built: `prepare qa --target refresh` and `check qa --target refresh` print a not-built line and exit 2.
 - Wave 13 does not report wave R.
 

diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index a1ecdd7da..3e4f4ff6b 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -722,13 +722,31 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -829,16 +847,17 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -863,11 +882,12 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -891,6 +911,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
         "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
         "a row counts as unresolved in any status but `resolved`",
+        "It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no successful `plan-writes` receipt, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand)",
+        "After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4)",
+        "(a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first)",
         "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
         "a `move` to an iteration title (not to a person)",
         "`--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
@@ -920,6 +943,11 @@ REF_PHRASES: dict[str, list[str]] = {
         "Four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
         "it also names the drifted rows and wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
         "a story's target is the run's iteration, or the title of its `move` ruling",
+        "A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list",
+        "so a clean `ready-check` after a repeat run judges nothing for that story",
+        "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
+        "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
+        "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
@@ -928,18 +956,36 @@ REF_PHRASES: dict[str, list[str]] = {
         "so a run closed with `--final` cannot be resumed or taken over",
         "or null until `plan/map.json` exists",
         "`stop` holds the code and `escalations` is empty",
+        "A stop that is a wait (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) prints one `DECISION NEEDED:` line and no block (exit 5; every code with exit 5 in the error table is such a wait)",
+        "and a usage stop (`E-ITER-USAGE`) and `E-ITER-NOT-A-PERSON-SESSION` print no block (`status --stop` then exits 2)",
+        "`status --stop <E-ITER code>` prints the block for a stop and exits 0",
+        "the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`",
+        "the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`",
+        "The result line of `status` carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next`",
+        "an unended wave 10 is listed as the approval wait",
+        "each unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
+        "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
+        "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
     ],
     "refresh.md": [
         "`pull --refresh` and `pairs --new` need `--run`",
         "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not)",
+        "a run that an installed-file change stopped is not resumed, start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`",
+        "An issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
     ],
     "handoffs.md": [
         "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
-        "the fenced bodies of its files join the hash, so the plan code then changes",
+        "its files are covered the same way, so the plan code then changes",
+        "The hash already covers the fenced body of every file under `handoff/` in this version, so a file put there by hand changes the plan code, and no verb of this version makes one",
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
@@ -1039,6 +1085,29 @@ SKILL_PHRASES: list[str] = [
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
index 930cc5225..5c123b1a0 100644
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
 
@@ -225,6 +229,91 @@ Disagreements reported by read 1: 3, by read 2: 0 (two reads; the last found non
 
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
+Left after the last read (notes only): a non-user writer account gives approver rule `no` before any list is read, even when its id is on a list; the writer's own access comes from the repository's `push` flag and a failed access read of another person is recorded as `unknown` and not as a difference; the milestones and the organization issue fields are also read (a failure is `E-ITER-GH-READ`); a failed read of the approver directory listing stops with `E-ITER-GH-READ` and is not `unknown`; an empty `branches` object beside an identity file is accepted; `E-ITER-RUN-LOCKED` also arises from another session's lock; `--run` without `--config` falls back to the install default when the run has no `facts.json`; adding or removing a repository entry is refused too; a failing `intake --run` prints no `dir=`.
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
+Fixes made from the notes part of read 1: none that changes a condition. Left after the last read (notes only): the result line of `status --stop` with no run carries only `outcome` and `stop`; `--final` on a run with no lock writes `result.md` and the report but no ClickUp line and no record flip; `check_lock` tests the stop recorded in the run's state, not one passed as `--stop`; `wave` counts only end checks, so a wave listed as stale can still count as ended; `next` is never null in this version unless a stop supplies it; the review rows are one escalation sentence naming every row.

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
