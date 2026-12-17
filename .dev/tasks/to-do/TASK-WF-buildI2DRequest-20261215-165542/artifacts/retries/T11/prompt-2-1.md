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
index 18c4ca855..aca68d881 100644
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
+- Exit 0: every row ended well and the counts add up (closed and restricted rows are escalations, not failures). Exit 1: `E-ITER-WRITE-FAILED` (a failed or unsettled row, or the count rule; its message also counts the drifted rows and it wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed). `ready-check` exits 1 with `E-ITER-WATCH-NOT-READY` for a story this run approved that the watcher would skip.
 - `restricted-writes.md` lists each restricted row with the permission it needs, the refusal seen and who can make the write; `apply` writes it on every approved run.
 
 ## Not built
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 7750eb805..1dd6e277f 100644
--- a/tests/skills/test_iteration_plan_protocol.py
+++ b/tests/skills/test_iteration_plan_protocol.py
@@ -697,7 +697,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "and every repository key other than `watched` cannot change in a run",
         "and a `--config` on the command line wins over it",
         "a branch role that no source gives is a wait, not a stop (see Waits and changes), and the run folder is made then",
-        "A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` naming the key path",
+        "A missing file is `E-ITER-CONFIG-MISSING`; every other refusal is `E-ITER-CONFIG-INVALID` whose message states the rule broken (the printed message does not carry the key path)",
         "a value that is a leftover placeholder",
         "a `schema` that is not the supported one",
         "not exactly one person with the role `approver`, or an approver who is not active, or a `writer` who is not that approver",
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
@@ -719,13 +722,35 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -744,7 +769,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "the part of `gate` before the colon must be a word of `card_gate_kinds` in the vocabulary",
         "`open-questions` is `none` or each open question must read `- question | kind | answer` (the leading dash is optional)",
         "the four machine lines (`Title`, `Repository`, `Input`, `Input hash`) must be present and every card field must be present and not empty",
-        "has not changed since its worker was registered by `prepare` and `worker_deadline_minutes` have passed since then, exits 1",
+        "has not changed since its current worker was registered (by `prepare`, or by `worker` for a replacement) and `worker_deadline_minutes` have passed since then (a stub with no `started` or `filled` worker row has no deadline), exits 1",
         "(only the stop for an installed file marks the run stopped)",
         "a replacement refused for its arguments (exit 2) changes nothing, and a stub that was already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4)",
         "A restart after `--take-over` does not use up the one replacement a stub is allowed, because that job stays `abandoned`",
@@ -754,7 +779,14 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -819,16 +851,19 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -843,19 +878,20 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -876,6 +912,12 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -893,6 +935,24 @@ REF_PHRASES: dict[str, list[str]] = {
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
+        "its message also counts the drifted rows and it wins when both hold) or `E-ITER-WRITE-DRIFT` (only drift, nothing failed)",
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
@@ -901,18 +961,41 @@ REF_PHRASES: dict[str, list[str]] = {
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
         "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not)",
+        "a run that an installed-file change stopped is not resumed, start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`",
+        "Wave R has no end check of its own and no wave line in `record.md` (the ordinary line a call adds is not one)",
+        "An open issue of an in-scope repository that was opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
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
@@ -1012,6 +1095,40 @@ SKILL_PHRASES: list[str] = [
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
+    "or a worker or `quiet` call is refused for its arguments (not a worker wave, a bad or reused id, a missing stub or one written after the wave started or not starting with `Status: incomplete`, a reused prompt file name, or a path outside the run folder)",
+    "the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`",
+    "a `branches` map sits beside an identity file, or an identity file is malformed",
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
## refs/apply.md (Task 11)

Code read: `scripts/lib/apply.py` (all), `scripts/lib/gh.py` (`approved_refusals`, `set_approved`, `write`), `scripts/lib/journal.py`, `scripts/lib/writeplan.py` (`piece`, `classify`, the `Backlog` rule), `scripts/lib/live.py`, `scripts/lib/readycheck.py`, `scripts/lib/review.py`, `scripts/lib/qa.py`, `scripts/lib/intake.py`, `scripts/lib/state.py` (`ends_11`), `scripts/lib/closeout.py`, the `apply` and `ready-check` verbs of `scripts/iterplan.py`, `data/error-codes.json`, `data/release-pieces.json`.

Verification rows owned: B3 (a row an earlier run verified is read again and a settled row is never written again): held, fixed. B13, the part for `apply.md:9` (the Status is written over `Backlog` too, and the sentence then repeated "two rulings are the only exceptions"): held, fixed. IA-D33 to D35 (the `approved` guard needs the label's event time and GitHub's clock; a 403 or 404 on a write reads as `restricted`; a timed-out write is re-read, never repeated; four failed-before-call cases; the target iteration of the count rule; `E-ITER-WRITE-FAILED` wins over `-DRIFT`): held, fixed. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 1, by read 2: 1, by read 3: 1 (three reads). All 3 held. The first edit pass (before read 1) made the changes of the rows above.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 10 and 8 | `apply.py:478, 693-719` | a repeat of `apply --approved` reads settled rows again and gives `already-correct` | the first repeat only: the second run's `approved` row is `already-correct`, not `verified`, so on a third run the story's watcher rows and its `approved` row read as `drift`, exit 1, and wave 11 does not end | sentence added |
| 2 | 30 | `readycheck.py:344-357` | `ready-check` lists each approved story the watcher would skip | it judges only a story whose `approved` row last ended `verified`; one that ended `already-correct` goes to the left-to-a-person list and is not checked | sentence added |
| 3 | 10 | `apply.py:477-499, 500-558` | a settled row is never written again | the `approved` row whose earlier state was `already-correct` has no read-only branch: with the Approved field cleared since, the guarded write runs and can approve again | sentence added |

Fixes made from the notes part of the reads: the journal values keep their text with whitespace runs folded to one space (not their real text); an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs.

Left after the last read (notes only): a dropped row that an earlier run journaled as settled does not stop the guard; `refuse_while_blocking` still refuses a deferred strict row and not an open Decision row; the count rule checks one way only; other rows also end `failed` before a call (a required row that did not end well, a guard refusal, a failed read); `decide` returns `left-alone` from the plan's `blocks approved` flag before it reads the value; a missing `apply-plan.tsv` gives exit 1 with no error code; the dry run does not read the rows of closed issues or switched-off kinds; `E-ITER-GH-READ` (exit 3) can come from the board reads and skip the verdict and `restricted-writes.md`; `assignee-add` is `verified` only when the login is in GitHub's answer, unless the call timed out.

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
