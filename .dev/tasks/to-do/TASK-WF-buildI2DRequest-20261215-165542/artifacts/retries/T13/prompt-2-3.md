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
index 27c79f998..8d1b2e74b 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md
@@ -4,10 +4,10 @@ Scaffolding: this wave is not built in this version. It is declared here so that
 
 What happens instead:
 
-- The verbs `build handoffs` and `check handoffs` print a not-built line and exit 2. They write nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it. `prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2.
+- The verbs `build handoffs` and `check handoffs` print a not-built line and exit 2. They write nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 8 not built in this version`, the verb appends it (a run that is missing, held by another session, without a lock or stopped is skipped with no error and no line). `prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2, but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt, and never the wave 8 line.
 - The wave ends when `record.md` holds the one line `wave 8 not built in this version`. The driver writes it when it takes in the run.
-- Plan files stay in the run folder (`PLAN.md` and `overview/`). An empty or missing `handoff/` folder adds nothing to the plan hash; when this wave is built, the fenced bodies of its files join the hash, so the plan code then changes.
+- Plan files stay in the run folder (`PLAN.md` and `overview/`). An empty or missing `handoff/` folder adds nothing to the plan hash. The hash already covers the fenced body of every file under `handoff/` in this version (the lines after a line holding `BUILT-START` up to the next line holding `BUILT-END`, or to the end of the file when none follows; a file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path), so a file put there by hand changes the plan code, and no verb of this version makes one; when this wave is built, its files are covered the same way, so the plan code then changes.
 - Until it is built, the approval brief names each story's launch route; for a manual story it says to claim it by hand.
-- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`.
+- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 8 is not built`, while the run is not stopped (a stopped run reports `stopped` and lists no escalation).
 
 Do not write owner files, feature files or story files by hand, and do not call the generators of a later version.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md
index 5688f167d..28c0fe9a0 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/publish.md
@@ -4,10 +4,10 @@ Scaffolding: this wave is not built in this version. It is declared here so that
 
 What happens instead:
 
-- The verb `publish-prep` prints a not-built line and exits 2. It writes nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 12 not built in this version`, the verb appends it.
-- The wave ends when `record.md` holds the one line `wave 12 not built in this version`.
-- The fourth wait (the publication hand-off) does not occur, and `published` in the result block is null while the run has no `publish/` sub-folder (nothing in this version creates one).
-- When this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names (the config loader gives it a default when the field is absent; `none` or a lower-case skill name is accepted), at the monitor level of `publish_monitor` (0 to 3, default 3), and only after the person answers that the session should publish. With `publish_skill` set to `none` it calls nothing. In this version nothing is called.
-- Wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 12 is not built`.
+- The verb `publish-prep` prints a not-built line and exits 2. It writes nothing, except that when `--run` names a run this session holds and `record.md` lacks the line `wave 12 not built in this version`, the verb appends it (a stopped run gets no line).
+- The wave ends when `record.md` holds the one line `wave 12 not built in this version`. `intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's, so the wave ends and wave 13 reports it without any call of `publish-prep`.
+- The fourth wait (the publication hand-off) does not occur, and `published` in the result block is null while the run has no `publish/` sub-folder, that is, no folder inside `publish/` (nothing in this version creates one).
+- When this wave is built, its publish step calls, with the `Skill` tool, only the skill that the config field `publish_skill` names (the config loader gives it a default when the field is absent; `none` or a lower-case skill name is accepted), at the monitor level of `publish_monitor` (0 to 3, default 3). What gates that call is not stated in this version: the approval line may end with `no-publish`, which the approval row records as `no_publish` (`yes`, else `no`), and nothing reads that value yet. With `publish_skill` set to `none` it calls nothing. In this version nothing is called.
+- Once `record.md` holds the wave 12 line, wave 13 reports `outcome: partial` with an escalation sentence that starts `wave 12 is not built`, while the run is not stopped (a stopped run reports `stopped` and lists no escalation).
 
 Do not open, push or publish anything from this skill in this version.
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
index 29dda3aeb..91902d202 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/refresh.md
@@ -5,8 +5,8 @@ Scaffolding: this wave is not built in this version. It is declared here so that
 What happens instead:
 
 - The command flag `--refresh` is answered by the session with a not-built message; the driver has no verb for it. The flags `pull --refresh` and `pairs --new` need `--run` (without it: `E-ITER-USAGE`, exit 2) and the run lock; they print a not-built line and exit 2. They change no plan file, but the driver adds one line to `record.md` and one receipt.
