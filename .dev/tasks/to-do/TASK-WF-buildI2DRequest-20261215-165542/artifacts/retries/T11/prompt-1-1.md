d0e182cb9ab61c78992615972e4ba223c42d5723
Review one task for spec compliance.

Task brief: ## Task 11: Read `S/refs/apply.md` against `apply.py`, `journal.py` and `readycheck.py` and fix every disagreement

Depends on: Task 10

Edit `S/refs/apply.md`. Code to read: `S/scripts/lib/apply.py`, `journal.py`, `readycheck.py`, `writeplan.py`. Rows this task owns: B3 (`apply.md:18`, the rule on `approved`: a row an earlier run verified is read again, `already-correct` if still approved and `drift` if not, and a settled row is never written again, `apply.py:477-488, 449-458, 434-448`), B13 (`apply.md:9`: the Status is also written over `Backlog` and "two rulings are the only exceptions" is repeated after the `Backlog` case; `writeplan.py:405-410`, `apply.py:208-216`), IA-D33 to IA-D35 (`apply.md:10, 18, 24, 28-29`: `approved` needs the label's event time and GitHub's clock; a 403 or 404 on a write reads as `restricted`; a timed-out write is re-read and never repeated; the four failed-before-call cases; the target iteration; `E-ITER-WRITE-FAILED` wins over `E-ITER-WRITE-DRIFT`). Run the independent read of the Constraints on `S/refs/apply.md`, fix, repeat. Add phrases with paired negatives to `REF_PHRASES` under the `apply.md` key. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- `S/refs/apply.md` states the repeat-run read of a verified row, the Status over `Backlog` exception with one exception list, and the `approved`, `restricted`, timed-out write, failed-before-call and error precedence rules as `apply.py` implements them.
- The ledger section for `apply.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
- No `.py` file outside `tests/` changed.

AC ids: T11.AC1; T11.AC2; T11.AC3; T11.AC4
T11.AC1: `S/refs/apply.md` states the repeat-run read of a verified row, the Status over `Backlog` exception with one exception list, and the `approved`, `restricted`, timed-out write, failed-before-call and error precedence rules as `apply.py` implements them.
T11.AC2: The ledger section for `apply.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
T11.AC3: Each added condition has a `REF_PHRASES` phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py -q` passes.
T11.AC4: No `.py` file outside `tests/` changed.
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
Start sha: d0e182cb9ab61c78992615972e4ba223c42d5723
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
index 18c4ca855..28b378ae0 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
@@ -6,9 +6,10 @@ Built. `apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads
 
 - Only `apply --approved <approval id>` writes to GitHub, only rows of `apply-plan.tsv`, and only the eight kinds this build runs: `board-add`, `iteration`, `assignee-remove`, `assignee-add`, `trigger-label`, `pipeline`, `status`, `approved`. A plan with a blocked-by kind is refused (`E-ITER-KIND-NOT-APPROVED`).
 - `apply` does not run `live` itself. The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses with `E-ITER-LIVE-STALE` unless the newest live read is later than the approval and the write plan is current. Each row is read again just before its write, so an issue that closed or changed since is `skipped-closed` or `drift`. A repeat of `apply --approved` needs no new `live`.
-- A row is never written over a value that is already set. A write row is written only when the issue still holds the value seen when the plan was made (empty; for the Status, empty or `Backlog`; for an `assignee-remove` row, the login to remove); any other value that is not the planned one is `drift`. Two rulings are the only exceptions to "not set": a `move` ruling (its `iteration` row) and an `assignee-remove` ruling (one login).
-- `approved` is written only by the guarded function, only from the writer's account, last for its story, and only when every earlier row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing (a row that was not run, including one the approval dropped, stops it). The guard also refuses unless the writer's person is the approver; the approval is current and does not drop `approved`; at least one whole second has passed since the trigger label was added; the issue is not already approved and its approval can be read; the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker or open hard prerequisite and the blocker read worked; and the assignees are exactly the owner.
-- Text from GitHub reaches the apply log, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`. The machine columns of the journal (the observed and desired values) keep their real text and hold no tab or line break.
+- A row is never written over a value that is already set. A write row is written only when the issue still holds the value seen when the plan was made (empty; for the Status, empty or `Backlog`; for an `assignee-remove` row, the login to remove); any other value that is not the planned one is `drift`. Apart from the Status `Backlog` above, two rulings are the only exceptions to "not set": a `move` ruling (its `iteration` row) and an `assignee-remove` ruling (one login).
+- A row an earlier run settled is never written again. A row an earlier run journaled `verified` or `already-correct` is read again: at the planned value it is `already-correct` (no call); at any other value, the plan-time one included, it is `drift` and is not written ("an earlier run settled this row and the value has changed since"). The `approved` row an earlier run verified is read again the same way: `already-correct` while the Approved field still holds the configured option, `drift` when it does not. A `trigger-label`, `pipeline` or `status` row of a story whose own `approved` row is `verified` is read again and never written: a value other than the planned one is `drift`. This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end. The one row that can still be written again is the `approved` row whose earlier state was `already-correct`: it has no read-only branch, so when the Approved field has been cleared since, the guarded write runs and can approve the issue again.
+- `approved` is written only by the guarded function, only from the writer's account, last for its story, and only when every earlier row of the story is `verified`, `already-correct` or a left-alone row that blocks nothing (a row that was not run, including one the approval dropped, stops it). The guard also refuses unless the writer's person is the approver; the approval is current and does not drop `approved`; at least one whole second has passed since the trigger label was added (the time of the label's event and GitHub's own clock, read from an events call, must both be known; the guard waits a few short tries for the next whole second, then refuses); the issue is not already approved and its approval can be read (an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs); the repository's approver rule is `yes` and the owner is not the writer; the `approved` kind is on; the issue has no open blocker or open hard prerequisite and the blocker read worked; and the assignees are exactly the owner. A refusal journals the `approved` row as `failed` with the first refusal named.
+- Text from GitHub reaches the apply log, the `detail` column of the journal, `restricted-writes.md` and `ready-check.md` only through `render.untrusted_title`. The machine columns of the journal (the observed and desired values) keep their text with each run of whitespace folded to one space, so they hold no tab or line break.
 
 ## Order
 
@@ -16,17 +17,17 @@ Built. `apply` writes the approved rows of `apply-plan.tsv` to GitHub and reads
 2. `apply` with no flag is the dry run: it reads every row's value, writes `apply-dry.md` and writes nothing to GitHub or the journal.
 3. `apply --approved <id>` checks, in order: the approval row exists (`E-ITER-NOT-APPROVED`) and holds the current plan hash (`E-ITER-APPROVAL-STALE`), the live read, no unresolved blocking review row (`E-ITER-REVIEW-CAP`, exit 5), the account is the writer (`E-ITER-WRITER`), the plan holds no blocked-by kind (`E-ITER-KIND-NOT-APPROVED`), and the Project is the one intake recorded (`E-ITER-REPO-REFUSED`). A refusal writes nothing.
 4. Rows the approval line dropped (`without <kind>`) or the config switched off are listed and not run. Each other row runs in plan order: read the value, journal `intent`, make one write, read it back, journal the result. A row whose required row ended `restricted` or `skipped-closed` gets that same state; a row whose required row ended `failed` or `drift`, or never ran (a kind dropped by `without`, for one), is not written and is journaled `failed`, so dropping a kind that other rows require fails those rows and `apply` exits 1 when a row ends `failed`. Two checks come before this one: a closed issue gives `skipped-closed`, and an issue approved since planning gives `drift` for a watcher piece and for the `approved` row.
-5. `ready-check` reads only: it lists each approved story the watcher would skip and the stories left to a person, in `ready-check.md`.
+5. `ready-check` reads only: it lists each approved story the watcher would skip and the stories left to a person, in `ready-check.md`. A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list with the reason "its approved row is already-correct, so this run did not approve it" and is not checked, so a clean `ready-check` after a repeat run judges nothing for that story.
 6. Wave 11 counts as ended only after a clean `apply`, a clean `ready-check` whose file is newer than the journal and an unchanged plan. `status --final` does not require it: it closes the run and reports anything unfinished as an escalation with outcome `partial`.
 
 ## Journal states
 
-`apply-journal.tsv` is append only and written by one module. Each row ends in one state: `verified` (read back as planned), `already-correct` (the re-read row found the planned value, no call), `left-alone` (set to another value; never written), `drift` (a third value, or a value that changed since planning), `restricted` (the writer lacks the permission; its dependent rows are `restricted` too), `skipped-closed` (the issue is closed; so are its later rows), `failed`. A last row of `intent` is an interrupted write: the next run reads the value: the planned value settles it as `verified`, a third value as `drift`, and the plan-time value leaves it open to be attempted again in its place, since the first call did not land.
+`apply-journal.tsv` is append only and written by one module. Each row ends in one state: `verified` (read back as planned), `already-correct` (the re-read row found the planned value, no call), `left-alone` (set to another value; never written), `drift` (a third value, or a value that changed since planning), `restricted` (the writer lacks the permission, because the plan marked the writer as lacking it or because GitHub's refusal to a write names 403 or 404; its dependent rows are `restricted` too), `skipped-closed` (the issue is closed; so are its later rows), `failed`. A write that times out is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts). Four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project. A last row of `intent` is an interrupted write: the next run reads the value: the planned value settles it as `verified`, a third value as `drift`, and the plan-time value leaves it open to be attempted again in its place, since the first call did not land.
 
 ## Counts and exit codes
 
-- The read-back count rule runs per target iteration: the stories whose board Iteration equals their target must be the planned stories minus those with a `skipped-closed` row, a `restricted` or `left-alone` iteration row, or no iteration row, or an `iteration` kind that the approval dropped or the config switched off. Each subtraction is listed in `apply-log.md`.
-- Exit 0: every row ended well and the counts add up (closed and restricted rows are escalations, not failures). Exit 1: `E-ITER-WRITE-FAILED` (a failed or unsettled row, or the count rule) or `E-ITER-WRITE-DRIFT`. `ready-check` exits 1 with `E-ITER-WATCH-NOT-READY` for a story this run approved that the watcher would skip.
+- The read-back count rule runs per target iteration (a story's target is the run's iteration, or the title of its `move` ruling): the stories whose board Iteration equals their target must be the planned stories minus those with a `skipped-closed` row, a `restricted` or `left-alone` iteration row, or no iteration row, or an `iteration` kind that the approval dropped or the config switched off. Each subtraction is listed in `apply-log.md`.
+- Exit 0: every row ended well and the counts add up (closed and restricted rows are escalations, not failures). Exit 1: `E-ITER-WRITE-FAILED` (a failed or unsettled row, or the count rule; it also names the drifted rows and wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed). `ready-check` exits 1 with `E-ITER-WATCH-NOT-READY` for a story this run approved that the watcher would skip.
 - `restricted-writes.md` lists each restricted row with the permission it needs, the refusal seen and who can make the write; `apply` writes it on every approved run.
 
 ## Not built

diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 7750eb805..728d45262 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -707,7 +707,10 @@ REF_PHRASES: dict[str, list[str]] = {
         "a `handoff.folder` without `{iteration}`",
         "a link write switched on (not allowed before a later increment)",
         "a `config_path` that is not absolute or `~/`, and a pointer that names another pointer",
-        "(`E-ITER-GH-AUTH`, exit 4) and that its account is the configured writer, compared without regard to case (`E-ITER-WRITER`, exit 4)",
+        "Check that `gh auth status` succeeds (`E-ITER-GH-AUTH`, exit 4, which also covers `gh` missing or timing out; no token scope is checked here, so a missing scope shows up later as an unreadable repository or a failed read) and that its account is the configured writer, compared without regard to case (`E-ITER-WRITER`, exit 4)",
+        "naming each repository and role that is open (after one explanatory line for each)",
+        "Each repository is checked in the order unreadable, owner, rename, node id; the fork-parent check runs once every repository is read",
+        "`E-ITER-OVERWRITE-REFUSED` (`intake --run` on a run an earlier stop marked stopped)",
         "A repository that cannot be read is `E-ITER-REPO-UNREADABLE` (exit 3)",
         "a Project that does not resolve, or an Iteration field that is not an iteration field, is `E-ITER-PROJECT-FIELD`",
         "an identity file without a `branch_roles` object is `E-ITER-CONFIG-INVALID`, exit 2, and in it only the words `daily`, `staging` and `release` with a non-empty branch name count",
@@ -719,13 +722,34 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -744,7 +768,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary",
         "`open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional)",
         "the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty",