-- Wave R has no end check of its own and no record line. A run that has not been closed with `status --final` is resumed (`--resume <run-id>`): changed inputs make the waves they feed stale, and the waves run again from the first stale one. A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not). `live` compares GitHub now with the previous `live` read (with the wave 1 snapshot when there was none), needs the plan built and exits 1 on a difference.
-- A refresh review (target `refresh`) is not built: `prepare qa --target refresh` and `check qa --target refresh` print a not-built line and exit 2.
+- Wave R has no end check of its own and no wave line in `record.md` (the ordinary line a call adds is not one). A run that has not been closed with `status --final` is resumed (`--resume <run-id>`; a run that an installed-file change stopped is not resumed (every verb that holds the lock gives `E-ITER-OVERWRITE-REFUSED`, exit 4), start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`; the take-over also abandons every worker job still started and puts its stub back to the version the driver wrote, and a run with no lock cannot be taken over): changed inputs make the waves they feed stale, and every later wave that has a receipt is stale with the first one; the run resumes at the first stale or unfinished wave, whichever comes first. A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not, except that `status --final` is refused with `E-ITER-RUN-LOCKED` while another session holds the lock, unless the run is stopped). `live` compares GitHub now with its baseline `live/plan-facts.tsv` (the wave 1 snapshot when that file does not exist yet) and exits 1 on a difference. It needs the wave 1 `keys.tsv` (without it: `E-ITER-SNAPSHOT-COUNT`, exit 1, "run pull first") and the files of waves 2 to 6 (`manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`; not the work map of wave 7); without one of those it exits 1 with a message and no error code. The baseline holds the newest values after every call, also after one that exits 1, so a second `live` does not report the same difference again. An open issue of an in-scope repository that was opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again.
+- A refresh review (target `refresh`) is not built: `prepare qa --target refresh` and `check qa --target refresh` print a not-built line and exit 2, but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt.
 - Wave 13 does not report wave R.
 
 Do not rebuild a run by hand-copying files from an older snapshot.
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index a1ecdd7da..759bb770d 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -690,6 +690,7 @@ def check_copied_values(skill: Path) -> None:
 # fails with the ref name, so the phrase list cannot drift from the text either.
 REF_PHRASES: dict[str, list[str]] = {
     "intake.md": [
+        "(`--amend` without `--run`, or any other argument the parser refuses)",
         "The owner must be the configured organization",
         "(a repository with both is `E-ITER-CONFIG-INVALID`)",
         "A role that neither gives is resolved by an approver `branch-role` ruling",
@@ -697,7 +698,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "and every repository key other than `watched` cannot change in a run",
         "and a `--config` on the command line wins over it",
         "a branch role that no source gives is a wait, not a stop (see Waits and changes), and the run folder is made then",
-        "A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` naming the key path",
+        "A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` whose message states the rule broken (the printed message does not carry the key path)",
         "a value that is a leftover placeholder",
         "a `schema` that is not the supported one",
         "not exactly one person with the role `approver`, or an approver who is not active, or a `writer` who is not that approver",
@@ -722,13 +723,36 @@ REF_PHRASES: dict[str, list[str]] = {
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
+        "`yes` when the writer's account is a user and its id is on a list read there",
+        "a verb that opens a run takes the group and other permission bits off an older, wider folder",
+        "(adding or removing a repository entry is refused too)",
+        "(leave `--run` out when the stop came before any run)",
+        "a name that does not resolve only makes a watched repository not watcher-ready",
+        "so the folder is closed to other local users and every file in it is private to the owner",
+        "`intake --run <run dir>` (after a branch-role ruling, or with `--amend`) reads every live fact again and rewrites `facts.json`; the repository node ids must still equal the ones the run recorded",
     ],
     "snapshot.md": [
+        "except the blocked-by read, which is recorded as `unknown` and does not stop the run",
         "On a mismatch `pull` reads everything once more by itself",
         "`keys.tsv`, `issues.tsv`, `board.tsv`, `fields.tsv`, `parents.tsv`, `blocked-by.tsv` and `known.tsv`",
         "The newest comment that holds the closeout marker with the verdict `not_done`",
-        "a pull request of the snapshot closes or names it by exact number",
-        "`E-ITER-RUN-NOT-FOUND` (the run has no `facts.json`: run intake first)",
+        "a pull request of the snapshot, from the issue's own repository only, closes or names it by exact number",
+        "yes when a merged pull request of the issue's own repository closes or names the issue by number, or has a head branch that holds the repository's branch pattern with the number put in",
+        "`E-ITER-RUN-NOT-FOUND` (the `--run` folder is not a run, so check the path; or the run has no readable `config.lock.json` or no `facts.json`: run intake first)",
+        "the latest `pull` receipt that carries wave 1 is `ok` with the two counts equal (a `pull` that stopped with exit 3 or 4 carries no wave, so the end check does not see it)",
+        "followed by `-` or the end of the name (with the pattern `feature/{number}`, a head branch `feature/123-x` does not count for issue 12)",
+        "a board item that is an issue of a configured repository and whose field values spill onto a second page also gives this code, with exit 1; pull request items and items of other repositories are skipped before that check",
     ],
     "cards.md": [
         "needs the wave 1 snapshot",
@@ -829,16 +853,17 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -863,11 +888,12 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -891,6 +917,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
         "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
         "a row counts as unresolved in any status but `resolved`",
+        "It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no successful `plan-writes` receipt, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand)",
+        "After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4)",
+        "(a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first)",
         "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
         "a `move` to an iteration title (not to a person)",
         "`--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
@@ -913,13 +942,21 @@ REF_PHRASES: dict[str, list[str]] = {
         "at the planned value it is `already-correct` (no call); at any other value, the plan-time one included, it is `drift` and is not written",
         "`already-correct` while the Approved field still holds the configured option, `drift` when it does not",
         "A `trigger-label`, `pipeline` or `status` row of a story whose own `approved` row is `verified` is read again and never written",
-        "(the time of the label's event and GitHub's own clock, read from an events call, must both be known; the guard waits a few short tries for the next whole second, then refuses)",
+        "(the time of the label's event and GitHub's own clock, read from an events call, must both be known; before the guard runs, `apply` waits a few short tries for the next whole second, and the guard refuses if less than a second has passed)",
+        "stops it, unless an earlier run journaled that row settled)",
         "A refusal journals the `approved` row as `failed` with the first refusal named",
         "or because GitHub's refusal to a write names 403 or 404",
-        "A write that times out is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts)",
-        "Four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
-        "it also names the drifted rows and wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
+        "A write that times out (exit 124 or 125, or an error that names a timeout, a deadline, a connection reset, refused or closed, an unexpected end of file, an unknown host, an unreachable network or an i/o timeout) is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts)",
+        "Besides a required row that did not end well, a guard refusal and a failed read, four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
+        "its message also counts the drifted rows and it wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
         "a story's target is the run's iteration, or the title of its `move` ruling",
+        "A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list",
+        "so a clean `ready-check` after a repeat run judges nothing for that story",
+        "with the reason \"its approved row is already-correct, so this run did not approve it\" and is not checked",
+        "The one row that can still be written again is the `approved` row whose earlier state was `already-correct`: it has no read-only branch, so when the Approved field has been cleared since, the guarded write runs and can approve the issue again",
+        "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
+        "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
+        "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
@@ -928,18 +965,50 @@ REF_PHRASES: dict[str, list[str]] = {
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
+        "(a first stale or unended wave 8 or 12 is not listed;",
+        "(leave `--run` out for a stop before any run, with `--stop` and without `--final`:",
+        "Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
+        "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
+        "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
     ],
     "refresh.md": [
         "`pull --refresh` and `pairs --new` need `--run`",
-        "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not)",
+        "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not, except that `status --final` is refused with `E-ITER-RUN-LOCKED` while another session holds the lock, unless the run is stopped)",
+        "a run that an installed-file change stopped is not resumed (every verb that holds the lock gives `E-ITER-OVERWRITE-REFUSED`, exit 4), start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`; the take-over also abandons every worker job still started and puts its stub back to the version the driver wrote, and a run with no lock cannot be taken over",
+        "every later wave that has a receipt is stale with the first one; the run resumes at the first stale or unfinished wave, whichever comes first",
+        "`live` compares GitHub now with its baseline `live/plan-facts.tsv` (the wave 1 snapshot when that file does not exist yet) and exits 1 on a difference",
+        "(without it: `E-ITER-SNAPSHOT-COUNT`, exit 1, \"run pull first\")",
+        "(`manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`; not the work map of wave 7); without one of those it exits 1 with a message and no error code",
+        "The baseline holds the newest values after every call, also after one that exits 1, so a second `live` does not report the same difference again",
+        "Wave R has no end check of its own and no wave line in `record.md` (the ordinary line a call adds is not one)",
+        "An open issue of an in-scope repository that was opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
+        "but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt",
     ],
     "handoffs.md": [
         "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
-        "the fenced bodies of its files join the hash, so the plan code then changes",
+        "its files are covered the same way, so the plan code then changes",
+        "The hash already covers the fenced body of every file under `handoff/` in this version (the lines after a line holding `BUILT-START` up to the next line holding `BUILT-END`, or to the end of the file when none follows; a file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path), so a file put there by hand changes the plan code, and no verb of this version makes one",
+        "but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt, and never the wave 8 line",
+        "(a run that is missing, held by another session, without a lock or stopped is skipped with no error and no line)",
+        "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
     ],
     "publish.md": [
         "(0 to 3, default 3)",
         "`published` in the result block is null while the run has no `publish/` sub-folder",
+        "`intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's, so the wave ends and wave 13 reports it without any call of `publish-prep`",
+        "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
+        "that is, no folder inside `publish/`",
+        "the verb appends it (a stopped run gets no line)",
+        "Once `record.md` holds the wave 12 line, wave 13 reports `outcome: partial`",
+        "What gates that call is not stated in this version: the approval line may end with `no-publish`, which the approval row records as `no_publish` (`yes`, else `no`), and nothing reads that value yet",
     ],
     "dependencies.md": [
         "a `partial` line needs its scope and a `conditional` line needs its condition",
@@ -1039,6 +1108,70 @@ SKILL_PHRASES: list[str] = [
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
+    "the gh wrapper refuses a call (a repository the config does not name, a command or a write this skill does not use; inside an `apply` row it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`)",
+    "or a worker or `quiet` call is refused for its arguments (not a worker wave, a bad or reused id, no `--stub`, a missing stub or one written after the wave started or not starting with `Status: incomplete`, a reused prompt file name, a path outside the run folder, or a `quiet` path that is not an existing file)",
+    "the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`",
+    "a `branches` map sits beside an identity file, an identity file is malformed, or the run's saved copy of the team file (`config.lock.json`) no longer passes the rules when any verb after intake reads it",
+    "| `E-ITER-CONFIG-INVALID` | any |",
+    "a usage error: no verb or a first word that starts with a dash, an unknown verb",
+    "or, at the `Approved` write, the writer's person is not the approver (inside an `apply` row either is journaled `failed`",
+    "a read answer has no Date header (wave 11), or the field values of a board item spill onto a second page (`pull` and `live` then print this code with exit 1, `status` writes the failure into its report and exits 0, and a read inside an `apply` row is journaled `failed`)",
+    "or the board items read differ from the Project's own total (both after one re-pull)",
+    "a run file was changed, or a new file appeared, outside its one writer during a worker wave",
+    "(this last stop marks the run stopped, and a later verb that touches a stopped run gets this code too)",
+    "a stub was already replaced once, a worker call or an end check finds no start record for its wave",
+    "`check buckets` finds a cycle among the Dependencies edges of kind hard, partial, completion or planned-order (conditional and after-state edges are not followed)",
+    "| `E-ITER-REVIEW-CAP` | 4, 9, 10, 11 |",
+    "| `E-ITER-LIVE-DRIFT` | 10 |",
+    "`live` finds a value that differs from the previous live read (the snapshot on the first read), or an in-scope issue opened since the snapshot",
+    "`apply-plan.tsv` is missing or was edited by hand, a file the last `plan-writes` read has changed or a newer live read is not among them",
+    "`brief` builds plan rows that differ from the file",
+    "`ruling approve` is given a line with an old plan code",
+    "an action is left unsettled (its last state is `intent`), or the guard refused `approved`; it wins over `E-ITER-WRITE-DRIFT` when both hold",
+    "or the read-back shows a value that is neither the planned one nor the old one, and nothing failed or is unsettled",
+    "or that has an open blocker or a blocker list that could not be read",
+    "has no handler (`prepare place`, `build handoffs`, `check handoffs`, `publish-prep`, `prs`)",
+    "the not-built forms of built verbs (`pull --refresh`, `pairs --new`, and `--target handoffs` or `--target refresh` of `prepare qa` and `check qa`) print `run=` and `dir=` after it",
+    "that Python's `datetime.fromisoformat` reads (a trailing `Z` counts as UTC; a time with no offset passes this check)",
+    "so a change to any of them hides an earlier PASS and the last verdict reads as none",
+    "the newest `apply --approved` that recorded an approval (a later refused attempt does not count)",
+    "(that test applies only when a journal exists; with none, the approval must have dropped every row)",
+    "(the branch role wait first prints one explanation line for each unresolved role)",
+    "or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the approval first)",
+    "except a usage stop, a start as a worker and a wait",
+    "so two sessions that give no id share one lock",
+    "holds more issues than `link_slice_size` of `data/thresholds.json`",
+    "and a `live` read later than the approval (which `apply --approved` requires, with a current write plan)",
+    "no team file `branches` entry and no ruling",
+    "`carryover` finds the board read incomplete, or `ongoing` writes a row count that differs from the open in-scope issues",
+    "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field (a missing Status, Pipeline or Approved name only makes a repository not watcher-ready) | stop | 2 |",
+    "or ended at its cap with no open Decision row to accept; `ruling approve` also refuses when the approval line does not name every open Decision row of a plan review at its cap",
+    "a handoff needs a route and has none (no code raises it in this version)",
+    "a hand edit inside a fenced body (no code raises it in this version)",
+    "a published copy could not be read to verify hand edits (no code raises it in this version)",
+    "The files the driver builds whole (the plan record, overviews, `approval-brief.md`, `result.md`, the status reports, the apply files) carry no such line",
+    "the `gh` wrapper (reads, and the closed list of writes that `apply` and the `Approved` guard make)",
+    "a key or table refusal prints this code too, with exit 1",
+    "a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none",
+    "a stub a worker started would be overwritten without `--rebuild`",
+    "(also in `prepare qa --target plan`, wave 9)",
+    "the plan review has not run, has not passed, or went stale after a PASS",
+    "names an `accept-findings` token that is not an open Decision row at its cap",
+    "or `approval-brief.md` is missing or was built for another plan code",
+    "`superclaude --version` does not run",
+    "the run has no lock, or a new run folder name already exists",
 ]
 
 

--- untracked file .dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md (new since the start snapshot; the section of this task, in full) ---
## refs/handoffs.md (Task 13)

Code read: `scripts/iterplan.py` (`not_built`, `_loose`, `_main`, `_finish`, `_prepare_qa`, `_check_qa`, the `register` calls), `scripts/lib/state.py` (`hold`, `refuse_if_stopped`, `has_unbuilt_line`, `ends_8`, `plan_inputs`, `_files_under`, `_fenced_body`, `next_wave`), `scripts/lib/closeout.py` (`escalations`, `unbuilt_waves`, `outcome_of`, `close`), `scripts/lib/intake.py` (`record_stub`, `ensure_unbuilt_lines`), `scripts/lib/qa.py` (`unbuilt_message`), `scripts/lib/brief.py` (the launch route lines), `data/vocabulary.json`, `data/qa-reads.json`.

Verification rows owned: IA-D40, the part for `handoffs.md:9` (any file already under `handoff/` joins the plan hash): held, fixed.

Disagreements reported by read 1: 1, by read 2: 0 (the one read of the earlier session that covered the three refs together, so it was not a per-ref read), by read 3: 2 (a new agent that read this file alone). Three reads, the cap. All 3 held. Text lines are the lines of the ref before the fix of that read.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| before read 1 (IA-D40) | 9 | `state.py:334-368` | the fenced bodies of its files join the hash when this wave is built | they join it now: any file under `handoff/` changes the plan code, and no verb makes one | sentence rewritten |
| 1 | 7 | `iterplan.py:1876-1879, 2013-2016, 390-400` | `prepare qa --target handoffs` and `check qa --target handoffs` "also" print the not-built line and exit 2 | only with a `--run` this session holds (no `--run`: `E-ITER-USAGE`; another session's run: `E-ITER-RUN-LOCKED`); they add a record line and a receipt and never the wave 8 line | clause added |
| 3 | 7 | `state.py:179-192, 716-723`, `iterplan.py:330-336, 399` | a run "this session holds" gets the line or the not-built line | a stopped run is refused too: `build handoffs` and `check handoffs` skip it with no line; `prepare qa` and `check qa` give the code of the stop with exit 4 and no not-built line, record line or receipt | clause added |
| 3 | 7 | `state.py:109-112, 181-185`, `iterplan.py:388, 1855-1859` | the refusals of `prepare qa` and `check qa` are no `--run` and another session's run | also a `--run` that is not a run (`E-ITER-RUN-NOT-FOUND`, exit 2), a run with no lock (`E-ITER-RUN-LOCKED`, exit 4) and no `--target` (`E-ITER-USAGE`) | list widened |

Fixes made after the QA review of this task (a model review that is not one of the independent reads; no independent read followed them): the fence rule of line 9 now says the hashed lines run from after a `BUILT-START` line to the next `BUILT-END` line or to the end of the file when none follows (`state.py:238-247`); the one combined ledger section for the three refs was split into three, as the task asks.

Left after the last read (notes only): `build handoffs` and `check handoffs` change permission bits under the run folder (`open_run` calls `tighten`) although the text says they write nothing; the plan files named on line 9 do not list `plan/map.json`; a `.tmp-` name is tested on the file's own name only; whether every story always has an `apply-plan.tsv` row, which the launch route list depends on, was not traced.

## refs/publish.md (Task 13)

Code read: `scripts/iterplan.py` (`not_built`, `_main`, `_finish`, `_status`, the `register` calls), `scripts/lib/state.py` (`hold`, `refuse_if_stopped`, `has_unbuilt_line`, `ends_12`, `ends_13`, `plan_inputs`, `next_wave`), `scripts/lib/closeout.py` (`escalations`, `unbuilt_waves`, `outcome_of`, `values_for`, `close`, `published`), `scripts/lib/intake.py` (`record_stub`, `ensure_unbuilt_lines`), `scripts/lib/config.py` (`publish_skill`, `publish_monitor`), `scripts/lib/brief.py` (the `no-publish` word), `data/vocabulary.json`.

Verification rows owned: none (no row of table B or U names this ref).

Disagreements reported by read 1: 1, by read 2: 0 (the combined read of the three refs), by read 3: 3 (a new agent that read this file alone). Three reads, the cap. All 4 held (the one of read 1 held in part). Text lines are the lines of the ref before the fix of that read.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 11 | `closeout.py:102-103, 250-261`, `iterplan.py:320-338` | wave 13 reports `partial` with the sentence `wave 12 is not built` | held in part: the reader's case (no `publish-prep` call, no record line) does not arise, because `intake` writes the line into every run; two sentences now say so, and that a stopped run reports `stopped` with no escalation | two clauses added |
| 3 | 7 | `iterplan.py:332-335`, `state.py:179-192` | `publish-prep` appends the line to a run this session holds | a stopped run is refused and no line is added | clause added |
| 3 | 11 | `closeout.py:227, 250-261`, `state.py:596-604` | wave 13 reports `partial` with `wave 12 is not built` while the run is not stopped | only once `record.md` holds the wave 12 line; without it no escalation is listed and a run with nothing else pending reports `complete` | sentence begins "Once `record.md` holds the wave 12 line" |
| 3 | 10 | `brief.py:478, 496-497`, `iterplan.py:2336` | the publish step runs only after the person answers that the session should publish | the approval line may end with `no-publish`, recorded as `no_publish` (`yes`, else `no`); nothing reads it in this version; no answer step is in the code | sentence replaced by what the code shows and "not stated in this version" |

Left after the last read (notes only): `publish-prep` changes permission bits under the run folder; `intake --run` adds the line only for the session that holds the lock and after the live reads pass, and also adds the wave 8 line; a skill name starts with a lower-case letter and holds lower-case letters, digits and hyphens, with a length limit, and its default is `pr-submit`; nothing in the code counts waits, so "the fourth wait" cannot be checked. A run whose `record.md` lacks the wave 12 line can report `complete` while wave 12 never ended; this is listed as an open question for the design owner in the result file.

## refs/refresh.md (Task 13)

Code read: `scripts/iterplan.py` (`not_built`, `_main`, `_finish`, `_prepare_qa`, `_check_qa`, `_live`, `_status`, the `pull` verb with `--refresh`, the `pairs` verb with `--new`, `worker --take-over`, the `register` calls), `scripts/lib/state.py` (`hold`, `refuse_if_stopped`, `take_over`, `open_run`, `has_unbuilt_line`, `next_wave`, `stale_waves`, `ends_1`), `scripts/lib/live.py` (`read`, `drift`, `previous_projection`, `missing_plan_files`), `scripts/lib/snapshot.py` (the keys `pull` writes), `scripts/lib/workers.py` (`take_over`), `scripts/lib/qa.py`, `data/vocabulary.json`.

Verification rows owned: none (no row of table B or U names this ref).

Disagreements reported by read 1: 2, by read 2: 0 (the combined read of the three refs), by read 3: 4 (a new agent that read this file alone). Three reads, the cap. All 6 held. Text lines are the lines of the ref before the fix of that read.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 8 | `live.py:250-263`, `iterplan.py:1772-1779` | `live` compares with the previous `live` read | an issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time and is reported on every `live` until `pull` runs again | sentence added |
| 1 | 8 | `state.py:179-192, 687-705` | an unclosed run is resumed | a run an installed-file change stopped is not resumed, and another session's run needs `worker --take-over` first | clause added |
| 3 | 8 | `state.py:578-604` | changed inputs make the waves they feed stale and the run resumes from the first stale one | every later wave that has a receipt is stale with the first one, and the run resumes at the first stale or unfinished wave | sentence rewritten |
| 3 | 8 | `iterplan.py:1730-1742`, `live.py:149-158` | `live` needs "the plan built" | it needs the wave 1 `keys.tsv` and the files of waves 2 to 6, not the map; without them it exits 1 with a message and no error code | sentence rewritten |
| 3 | 8 | `live.py:383-399`, `iterplan.py:1758-1779` | `live` compares with the previous `live` read | the baseline is `live/plan-facts.tsv`, rewritten on every call also when it exits 1, so a second `live` does not report the same difference again | sentence rewritten |
| 3 | 8 | `iterplan.py:839-847`, `workers.py:599-616` | a run another session holds needs `worker --take-over` first | the take-over also abandons every job still started and puts its stubs back; a run with no lock cannot be taken over | clause added |

Fixes made after the reads, from the notes part of read 3: the installed-file stop names its code and exit; `status --final` is refused while another session holds the lock; the refusals of `prepare qa` and `check qa` match the list of `handoffs.md`. No independent read followed them.

Fixes made after the QA re-reviews (not independent reads; no independent read followed them): the stop of `status --final` is not raised for a stopped run; a missing wave 1 `keys.tsv` is `E-ITER-SNAPSHOT-COUNT` (exit 1, "run pull first") and only a missing file of waves 2 to 6 gives exit 1 with no code; the baseline of `live` "holds the newest values" (it is written only when its bytes change).

Left after the last read (notes only): the stop is set only when a worker verb sees a changed hash, not when the file changes, and the code's own advice is to reinstall the skill first; the flag `--refresh` is answered by the session, which the driver files cannot show (`SKILL.md` has the form).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F3.1 ac=T13.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:1731-1732 anchor=iterplan.py:656-665 chk=n,y,n,n family=live-missing-files fix=say a missing keys.tsv gives E-ITER-SNAPSHOT-COUNT
F3.2 ac=T13.AC1 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py:466-470 anchor=closeout.py:469 chk=n,y,n,n family=final-lock-stopped fix=add unless the run is stopped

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