-        "has not changed since its worker was registered by `prepare` and `worker_deadline_minutes` have passed since then, exits 1",
+        "has not changed since its current worker was registered (by `prepare`, or by `worker` for a replacement) and `worker_deadline_minutes` have passed since then (a stub with no `started` or `filled` worker row has no deadline), exits 1",
         "(only the stop for an installed file marks the run stopped)",
         "a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4)",
         "A restart after `--take-over` does not use up the one replacement a stub is allowed, because that job stays `abandoned`",
@@ -754,7 +778,14 @@ REF_PHRASES: dict[str, list[str]] = {
         "judges every batch file named in `manifest.tsv` (a missing or empty manifest is a problem: run `prepare` first)",
         "the file must exist; no fill marker may be left; a stub must have been recorded for it (a worker wave was started)",
         "A file that fails one of these five gets no card check",
-        "(a card with one missing gets no further check)",
+        "(a card with one missing or empty gets no further check)",
+        "or a copy whose front matter is not wrapped by an opening and a closing `---` line, whose tools are not exactly Read, Grep, Glob and Edit",
+        "that lacks the `hooks` key, or whose hooks block is not the guard hook; or a copy that cannot be read",
+        "use only letters, digits, dot, underscore and hyphen and be no longer than `register_worker` of `lib/workers.py` allows",
+        "`overlap-candidates` must be `none` or a comma list of `<key>:<type>` with a key the snapshot knows and a type of the vocabulary",
+        "a kind of the vocabulary, and an answer that starts with `answered`",
+        "each group in issue number order",
+        "(the first-line status flip is the one difference allowed)",
         "the repository on the card must be the one its key belongs to",
         "the closed-list fields (`review-check`, `kind`, `still-relevant`, `size`, `architecture-change`, `priority-proposal`, `priority-change`, `iteration-fit`)",
         "must be `none` or a comma list of keys the snapshot knows (`keys.tsv` or `known.tsv`), none of them the card's own key",
@@ -819,16 +850,19 @@ REF_PHRASES: dict[str, list[str]] = {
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
-        "a word that starts with one of the verbs lift, clear, release, waive, grant, approve, remove, drop, set, decide or override (so settle, setup or clearly count too) close to the word gate, hold, permission, spend or removal (a short stretch with no full stop or semicolon between them, case ignored, the noun a whole word)",
-        "followed by lifted, cleared, released, waived, granted, approved, removed, dropped, overridden or decided (the exact pattern is `GATE_DECIDES` in `lib/links.py`)",
+        "a word that starts with one of the verbs lift, clear, release, waive, grant, approve, remove, drop, set, decide or override (so settle, setup or clearly count too) before the word gate, hold, permission, spend or removal (a short stretch with no full stop or semicolon between them, case ignored, the noun a whole word)",
+        "followed, within the same kind of short stretch, by lifted, cleared, released, waived, granted, approved, removed, dropped, overridden or decided (the exact pattern is `GATE_DECIDES` in `lib/links.py`)",
         "`E-ITER-NO-REVIEW-ENGINE` is raised at intake (wave 0) and never in this wave",
-        "an adjustment is one line (a continuation line makes it fail)",
+        "an adjustment is one line (an indented continuation line after text on the first line makes it fail; text that starts on an indented line after the form's colon passes)",
+        "`apply links --dry-run` writes no plan file",
+        "A call that is only waiting, or that put a status line back, exits 1 and prints `waiting`, `why` and `file`; a report unchanged since its worker was registered for `worker_deadline_minutes` does not flip either",
+        "`pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists, with or without `--rebuild`",
         "and `E-ITER-GH-READ` (exit 3, from the live reads of `prepare qa`)",
     ],
     "review.md": [
@@ -843,19 +877,20 @@ REF_PHRASES: dict[str, list[str]] = {
         "up to wave 4 (links loop) or wave 10 (plan loop)",
         "or its last decision is ESCALATE, `prepare qa` refuses the next one with `E-ITER-REVIEW-CAP` (exit 5); this cap check runs before the plan staleness check",
         "refuses (exit 1) when no round is prepared, when the stub or the candidate of the round is missing, and when the loop hash changed since the round was prepared",
-        "a missing `## Findings block` heading",
-        "or not a JSON object",
-        "a finding with no usable id (letters, digits, dot, underscore or hyphen, starting with a letter or digit, at most 16 characters) or an id used twice",
+        "a missing `Findings block` heading (at any heading level, in any letter case)",
+        "a line of the block that is not valid JSON, or is valid JSON but not a JSON object",
+        "a finding with no usable id (letters, digits, dot, underscore or hyphen, starting with a letter or digit, and no longer than the id length `check_finding` of `lib/review.py` allows) or an id used twice",
         "a severity other than CRITICAL, MAJOR or MINOR",
         "a `blocking` that is not true or false",
-        "a claim that is empty or longer than 300 characters",
-        "an `anchor`, or an `anchor2` when it is present, that is not one line of 12 to 200 characters copied from the candidate",
+        "a claim that is empty or longer than the claim length `check_finding` allows",
+        "an `anchor`, or an `anchor2` when it is present, that is not one line, within the anchor length range `check_finding` allows, copied from the candidate",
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
@@ -876,6 +911,12 @@ REF_PHRASES: dict[str, list[str]] = {
         "when no live read exists, or when the map or the rulings changed after the last one",
         "a changed rewrite after an approval makes the approval stale",
         "`E-ITER-REVIEW-CAP` (exit 5, a wait that can never be accepted at the cap)",
+        "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
+        "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
+        "a row counts as unresolved in any status but `resolved`",
+        "It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no successful `plan-writes` receipt, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand)",
+        "After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4)",
+        "(a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first)",
         "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
         "a `move` to an iteration title (not to a person)",
         "`--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time",
@@ -893,6 +934,24 @@ REF_PHRASES: dict[str, list[str]] = {
         "the plan-time value leaves it open to be attempted again",
         "`status --final` does not require it",
         "an `iteration` kind that the approval dropped or the config switched off",
+        "Apart from the Status `Backlog` above, two rulings are the only exceptions to \"not set\"",
+        "A row an earlier run settled is never written again",
+        "at the planned value it is `already-correct` (no call); at any other value, the plan-time one included, it is `drift` and is not written",
+        "`already-correct` while the Approved field still holds the configured option, `drift` when it does not",
+        "A `trigger-label`, `pipeline` or `status` row of a story whose own `approved` row is `verified` is read again and never written",
+        "(the time of the label's event and GitHub's own clock, read from an events call, must both be known; the guard waits a few short tries for the next whole second, then refuses)",
+        "A refusal journals the `approved` row as `failed` with the first refusal named",
+        "or because GitHub's refusal to a write names 403 or 404",
+        "A write that times out is read again and judged by the value, never repeated (for `assignee-add` the read-back alone then counts)",
+        "Four cases end `failed` before any call: the trigger label does not exist in the repository, the issue is not on the board, the target iteration is not on the board, and a Pipeline or Status value is not an option of the Project",
+        "it also names the drifted rows and wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
+        "a story's target is the run's iteration, or the title of its `move` ruling",
+        "A story is judged only when its `approved` row last ended `verified`; one whose row ended `already-correct` (a repeat run) goes to the left-to-a-person list",
+        "so a clean `ready-check` after a repeat run judges nothing for that story",
+        "The one row that can still be written again is the `approved` row whose earlier state was `already-correct`: it has no read-only branch, so when the Approved field has been cleared since, the guarded write runs and can approve the issue again",
+        "keep their text with each run of whitespace folded to one space, so they hold no tab or line break",
+        "(an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs)",
+        "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
     ],
     "return-contract.md": [
         "Another session's run lock refuses it (`E-ITER-RUN-LOCKED`, exit 4, and nothing is written) unless the run is stopped",
@@ -901,18 +960,38 @@ REF_PHRASES: dict[str, list[str]] = {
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
-        "the fenced bodies of its files join the hash, so the plan code then changes",
+        "its files are covered the same way, so the plan code then changes",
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
@@ -1012,6 +1091,29 @@ SKILL_PHRASES: list[str] = [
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
index bef1c23b1..48147c986 100644
--- a/tmp/i2d/startcopy-.dev_brainstorms_20261209-iteration-planning-skill_drift-sweep-i2d.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/drift-sweep-i2d.md
@@ -181,13 +181,15 @@ Disagreements reported by read 1: 5, by read 2: 5, by read 3: 0 (three reads). A
 
 Fixes made from the notes part of read 2: the title-word clause now says four or more letters or digits, not all digits; the identifier clause now names its character set; "nothing is written" after a failed preflight now says no plan file is written (a record line and a receipt are still written).
 
-Left after the last read (notes only): an adjustment whose text starts on the line after the colon passes because the pattern's whitespace takes the line break (`links.py:233-250`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).
+Fixes made after the QA review of this task (not one of the three independent reads; no independent read followed them): the gate sentence now says the verb comes before the noun in the first branch and that the participle branch has the same kind of short stretch (`links.py:33-34`); a sentence says `pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists (`iterplan.py:1282-1283`); a sentence gives the `waiting`, `why` and `file` output and the deadline rule of the flip (`iterplan.py:1410-1421`, `state.py:754-759`); the one-line adjustment sentence says an indented continuation line after text fails and that text on an indented line after the form's colon passes (`links.py:219-220, 233`); a phrase pins the dry run's "writes no plan file". The "left" note about the adjustment is therefore replaced by the text.
+
+Left after the last read (notes only): an unindented line after the field label `adjustment:` is not joined to it (`links.py:219`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).
 
 ## refs/review.md (Task 7)
 
 Code read: `scripts/lib/qa.py`, `scripts/lib/review.py`, `scripts/lib/brief.py` (`parse_line`), `rulings.py`, `workers.py`, `state.py` (`ends_4`, `ends_9`, `check_overwrite`), `apply.py` (`check_approved`), `data/qa-reads.json`, `data/vocabulary.json`, `data/error-codes.json`, the `prepare qa`, `check qa`, `brief`, `ruling approve` and `worker` verbs of `scripts/iterplan.py`, and the engine commands under `src/superclaude/cli/review/` (`merge`, `ledger revise`, `defer`, `verdict`).
 
-Verification rows owned: none of table B names this ref; the table U rows reported for it (the cap wait, the `check qa` refusals, `accept-findings`) were re-read here and held where listed below.
+Verification rows owned: B7 (the `check qa` refusal list at `review.md:10`, `review.py:38-196`, `iterplan.py:2025-2052`): held, fixed. AL-D25 (a member that cannot be read back counts as unreadable), AL-D26 (`accept-findings` takes `<target>:<id>` and needs the target's state `escalate`) and AL-D27 (the cap also trips on ESCALATE and the plan cap check runs first): held, fixed.
 
 Disagreements reported by read 1: 7, by read 2: 1, by read 3: 1 (three reads). All 9 held.
 
@@ -203,9 +205,13 @@ Disagreements reported by read 1: 7, by read 2: 1, by read 3: 1 (three reads). A
 | 2 | 19 | `iterplan.py:2152-2158, 2144, 2294`, `review.py:312-315` | `E-ITER-REVIEW-STALE` also when the plan review is blocked | a blocked review always gives `E-ITER-REVIEW-CAP` first, so the case never reaches the stale refusal | clause removed, sentence added |
 | 3 | 19 | `review.py:312-319`, `iterplan.py:2147-2164, 2295-2308` | the plan review "went stale" refusal covers the cap case | the staleness test runs only when the last verdict is PASS; at the cap only the plan code and `plan-writes` checks catch a later change | clause added |
 
+Fixes made after the QA review of this task (a model review that is not one of the three independent reads): the three length numbers of the `check qa` list (id, claim and anchor length) are replaced by what `check_finding` allows, because the plan forbids a size number as a limit; the not-valid-JSON clause has its own pinned phrase; the findings heading is stated as any level and any letter case; the row-ownership sentence above was wrong and is corrected. The review engine's round cap (three rounds, `CAP` in the engine, `cap_reviews` in a ledger) is kept as written: it is a count of review rounds the user's own rule sets, not a size of the plan. This is listed in the result file as a point for Clay to confirm.
+
 Fixes made from the notes part of read 3: the end condition of wave 4 now names the states `pass` and `accepted-at-cap`. Read 2 notes (the exact-line format check of `ruling approve`) were added to the list of earlier checks.
 
-Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the findings heading may be any level from 1 to 6 in any letter case, and a missing candidate or plan hash line in the stub fails `check qa`; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
+Fixes made after the second and third QA reviews of this task (not independent reads; no independent read followed them): the stub-hash refusal now says a missing hash fails too, the order prefix of the `prepare qa` preflight sentence has its own phrase, the defer step is its own sentence that starts once the approval is recorded, the not-valid-JSON clause has its own phrase, and the findings heading is stated as any level and any letter case. The design files (`docs/designs/sc-iteration-plan.md:615, 782`) say the cap trips on ESCALATE "with rows still blocking"; the code trips on ESCALATE alone (`qa.py:125`). That is looser than the ref and is handled with the design copies in Task 15.
+
+Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.
 
 ## refs/cards.md (Task 8)
 
@@ -223,4 +229,113 @@ Disagreements reported by read 1: 3, by read 2: 0 (two reads; the last found non
 
 Fixes made from the notes part of read 1: `open-questions` may be `none` and the leading dash is optional; the machine lines only have to be present; the end check stops the wave, and only the installed-file stop marks the run stopped; a restart after `--take-over` does not use up the one replacement; a stub already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4), not exit 2. From read 2 (an observation, not a disagreement): with no open in-scope issue no `manifest.tsv` exists, so wave 2 never ends; a sentence says so.
 
-Left after the last read (notes only): a worker id is also limited in length (`workers.py:317`); the first failing worker reported by the end check is the guard-log fault when a worker has both faults; every worker line is cut by the worker text cap and the characters backtick, angle bracket and square bracket are replaced when a filled file is parsed; `why` names the reset only when the first waiting file is the reset one.
+Fixes made after the QA review of this task (a model review that is not one of the independent reads): the replacement id rule now says the id is also limited in length (by `register_worker`, no number copied); the preflight list now holds the front matter that is not wrapped by `---` lines, the missing `hooks` key and the copy that cannot be read; the deadline sentence now says the clock starts at the current worker's registration (`prepare` or a replacement) and that a stub with no `started` or `filled` row has none; four added conditions got their own phrases (the overlap item form, the question kind, the group order, the first-line flip). No independent read followed these fixes; the second QA review of the task read them and found no disagreement.
+
+Left after the last read (notes only): the first failing worker reported by the end check is the guard-log fault when a worker has both faults; every worker line is cut by the worker text cap and the characters backtick, angle bracket and square bracket are replaced when a filled file is parsed; `why` names the reset only when the first waiting file is the reset one.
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
