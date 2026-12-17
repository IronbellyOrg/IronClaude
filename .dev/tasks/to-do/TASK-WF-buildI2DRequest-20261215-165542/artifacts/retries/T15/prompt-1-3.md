4c7b5261843f21454ceb52ec0962386c8ae8a7c9
Review one task for spec compliance.

Task brief: ## Task 15: Read the `SKILL.md` code-behaviour sentences and error table against every raise site and fix every disagreement

Depends on: Task 14

Edit `S/SKILL.md`, `S/data/error-codes.json` (the same edit in the `SKILL.md` table, because a test compares them both ways), `src/superclaude/commands/iteration-plan.md`, `docs/user-guide/commands.md`, and the design copies where they state the same row. Code to read: every raise site of each error code in `S/scripts/` (grep the code name), `S/scripts/lib/closeout.py`, `S/scripts/iterplan.py`, `S/scripts/lib/intake.py`, `writeplan.py`, `apply.py`. Rows this task owns: B12 (`E-ITER-REPO-RENAMED` is raised only in `read_repositories`, wave 0, not "0, 10, 11"; `E-ITER-PROJECT-FIELD` is raised when the Project does not resolve or the Iteration field is absent, and a missing Status, Pipeline or Approved field only makes a repository not watcher-ready; `E-ITER-GH-AUTH` checks only `gh auth status`; `E-ITER-USAGE` exit 2 is for a usage error, while a bad table or key prints that code with exit 1; `iterplan.py:309-317`, `intake.py:105-112, 154, 190, 53-59`), B13 (`SKILL.md:15, 50, 179` and command `:71`: "a value already set is never overwritten" is false for Status over `Backlog`), B16 (`SKILL.md:28` and the Term rows: `status --run` stdout carries `wave=` and `next=`, and "Resume at wave N (reason)" is only inside `status/<stamp>.md`; `SKILL.md:119`: the block is printed for a plain `status --run` too), `docs/user-guide/commands.md:505` (the Output line names the default run root), IA-D2 (`SKILL.md:51`: the defaults `iteration-clickup` and `pr-submit` are hard-coded in `config.py:23-24`), IA-D4 and IA-D7 (`SKILL.md:119`, command `:40`, guide `:491`: `--status` writes `status/<stamp>.md` and tightens permissions on every open, so "read-only" is wrong), IA-D11 to IA-D23 (the wave and "when" cell of `E-ITER-REPO-REFUSED`, `RUN-NOT-FOUND`, `SNAPSHOT-COUNT`, `OVERWRITE-REFUSED`, `LIVE-STALE`, `REVIEW-STALE`, `APPROVAL-REFUSED`, `APPROVAL-STALE`, `RUN-LOCKED` and `GH-READ`; the review-cap wait bullet at `SKILL.md:113` omits `apply --approved`; the `ruling approve` bullet at `SKILL.md:49` omits six refusals), IA-D36 (`SKILL.md:39` and command `:34-37`: more preflight refusals; `--take-over` puts unfinished jobs back to stubs). Run the independent read of the Constraints on `S/SKILL.md` (the whole error table with every raise site of the 38 codes, and the sentences that state a code behaviour), fix, repeat; the command and user guide rows are read in the same pass. Add phrases with paired negatives to `SKILL_PHRASES` and the command test for each added condition. Append the ledger section. Run `make sync-dev`.

Acceptance criteria:
- Every error row of `S/SKILL.md` and `S/data/error-codes.json` has a wave and "when" cell that matches its raise sites, the two tables still agree both ways, and the code count stays the number of rows.
- `S/SKILL.md`, the command and the user guide no longer call a set value never overwritten without the Status over `Backlog` exception, no longer call `--status` read-only, state what `status --run` prints and where the resume line lives, and name the default run root in the user guide Output line.
- The ledger section for `SKILL.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
- Each added condition has a phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py -q` passes; `tests/docs` passes.
- No `.py` file outside `tests/` changed.

AC ids: T15.AC1; T15.AC2; T15.AC3; T15.AC4; T15.AC5
T15.AC1: Every error row of `S/SKILL.md` and `S/data/error-codes.json` has a wave and "when" cell that matches its raise sites, the two tables still agree both ways, and the code count stays the number of rows.
T15.AC2: `S/SKILL.md`, the command and the user guide no longer call a set value never overwritten without the Status over `Backlog` exception, no longer call `--status` read-only, state what `status --run` prints and where the resume line lives, and name the default run root in the user guide Output line.
T15.AC3: The ledger section for `SKILL.md` records each independent read's disagreement count and the changes; the last read reported none that matters, or the section says what is left.
T15.AC4: Each added condition has a phrase and a paired negative that fails when it is dropped; `uv run pytest tests/skills/test_iteration_plan_protocol.py tests/commands/test_iteration_plan_command.py -q` passes; `tests/docs` passes.
T15.AC5: No `.py` file outside `tests/` changed.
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
Start sha: 4c7b5261843f21454ceb52ec0962386c8ae8a7c9
Diff against the start snapshot: diff --git a/.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md b/.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md
index 6df8270ab..33d5de83a 100644
--- a/.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md
+++ b/.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md
@@ -614,7 +614,7 @@ A gate is a point the run cannot pass until a condition holds [REQ 9.1]: a **scr
 - **Merge and verdict.** The session runs `superclaude review merge --ledger <ledger> --doc qa/candidate-<target>-r<n>.md --round <n> --report qa=qa/<target>-r<n>.md --out qa/<target>-r<n>-merged.md`. The ledger is one file per target and input hash, `qa/<target>-<first 12 hex of the input hash>.ledger.json`, created by round 1 with the engine's cap of 3; the engine refuses a round with no valid findings block, so a review that did not happen never passes. `superclaude review ledger verdict --ledger <ledger>` exits 0 for PASS, 10 for REVISE and 11 for ESCALATE; the end checks (`ends_4`, `ends_9` and the wave R end check) and G5 and G10 read the ledger's rows as well as that stored verdict. A ledger whose last round is PASS while any row is `deferred` is recorded "accepted at the cap", never PASS, in `status`, the gate log and `record.md`, because `review ledger defer` sets the stored verdict to PASS once no blocking id remains (`ledger.py` lines 391 to 395). The engine is the one writer of the ledger and the merged report.
 - **One ledger per loop.** The input hash in the ledger's name is the target's input hash when its round 1 started. The rulings and rebuilds that answer a round's rows continue the same ledger, so the cap counts them; a change from outside the loop (a refresh, an amended config, or live drift found by `live`) starts a new ledger with the new input hash. That is how a count restarts only when the subject's inputs change.
 - **A fix.** Fixes are rulings or worker-file corrections plus a rebuild; each ruling names the ledger row it answers as its source (`<target>:<ledger id>`). The next `prepare qa` builds the fix map `qa/<target>-fixmap-<n>.md` from `fixmap.md`: a `## Fix map` heading and a fenced `fixmap-v1` block with one line per open row such a ruling names, `{"id": "<ledger id>", "action": "applied", "reason": "<ruling id>"}`. The session then runs `superclaude review ledger revise --ledger <ledger> --old qa/candidate-<target>-r<n-1>.md --new qa/candidate-<target>-r<n>.md --fixmap qa/<target>-fixmap-<n>.md`, which moves each applied row whose text the rebuild touched to `resolved_check`; a `resolved_check` row that no finding of the next round re-finds is cleared, whatever its `prior` line says; a `prior` line is a note and changes no status (`ledger.py` lines 289 to 307).
-- **The cap.** At most 3 rounds per ledger: a first review plus 2 fix cycles. No fourth: `prepare qa` refuses (`E-ITER-REVIEW-CAP`) once the ledger holds 3 rounds or its verdict is ESCALATE with rows still blocking, and the session waits with `DECISION NEEDED:`.
+- **The cap.** At most 3 rounds per ledger: a first review plus 2 fix cycles. No fourth: `prepare qa` refuses (`E-ITER-REVIEW-CAP`) once the ledger holds 3 rounds or its verdict is ESCALATE (whether or not a row is still blocking), and the session waits with `DECISION NEEDED:`.
 - **Accepting at the cap.** Only Decision rows (rows whose strictest member's category is `other`, above) can be accepted, by `accept-findings <target>:<ledger id>[,<target>:<ledger id>]` in the approval line naming every open one; the target names the ledger of its current loop, and both the category check and the defer use that ledger. The engine does not refuse a defer by category, so `ruling approve` refuses an `accept-findings` that names a row whose strictest member's category (section 10) is not `other` (`E-ITER-APPROVAL-REFUSED`), and only for the rows it accepted does the session run `superclaude review ledger defer --ledger <that target's ledger> --lid <ledger id> --reason "<the approval line>"`. A loop that ends this way is accepted at the cap, never PASS, though the engine then stores PASS (see "Merge and verdict").
 - **What blocks later steps.** A ledger row whose strictest member's category (section 10) is `missing-requirement`, `safety` or `data-loss` that is not `resolved` (a `resolved_check` row counts until a round that does not re-find it clears it; `deferred` never applies, because Missing and Safety rows can never be deferred by the session) makes `brief`, `ruling approve`, `apply` and `publish-prep` refuse.
 - **Independence.** Producers and reviewers share one agent definition with one `model:` line, so a review's independence rests on a fresh context and a different prompt, not on a second model. No reviewer model is picked (`review panel resolve` and `--resolution` are not used), which differs from the review panel's rule that a reviewer be of a different model class; the approval brief's first line says so (D12, D25; decision 1 of section 17 records the models).
@@ -777,13 +777,13 @@ This skill writes nothing to ClickUp (D20; `release-pieces.md` row 22): ClickUp
 
 Exit codes are shared by every verb [REQ 7.3]: 0 done; 1 a check failed (fix the source, rerun); 2 usage or config error; 3 a GitHub read failed three times; 4 refused by a guard; 5 needs a person. The 35 codes of [REQ 12.3] and the two codes this design adds (`E-ITER-WATCH-NOT-READY`, DV6, and `E-ITER-NO-REVIEW-ENGINE`, DV10), and `E-ITER-USAGE` (any wave, exit 2: an unknown verb, a missing or unknown flag or a bad flag value), 38 in all, by wave, with exit codes; "not a stop" means fix the input and rerun. Each code is a row of the `SKILL.md` Error handling table and a record of `data/error-codes.json`, cell for cell, and the reverse (R20).
 
-- **Before wave 0:** `E-ITER-NOT-A-PERSON-SESSION` (none: the command stops, no block), `E-ITER-RUN-NOT-FOUND` (2). A usage error is `E-ITER-USAGE` (below).
-- **Wave 0:** `E-ITER-CONFIG-MISSING` (2), `E-ITER-CONFIG-INVALID` (2), `E-ITER-GH-AUTH` (4), `E-ITER-WRITER` (4), `E-ITER-REPO-REFUSED` (4), `E-ITER-REPO-UNREADABLE` (3), `E-ITER-REPO-RENAMED` (4; also 10, 11), `E-ITER-PROJECT-FIELD` (2), `E-ITER-NO-ITERATION` (2), `E-ITER-ROLE-UNRESOLVED` (5, wait), and, added by this design (DV10), `E-ITER-NO-REVIEW-ENGINE` (2: `superclaude --version` did not run, or `superclaude review --help` does not list `merge`, `ledger` and `fixcheck`; the review loop has no fallback, so the run stops before any worker starts).
-- **Any wave:** `E-ITER-USAGE` (2: an unknown verb, a missing or unknown flag or a bad flag value; a usage stop that prints no result block), `E-ITER-RUN-LOCKED` (4), `E-ITER-GH-READ` (3), `E-ITER-RULING-INVALID` (2; 4 for a missing approver quote).
-- **Waves 1 to 4 and R:** `E-ITER-SNAPSHOT-COUNT` (1), `E-ITER-OVERWRITE-REFUSED` (4; also wave 9, and for a run file changed outside its one writer, a filled stub whose text outside its fill markers changed, or an installed skill, agent, guard or config file whose hash changed during a worker wave, section 8), `E-ITER-WORKER-STALLED` (none in REQ: the session raises it when a replacement worker also fails, [REQ 7.10]; the `worker` verb raises it with exit 4 when the guard preflight refuses, section 8), `E-ITER-CYCLE` (1, not a stop; also 7), `E-ITER-THEME-TOO-LARGE` (1, not a stop).
-- **Waves 4, 9 and R (and 10 to 12 while a Missing or Safety ledger row is not `resolved`):** `E-ITER-REVIEW-CAP` (5, wait: the ledger holds 3 rounds, or its verdict is ESCALATE, with rows still blocking; section 10).
+- **Before wave 0:** `E-ITER-NOT-A-PERSON-SESSION` (none: the command stops, no block), `E-ITER-RUN-NOT-FOUND` (2; also any later verb whose run folder, `facts.json`, `config.lock.json` or worker arguments are refused). A usage error is `E-ITER-USAGE` (below).
+- **Wave 0:** `E-ITER-CONFIG-MISSING` (2), `E-ITER-CONFIG-INVALID` (2; also any later wave, when the run's saved copy of the team file no longer passes the rules), `E-ITER-GH-AUTH` (4), `E-ITER-WRITER` (4; also wave 11), `E-ITER-REPO-REFUSED` (4; also any wave when the gh wrapper refuses a call, and wave 11 when the Project is not the one intake recorded), `E-ITER-REPO-UNREADABLE` (3), `E-ITER-REPO-RENAMED` (4; raised only at intake), `E-ITER-PROJECT-FIELD` (2; also wave 11), `E-ITER-NO-ITERATION` (2), `E-ITER-ROLE-UNRESOLVED` (5, wait), and, added by this design (DV10), `E-ITER-NO-REVIEW-ENGINE` (2: `superclaude --version` did not run, or `superclaude review --help` does not list `merge`, `ledger` and `fixcheck`; the review loop has no fallback, so the run stops before any worker starts).
+- **Any wave:** `E-ITER-USAGE` (2: no verb or a first word that starts with a dash, an unknown verb, a missing or unknown flag or a bad flag value; a usage stop that prints no result block; a key or table refusal prints this code with exit 1), `E-ITER-RUN-LOCKED` (4), `E-ITER-GH-READ` (3), `E-ITER-RULING-INVALID` (2; 4 for a missing approver quote).
+- **Waves 1 to 4 (wave R is not built, so no code is raised there):** `E-ITER-SNAPSHOT-COUNT` (1; also waves 2 and 10), `E-ITER-OVERWRITE-REFUSED` (4; any wave, and for a run file changed outside its one writer, a filled stub whose text outside its fill markers changed, or an installed skill, agent, guard or config file whose hash changed during a worker wave, section 8), `E-ITER-WORKER-STALLED` (none in REQ: the session raises it when a replacement worker also fails, [REQ 7.10]; the `worker` verb raises it with exit 4 when the guard preflight refuses, section 8; waves 2 to 4 and 9, and wave 10 (`brief`) when no `HOME` is set, and any wave for `worker --take-over`), `E-ITER-CYCLE` (1, not a stop; raised by `check buckets` only: a cycle among one owner's stories at wave 7 is a failure with no code), `E-ITER-THEME-TOO-LARGE` (1, not a stop).
+- **Waves 4 and 9 (and 10 and 11 while a Missing, Safety, Data-loss or unreadable ledger row is not `resolved`):** `E-ITER-REVIEW-CAP` (5, wait: the ledger holds 3 rounds, or its verdict is ESCALATE (whether or not a row is still blocking); section 10).
 - **Waves 6 to 8:** `E-ITER-NO-OWNER` (1, not a stop), `E-ITER-ROUTE-MISSING` (1, not a stop), `E-ITER-HAND-EDIT` (4), `E-ITER-HAND-EDIT-UNVERIFIED` (3).
-- **Wave 10:** `E-ITER-LIVE-DRIFT` (1; not a stop at 10, a stop inside `apply --approved`), `E-ITER-LIVE-STALE` (4), `E-ITER-REVIEW-STALE` (4), `E-ITER-NOT-APPROVER` (4), `E-ITER-APPROVAL-REFUSED` (4), `E-ITER-APPROVAL-STALE` (4; to 12).
+- **Wave 10:** `E-ITER-LIVE-DRIFT` (1; raised by `live` only; inside `apply --approved` a changed value is a drift row and ends as `E-ITER-WRITE-DRIFT`), `E-ITER-LIVE-STALE` (4; waves 9 to 11), `E-ITER-REVIEW-STALE` (4), `E-ITER-NOT-APPROVER` (4), `E-ITER-APPROVAL-REFUSED` (4), `E-ITER-APPROVAL-STALE` (4; also wave 11).
 - **Waves 11 and 12:** `E-ITER-NOT-APPROVED` (4), `E-ITER-KIND-NOT-APPROVED` (4), `E-ITER-WRITE-FAILED` (1, not a stop, outcome `partial`), `E-ITER-WRITE-DRIFT` (1, not a stop, outcome `partial`).
 - **Wave 11, after the writes (added by this design, DV6):** `E-ITER-WATCH-NOT-READY` (1, not a stop: `ready-check` lists each story this run approved that the watcher would skip, with the watcher's skip word, or that now has an open blocker, with the word `blocked` (a blocker added after `live` read the issue); G13 does not pass, outcome `partial`, and `escalations` names each story; section 11.1). A story held back before its `approved` row (condition (f) or (g)), or by a `left-alone` value that blocks `Approved`, is never this code. For a story reported `events_incomplete` or `approval_before_trigger`, the escalation gives the person the repair of the watcher's setup guide (`docs/designs/issue-watcher-setup.md` line 350): clear the `Approved` field (or set it to another value), wait a few seconds, then set it to `Yes` again; that is text for the person, and the skill never does it.
 
diff --git a/docs/designs/sc-iteration-plan.md b/docs/designs/sc-iteration-plan.md
index f03a4f64a..b2c483de8 100644
--- a/docs/designs/sc-iteration-plan.md
+++ b/docs/designs/sc-iteration-plan.md
@@ -612,7 +612,7 @@ A gate is a point the run cannot pass until a condition holds [REQ 9.1]: a **scr
 - **Merge and verdict.** The session runs `superclaude review merge --ledger <ledger> --doc qa/candidate-<target>-r<n>.md --round <n> --report qa=qa/<target>-r<n>.md --out qa/<target>-r<n>-merged.md`. The ledger is one file per target and input hash, `qa/<target>-<first 12 hex of the input hash>.ledger.json`, created by round 1 with the engine's cap of 3; the engine refuses a round with no valid findings block, so a review that did not happen never passes. `superclaude review ledger verdict --ledger <ledger>` exits 0 for PASS, 10 for REVISE and 11 for ESCALATE; the end checks (`ends_4`, `ends_9` and the wave R end check) and G5 and G10 read the ledger's rows as well as that stored verdict. A ledger whose last round is PASS while any row is `deferred` is recorded "accepted at the cap", never PASS, in `status`, the gate log and `record.md`, because `review ledger defer` sets the stored verdict to PASS once no blocking id remains (`ledger.py` lines 391 to 395). The engine is the one writer of the ledger and the merged report.
 - **One ledger per loop.** The input hash in the ledger's name is the target's input hash when its round 1 started. The rulings and rebuilds that answer a round's rows continue the same ledger, so the cap counts them; a change from outside the loop (a refresh, an amended config, or live drift found by `live`) starts a new ledger with the new input hash. That is how a count restarts only when the subject's inputs change.
 - **A fix.** Fixes are rulings or worker-file corrections plus a rebuild; each ruling names the ledger row it answers as its source (`<target>:<ledger id>`). The next `prepare qa` builds the fix map `qa/<target>-fixmap-<n>.md` from `fixmap.md`: a `## Fix map` heading and a fenced `fixmap-v1` block with one line per open row such a ruling names, `{"id": "<ledger id>", "action": "applied", "reason": "<ruling id>"}`. The session then runs `superclaude review ledger revise --ledger <ledger> --old qa/candidate-<target>-r<n-1>.md --new qa/candidate-<target>-r<n>.md --fixmap qa/<target>-fixmap-<n>.md`, which moves each applied row whose text the rebuild touched to `resolved_check`; a `resolved_check` row that no finding of the next round re-finds is cleared, whatever its `prior` line says; a `prior` line is a note and changes no status (`ledger.py` lines 289 to 307).
-- **The cap.** At most 3 rounds per ledger: a first review plus 2 fix cycles. No fourth: `prepare qa` refuses (`E-ITER-REVIEW-CAP`) once the ledger holds 3 rounds or its verdict is ESCALATE with rows still blocking, and the session waits with `DECISION NEEDED:`.
+- **The cap.** At most 3 rounds per ledger: a first review plus 2 fix cycles. No fourth: `prepare qa` refuses (`E-ITER-REVIEW-CAP`) once the ledger holds 3 rounds or its verdict is ESCALATE (whether or not a row is still blocking), and the session waits with `DECISION NEEDED:`.
 - **Accepting at the cap.** Only Decision rows (rows whose strictest member's category is `other`, above) can be accepted, by `accept-findings <target>:<ledger id>[,<target>:<ledger id>]` in the approval line naming every open one; the target names the ledger of its current loop, and both the category check and the defer use that ledger. The engine does not refuse a defer by category, so `ruling approve` refuses an `accept-findings` that names a row whose strictest member's category (section 10) is not `other` (`E-ITER-APPROVAL-REFUSED`), and only for the rows it accepted does the session run `superclaude review ledger defer --ledger <that target's ledger> --lid <ledger id> --reason "<the approval line>"`. A loop that ends this way is accepted at the cap, never PASS, though the engine then stores PASS (see "Merge and verdict").
 - **What blocks later steps.** A ledger row whose strictest member's category (section 10) is `missing-requirement`, `safety` or `data-loss` that is not `resolved` (a `resolved_check` row counts until a round that does not re-find it clears it; `deferred` never applies, because Missing and Safety rows can never be deferred by the session) makes `brief`, `ruling approve`, `apply` and `publish-prep` refuse.
 - **Independence.** Producers and reviewers share one agent definition with one `model:` line, so a review's independence rests on a fresh context and a different prompt, not on a second model. No reviewer model is picked (`review panel resolve` and `--resolution` are not used), which differs from the review panel's rule that a reviewer be of a different model class; the approval brief's first line says so (D12, D25; decision 1 of section 17 records the models).
@@ -775,13 +775,13 @@ This skill writes nothing to ClickUp (D20; `release-pieces.md` row 22): ClickUp
 
 Exit codes are shared by every verb [REQ 7.3]: 0 done; 1 a check failed (fix the source, rerun); 2 usage or config error; 3 a GitHub read failed three times; 4 refused by a guard; 5 needs a person. The 35 codes of [REQ 12.3] and the two codes this design adds (`E-ITER-WATCH-NOT-READY`, DV6, and `E-ITER-NO-REVIEW-ENGINE`, DV10), and `E-ITER-USAGE` (any wave, exit 2: an unknown verb, a missing or unknown flag or a bad flag value), 38 in all, by wave, with exit codes; "not a stop" means fix the input and rerun. Each code is a row of the `SKILL.md` Error handling table and a record of `data/error-codes.json`, cell for cell, and the reverse (R20).
 
-- **Before wave 0:** `E-ITER-NOT-A-PERSON-SESSION` (none: the command stops, no block), `E-ITER-RUN-NOT-FOUND` (2). A usage error is `E-ITER-USAGE` (below).
-- **Wave 0:** `E-ITER-CONFIG-MISSING` (2), `E-ITER-CONFIG-INVALID` (2), `E-ITER-GH-AUTH` (4), `E-ITER-WRITER` (4), `E-ITER-REPO-REFUSED` (4), `E-ITER-REPO-UNREADABLE` (3), `E-ITER-REPO-RENAMED` (4; also 10, 11), `E-ITER-PROJECT-FIELD` (2), `E-ITER-NO-ITERATION` (2), `E-ITER-ROLE-UNRESOLVED` (5, wait), and, added by this design (DV10), `E-ITER-NO-REVIEW-ENGINE` (2: `superclaude --version` did not run, or `superclaude review --help` does not list `merge`, `ledger` and `fixcheck`; the review loop has no fallback, so the run stops before any worker starts).
-- **Any wave:** `E-ITER-USAGE` (2: an unknown verb, a missing or unknown flag or a bad flag value; a usage stop that prints no result block), `E-ITER-RUN-LOCKED` (4), `E-ITER-GH-READ` (3), `E-ITER-RULING-INVALID` (2; 4 for a missing approver quote).
-- **Waves 1 to 4 and R:** `E-ITER-SNAPSHOT-COUNT` (1), `E-ITER-OVERWRITE-REFUSED` (4; also wave 9, and for a run file changed outside its one writer, a filled stub whose text outside its fill markers changed, or an installed skill, agent, guard or config file whose hash changed during a worker wave, section 8), `E-ITER-WORKER-STALLED` (none in REQ: the session raises it when a replacement worker also fails, [REQ 7.10]; the `worker` verb raises it with exit 4 when the guard preflight refuses, section 8), `E-ITER-CYCLE` (1, not a stop; also 7), `E-ITER-THEME-TOO-LARGE` (1, not a stop).
-- **Waves 4, 9 and R (and 10 to 12 while a Missing or Safety ledger row is not `resolved`):** `E-ITER-REVIEW-CAP` (5, wait: the ledger holds 3 rounds, or its verdict is ESCALATE, with rows still blocking; section 10).
+- **Before wave 0:** `E-ITER-NOT-A-PERSON-SESSION` (none: the command stops, no block), `E-ITER-RUN-NOT-FOUND` (2; also any later verb whose run folder, `facts.json`, `config.lock.json` or worker arguments are refused). A usage error is `E-ITER-USAGE` (below).
+- **Wave 0:** `E-ITER-CONFIG-MISSING` (2), `E-ITER-CONFIG-INVALID` (2; also any later wave, when the run's saved copy of the team file no longer passes the rules), `E-ITER-GH-AUTH` (4), `E-ITER-WRITER` (4; also wave 11), `E-ITER-REPO-REFUSED` (4; also any wave when the gh wrapper refuses a call, and wave 11 when the Project is not the one intake recorded), `E-ITER-REPO-UNREADABLE` (3), `E-ITER-REPO-RENAMED` (4; raised only at intake), `E-ITER-PROJECT-FIELD` (2; also wave 11), `E-ITER-NO-ITERATION` (2), `E-ITER-ROLE-UNRESOLVED` (5, wait), and, added by this design (DV10), `E-ITER-NO-REVIEW-ENGINE` (2: `superclaude --version` did not run, or `superclaude review --help` does not list `merge`, `ledger` and `fixcheck`; the review loop has no fallback, so the run stops before any worker starts).
+- **Any wave:** `E-ITER-USAGE` (2: no verb or a first word that starts with a dash, an unknown verb, a missing or unknown flag or a bad flag value; a usage stop that prints no result block; a key or table refusal prints this code with exit 1), `E-ITER-RUN-LOCKED` (4), `E-ITER-GH-READ` (3), `E-ITER-RULING-INVALID` (2; 4 for a missing approver quote).
+- **Waves 1 to 4 (wave R is not built, so no code is raised there):** `E-ITER-SNAPSHOT-COUNT` (1; also waves 2 and 10), `E-ITER-OVERWRITE-REFUSED` (4; any wave, and for a run file changed outside its one writer, a filled stub whose text outside its fill markers changed, or an installed skill, agent, guard or config file whose hash changed during a worker wave, section 8), `E-ITER-WORKER-STALLED` (none in REQ: the session raises it when a replacement worker also fails, [REQ 7.10]; the `worker` verb raises it with exit 4 when the guard preflight refuses, section 8; waves 2 to 4 and 9, and wave 10 (`brief`) when no `HOME` is set, and any wave for `worker --take-over`), `E-ITER-CYCLE` (1, not a stop; raised by `check buckets` only: a cycle among one owner's stories at wave 7 is a failure with no code), `E-ITER-THEME-TOO-LARGE` (1, not a stop).
+- **Waves 4 and 9 (and 10 and 11 while a Missing, Safety, Data-loss or unreadable ledger row is not `resolved`):** `E-ITER-REVIEW-CAP` (5, wait: the ledger holds 3 rounds, or its verdict is ESCALATE (whether or not a row is still blocking); section 10).
 - **Waves 6 to 8:** `E-ITER-NO-OWNER` (1, not a stop), `E-ITER-ROUTE-MISSING` (1, not a stop), `E-ITER-HAND-EDIT` (4), `E-ITER-HAND-EDIT-UNVERIFIED` (3).
-- **Wave 10:** `E-ITER-LIVE-DRIFT` (1; not a stop at 10, a stop inside `apply --approved`), `E-ITER-LIVE-STALE` (4), `E-ITER-REVIEW-STALE` (4), `E-ITER-NOT-APPROVER` (4), `E-ITER-APPROVAL-REFUSED` (4), `E-ITER-APPROVAL-STALE` (4; to 12).
+- **Wave 10:** `E-ITER-LIVE-DRIFT` (1; raised by `live` only; inside `apply --approved` a changed value is a drift row and ends as `E-ITER-WRITE-DRIFT`), `E-ITER-LIVE-STALE` (4; waves 9 to 11), `E-ITER-REVIEW-STALE` (4), `E-ITER-NOT-APPROVER` (4), `E-ITER-APPROVAL-REFUSED` (4), `E-ITER-APPROVAL-STALE` (4; also wave 11).
 - **Waves 11 and 12:** `E-ITER-NOT-APPROVED` (4), `E-ITER-KIND-NOT-APPROVED` (4), `E-ITER-WRITE-FAILED` (1, not a stop, outcome `partial`), `E-ITER-WRITE-DRIFT` (1, not a stop, outcome `partial`).
 - **Wave 11, after the writes (added by this design, DV6):** `E-ITER-WATCH-NOT-READY` (1, not a stop: `ready-check` lists each story this run approved that the watcher would skip, with the watcher's skip word, or that now has an open blocker, with the word `blocked` (a blocker added after `live` read the issue); G13 does not pass, outcome `partial`, and `escalations` names each story; section 11.1). A story held back before its `approved` row (condition (f) or (g)), or by a `left-alone` value that blocks `Approved`, is never this code. For a story reported `events_incomplete` or `approval_before_trigger`, the escalation gives the person the repair of the watcher's setup guide (`docs/designs/issue-watcher-setup.md` line 350): clear the `Approved` field (or set it to another value), wait a few seconds, then set it to `Yes` again; that is text for the person, and the skill never does it.
 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index ccd462333..4ce54819f 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -43,7 +43,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 | `/sc:agent` | Session controller for investigate, build, review | `agent.md` | Yes |
 | `/sc:release-split` | Two-phase release split analysis | `release-split.md` | Report only |
 | [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton) | Operator only: open the coordinator session of one project. A skeleton: only Wave 0 is built (new on `master` after the `v6.1.0` tag) | `coordinator.md` | Wave 0 writes nothing; the later waves are not built yet |
-| [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) | Person or coordinator only: plan the next iteration of a team from its GitHub issues, up to an approval brief (new on `master` after the `v6.1.0` tag) | `iteration-plan.md` | Writes its run folder; after the approver's exact line is recorded, `apply --approved` writes the approved rows to GitHub |
+| [`/sc:iteration-plan`](#sciteration-plan---plan-the-next-iteration) | Person or coordinator only: plan the next iteration of a team from its GitHub issues, up to an approval brief and, after the approval, the board write (new on `master` after the `v6.1.0` tag) | `iteration-plan.md` | Writes its run folder (and, during a worker wave, pointer files under `~/.local/state/superclaude/iteration-plan/pointers`); after the approver's exact line is recorded, `apply --approved` writes the approved rows to GitHub |
 
 ### 2. DISCOVERY
 
@@ -466,7 +466,7 @@ It takes no flags. Any argument prints the usage block and stops with nothing wr
 
 **When to use:** You run the planning of one iteration for a team whose people, repositories and board are named in a team file (`~/.config/superclaude/iteration-plan.json` by default; `templates/team.example.json` in the skill shows the shape and is refused as it stands).
 
-**What it does:** a driver script reads the team file and live GitHub and does every counting and checking step. Fixed-prompt workers (the `iterplan-worker` agent, which can only read and fill one stub file) write one judgment card per issue and group the issues into themes and features. The session then selects and assigns the stories, builds a work map with one task per person and feature, has a fresh reviewer check the links and the plan against live GitHub (up to three rounds), re-reads GitHub, plans the board writes and builds `approval-brief.md`. The approver answers with one exact line, `approved ap-<run id>-plan-<plan code>`. After the approval, `apply --approved` writes the rows in order and reads each back, and `ready-check` says whether the issue watcher would start each approved story. Waves 8 (handoff files) and 12 (publication) and the refresh are not built yet: the run records "wave <n> not built in this version" and ends `partial`.
+**What it does:** a driver script reads the team file and live GitHub and does every counting and checking step. Fixed-prompt workers (the `iterplan-worker` agent, which can only read and fill one stub file) write one judgment card per open issue of an in-scope repository, group the issues into themes and features and report the links between issues, and a fresh reviewer checks those links against live GitHub (up to three rounds). The session then selects and assigns the stories, builds a work map with one task per person and feature, re-reads GitHub (`live`), plans the board writes (`plan-writes`), has the reviewer check the plan with those writes (up to three rounds) and builds `approval-brief.md`. The approver answers with one exact line, `approved ap-<run id>-plan-<plan code>`, which may be followed by `without <kind>[,<kind>]` (drops write kinds), `no-publish` and `accept-findings <target>:<ledger id>[,...]` (only an open Decision row of a links or plan review that is at its cap; at the cap the line must name every open Decision row), in that order; it comes by chat or through a relay that names the coordinator. After the approval, a `live` read later than the approval and a current write plan are needed, and `apply --approved` also refuses a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row (as a wait), an account that is not the configured writer and a Project other than the one intake recorded; then it writes the rows in order and reads each back, and `ready-check` judges each story this run approved against what it can read of the issue watcher's rules (the watcher's own settings on each owner's machine are not read). Waves 8 (handoff files) and 12 (publication) and the refresh are not built yet: the run records "wave <n> not built in this version" and ends `partial`.
 
 **Syntax:**
 
@@ -483,12 +483,12 @@ Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--c
 | Flag | Takes | Default | What it does |
 |------|-------|---------|--------------|
 | `--config` | a path | the install default team file | Names the team file. Start form only; refused with `--resume` |
-| `--iteration` | a title in quotes | the next iteration by start date | Names the target iteration. Start form only |
-| `--resume` | a run id | none | Continues that run at its first unfinished or stale wave. Refused with `--config`. The run id is the name of the run folder, which a start creates under the `run_root` of its team file, or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none (the folder is `<run root>/<run-id>`); no rule is stated for finding, from the run id alone, a run started with a team file whose `run_root` differs; an unknown run id is `E-ITER-RUN-NOT-FOUND`; every built verb with a run prints the absolute run folder as `dir=` |
-| `--take-over` | nothing | off | Moves the run lock to this session. Needs `--resume` |
-| `--amend-config` | nothing | off | Loads an edited team file into the run. Needs `--resume` |
+| `--iteration` | a title in quotes | the first iteration that starts after today (today in the team file's `time_zone`) | Names the target iteration by its exact, case-sensitive title among the active and completed iterations; with none that starts after today, or no title that matches, the run stops with `E-ITER-NO-ITERATION`. Start form only |
+| `--resume` | a run id | none | Continues that run at its first unfinished or stale wave; a run closed with `status --final`, or stopped by an installed-file change (the worker agent, its guard, the `scripts/`, `data/` or `templates/` folder of the skill or the team file found changed at the start or the end of a worker wave, so also a change made between two waves; `--amend-config` moves the baseline of the team file), is not continued or taken over (start a new run). Refused with `--config`. The run id is the name of the run folder, which a start creates under the `run_root` of its team file, or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none (the folder is `<run root>/<run-id>`; a relative `run_root` is taken from the folder the command runs in); no rule is stated for finding, from the run id alone, a run started with a team file whose `run_root` differs; an unknown run id is `E-ITER-RUN-NOT-FOUND`; every built verb with a run prints the absolute run folder as `dir=` |
+| `--take-over` | nothing | off | Moves the run lock to this session and puts the stub of each job still started back to what the driver wrote when the wave backup holds it (it starts nothing; with no `HOME` set it moves the lock and then stops with `E-ITER-WORKER-STALLED` before any stub is restored). Sessions are told apart by the `--session` value, else `ITERPLAN_SESSION`, else the word `session`, so two sessions that give no id share one lock. Needs `--resume` |
+| `--amend-config` | nothing | off | Loads the edited team file recorded in the run (not another file) into the run; a change to `schema`, `organization`, `project_number`, `iteration_field` or `run_root`, or to the repositories other than a `watched` switch, is refused with `E-ITER-CONFIG-INVALID` (start a new run); an edit that changes no value (spacing, key order) loads nothing and moves no baseline, so the next worker wave stops the run; without the flag, `intake --run` refuses an edited team file with `E-ITER-CONFIG-INVALID`. Needs `--resume` |
 | `--refresh` | nothing | off | Not built in this version. Needs `--resume` |
-| `--status` | a run id | none | A read-only report of the run. Needs a run id; the run folder is found as for `--resume` and printed as `dir=` |
+| `--status` | a run id | none | A report of the run: it reads GitHub (once the plan files of waves 1 to 6 exist; a failed read is written into the report and does not fail the call), writes a new `status/<stamp>.md` in the run folder and takes the group and other permission bits off the folder, and writes nothing to GitHub; it needs no run lock, so it also works on a run another session holds. Needs a run id; the run folder is found as for `--resume` and printed as `dir=` |
 
 **Examples:**
 
@@ -502,7 +502,7 @@ Any other flag, `--refresh` or `--status` without a run id, `--resume` with `--c
 /sc:iteration-plan --status <run-id>
 ```
 
-**Output:** a run folder (under the config's `run_root`) with the run record, the plan files, the review ledgers and `approval-brief.md`, and one result block with nine keys printed last. A wait ends with one `DECISION NEEDED:` line.
+**Output:** a run folder (under the config's `run_root`, or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none) with the run record, the plan files, the review ledgers and `approval-brief.md` (the folder is named from the iteration title and the start time to the minute, UTC, and a folder that already exists is refused with `E-ITER-RUN-LOCKED`), and one result block with nine keys printed last (not after a usage stop, a start as a worker or a wait). A wait ends with one `DECISION NEEDED:` line.
 
 **Related:** [`/sc:coordinator`](#sccoordinator---project-coordinator-session-skeleton), [`/sc:issue`](#scissue---github-issue-claim-and-create), [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) (its not-done note is read as carry-over).
 
diff --git a/src/superclaude/commands/iteration-plan.md b/src/superclaude/commands/iteration-plan.md
index 185876c23..e71b5cc23 100644
--- a/src/superclaude/commands/iteration-plan.md
+++ b/src/superclaude/commands/iteration-plan.md
@@ -11,9 +11,9 @@ argument-hint: "[--config <path>] [--iteration \"<title>\"] | --resume <run-id>
 
 # /sc:iteration-plan: Plan the Next Iteration
 
-`/sc:iteration-plan` plans one iteration of a team. It reads the team file and live GitHub, has workers write one judgment card per issue, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan, and ends with an approval brief for the person. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.
+`/sc:iteration-plan` plans one iteration of a team. It reads the team file and live GitHub, has workers write one judgment card per open issue of an in-scope repository, groups the issues into themes and features, selects and assigns the stories, builds a work map, has a fresh reviewer check the plan, and ends with an approval brief for the person. It is for a person, or for a coordinator session on the person's recorded authorization. It is never a worker.
 
-This version builds waves 0 to 7, the plan review, the live check, the approval brief, the board write (`apply --approved`, then `ready-check`) and the close. Waves 8 and 12 and the refresh are not built. Nothing is written to GitHub until the approver's exact line is recorded.
+This version builds waves 0 to 7, the live check and the plan review (the live check comes first: the review reads the write plan), the approval brief, the board write (`apply --approved`, then `ready-check`) and the close. Waves 8 and 12 and the refresh are not built. Nothing is written to GitHub until the approver's exact line is recorded.
 
 ## Triggers
 
@@ -32,12 +32,12 @@ Explicit only: a person types `/sc:iteration-plan`, or a coordinator session sta
 | Flag | Takes | Default | Meaning | Needs or refuses |
 |---|---|---|---|---|
 | `--config` | a path | the install default team file | names the team file | start form only; refused with `--resume` |
-| `--iteration` | a title in quotes | the next iteration by start date | names the target iteration | start form only |
-| `--resume` | a run id | none | continues that run at its first unfinished or stale wave | refused with `--config`; the run id is the name of the run folder, which a start creates under the `run_root` of its team file, or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none (the folder is `<run root>/<run-id>`); no rule is stated for finding, from the run id alone, a run started with a team file whose `run_root` differs; an unknown run id is `E-ITER-RUN-NOT-FOUND`; every built verb with a run prints the absolute run folder as `dir=` |
-| `--take-over` | nothing | off | moves the run lock to this session | needs `--resume` |
-| `--amend-config` | nothing | off | loads an edited team file into the run | needs `--resume` |
+| `--iteration` | a title in quotes | the first iteration that starts after today (today in the team file's `time_zone`) | names the target iteration by its exact, case-sensitive title among the active and completed iterations; with none that starts after today, or no title that matches, the run stops with `E-ITER-NO-ITERATION` | start form only |
+| `--resume` | a run id | none | continues that run at its first unfinished or stale wave; a run closed with `status --final`, or stopped by an installed-file change (the worker agent, its guard, the `scripts/`, `data/` or `templates/` folder of the skill or the team file found changed at the start or the end of a worker wave, so also a change made between two waves; `--amend-config` moves the baseline of the team file), is not continued or taken over (start a new run) | refused with `--config`; the run id is the name of the run folder, which a start creates under the `run_root` of its team file, or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none (the folder is `<run root>/<run-id>`; a relative `run_root` is taken from the folder the command runs in); no rule is stated for finding, from the run id alone, a run started with a team file whose `run_root` differs; an unknown run id is `E-ITER-RUN-NOT-FOUND`; every built verb with a run prints the absolute run folder as `dir=` |
+| `--take-over` | nothing | off | moves the run lock to this session and puts the stub of each job still started back to what the driver wrote when the wave backup holds it (it starts nothing; with no `HOME` set it moves the lock and then stops with `E-ITER-WORKER-STALLED` before any stub is restored) | needs `--resume` |
+| `--amend-config` | nothing | off | loads the edited team file recorded in the run (not another file) into the run; a change to `schema`, `organization`, `project_number`, `iteration_field` or `run_root`, or to the repositories other than a `watched` switch, is refused with `E-ITER-CONFIG-INVALID` (start a new run); an edit that changes no value (spacing, key order) loads nothing and moves no baseline, so the next worker wave stops the run; without the flag, `intake --run` refuses an edited team file with `E-ITER-CONFIG-INVALID` | needs `--resume` |
 | `--refresh` | nothing | off | not built in this version | needs `--resume` |
-| `--status` | a run id | none | read-only report of the run | needs a run id; the run folder is found as for `--resume` and printed as `dir=` |
+| `--status` | a run id | none | report of the run: it reads GitHub (once the plan files of waves 1 to 6 exist; a failed read is written into the report and does not fail the call), writes a new `status/<stamp>.md` in the run folder and takes the group and other permission bits off the folder, and writes nothing to GitHub; it needs no run lock, so it also works on a run another session holds | needs a run id; the run folder is found as for `--resume` and printed as `dir=` |
 
 ## Examples
 
@@ -53,7 +53,7 @@ Explicit only: a person types `/sc:iteration-plan`, or a coordinator session sta
 
 ## Outputs
 
-A run folder with a record, the plan files, the review ledgers and `approval-brief.md`. Every run file starts as a stub with all its headers. One result block is printed last, also after a stop.
+A run folder with a record, the plan files, the review ledgers and `approval-brief.md`; its name is made from the iteration title and the start time to the minute (UTC), and a folder that already exists is refused with `E-ITER-RUN-LOCKED`. Every run file that a worker or the session fills in place starts as a stub with all its headers (the plan record, the approval brief, the result and the status report are built whole). One result block is printed last, also after a stop; a wait prints one `DECISION NEEDED:` line instead.
 
 ## Boundaries
 
@@ -61,20 +61,20 @@ A run folder with a record, the plan files, the review ledgers and `approval-bri
 - Read the team file and live GitHub, and record every fact in the run folder.
 - Start one `iterplan-worker` per job and read only the stub it filled.
 - Let the checker verbs, not the session, decide whether a wave ended.
-- Record every person's ruling as an appended row with their own words.
+- Record every ruling as an appended row, with the approver's own words where the rule needs the approver.
 - Build the approval brief from run files and show it with the plan code.
-- After a yes, write the approved rows with `apply --approved`, read each back, and run `ready-check` to see that the watcher would start every approved story.
+- After a yes, and a `live` read later than the approval (which `apply --approved` requires, with a current write plan), write the approved rows with `apply --approved` (it also refuses a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded), read each back, and run `ready-check`, which judges the stories this run approved against what it can read of the watcher's rules (the watcher's own settings on each owner's machine are not read).
 - End each wait with one `DECISION NEEDED:` line.
-- Print the result block last on every stop.
+- Print the result block last on every stop, except a usage stop, a start as a worker and a wait.
 
 **Will Not:**
-- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names), or write to ClickUp or any other board.
+- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), or write to ClickUp or any other board.
 - Run an Orca command, a git write or a pull request command.
 - Edit a worker's stub, a script, a hook or the team file.
-- Approve a plan, set `Approved` or answer a wait in the person's place.
+- Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval).
 - Start a worker for a wave whose preflight refused.
 - Name a person, repository, organization or branch in any file of the skill.
-- Run as a worker or read another session's run.
+- Run as a worker, or work on another session's run without `--take-over` (`--status` alone needs no run lock; sessions are told apart by the `--session` value, else `ITERPLAN_SESSION`, else the word `session`, so two sessions that give no id share one lock).
 
 ## Activation
 
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
index d618e3008..1cd520e33 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
@@ -12,7 +12,7 @@ mcp-servers: []
 
 # /sc:iteration-plan protocol
 
-This skill plans the next iteration of a team from its GitHub issues. Five actors take part in one run: this session, which runs the driver, starts the workers and talks to the person; the driver (`scripts/iterplan.py`), which does every mechanical step and every check; the `iterplan-worker` agents, each of which fills one stub file with a judgment (a card, a theme grouping, a link report or a review report); one fresh reviewer on the shared review engine (`superclaude review`); and the approver, whose exact line lets the board write happen. A run leaves a run folder behind (the record, the plan files, the review ledgers, `approval-brief.md`, the apply journal and the result block) and, after the approver's line, the approved rows on the board and the issues. A person runs it, or a coordinator on the person's recorded authorization. It never starts as a worker, never writes to GitHub outside wave 11, never writes over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names), never approves for the person, and never writes to ClickUp or any other board.
+This skill plans the next iteration of a team from its GitHub issues. Five actors take part in one run: this session, which runs the driver, starts the workers and talks to the person; the driver (`scripts/iterplan.py`), which does every mechanical step and every check; the `iterplan-worker` agents, each of which fills one stub file with a judgment (a card, a theme grouping, a link report or a review report); one fresh reviewer on the shared review engine (`superclaude review`); and the approver, whose exact line lets the board write happen. A run leaves a run folder behind (the record, the plan files, the review ledgers, `approval-brief.md`, the apply journal and the result block) and, after the approver's line, the approved rows on the board and the issues. A person runs it, or a coordinator on the person's recorded authorization. It never starts as a worker, never writes to GitHub outside wave 11, never writes over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), never approves for the person, and never writes to ClickUp or any other board.
 
 The command (`~/.claude/commands/sc/iteration-plan.md`; the project `.claude/commands/sc/iteration-plan.md` copy serves a dev checkout) loads this skill first. This file holds what the session must know at every wave; the rest is in a ref, read only when its wave starts.
 
@@ -25,7 +25,7 @@ The command forms and the first driver call of each. A driver call is always `uv
 | Command form | First driver call | Detail |
 |---|---|---|
 | `/sc:iteration-plan [--config <path>] [--iteration "<title>"]` | `intake [--config <path>] [--iteration "<title>"]`: it makes the run folder | `refs/intake.md` |
-| `--resume <run-id>` | find the run folder (`<run root>/<run-id>`, the default run root `~/.local/state/superclaude/iteration-plan/runs` when the team file names none; `--config` is refused with `--resume`), then `status --run <run dir>`: it prints where the run resumes | `refs/intake.md`, then the ref of that wave |
+| `--resume <run-id>` | find the run folder (`<run root>/<run-id>`, the default run root `~/.local/state/superclaude/iteration-plan/runs` when the team file names none; `--config` is refused with `--resume`), then `status --run <run dir>`: its result line carries `wave=` and `next=`, and the status report `status/<stamp>.md` it writes says where the run resumes | `refs/intake.md`, then the ref of that wave |
 | `--resume <run-id> --take-over` | `worker --take-over --run <run dir>`: puts the unfinished jobs back to their stubs and moves the run lock to this session | `refs/cards.md` |
 | `--resume <run-id> --amend-config` | `intake --run <run dir> --amend`: takes in an edited team file | `refs/intake.md` |
 | `--status <run-id>` | `status --run <run dir>` (the run folder is found as for `--resume`) | `refs/return-contract.md` |
@@ -33,22 +33,22 @@ The command forms and the first driver call of each. A driver call is always `uv
 
 | Term | Meaning |
 |---|---|
-| `<run dir>` | The absolute path of the run folder, with `~` already expanded: the worker guard refuses any path that starts with `~`, so a worker prompt that names one has every worker refused. The folder is `<run root>/<run-id>`, where the run root is the `run_root` of the team file the run was started with, or the default run root `~/.local/state/superclaude/iteration-plan/runs` (`DEFAULT_RUN_ROOT` of the config loader) when the file names none. Every built verb that has a run prints this folder as `dir=<absolute path>`; a verb that is not built in this version prints only a `message=` value (a path with a space, a quote or an equals sign is printed in double quotes), so a worker prompt never has to build the path. This skill states no way to find, from a run id alone, a run that was started with a team file whose `run_root` differs from the default team file's. |
+| `<run dir>` | The absolute path of the run folder, with `~` already expanded: the worker guard refuses any path that starts with `~`, so a worker prompt that names one has every worker refused. The folder is `<run root>/<run-id>`, where the run root is the `run_root` of the team file the run was started with, or the default run root `~/.local/state/superclaude/iteration-plan/runs` (`DEFAULT_RUN_ROOT` of the config loader) when the file names none. Every built verb that has a run prints this folder as `dir=<absolute path>`; a verb that is not built in this version and has no handler (`prepare place`, `build handoffs`, `check handoffs`, `publish-prep`, `prs`) prints only a `message=` value (a path with a space, a quote or an equals sign is printed in double quotes), and the not-built forms of built verbs (`pull --refresh`, `pairs --new`, and `--target handoffs` or `--target refresh` of `prepare qa` and `check qa`) print `run=` and `dir=` after it, so a worker prompt never has to build the path. This skill states no way to find, from a run id alone, a run that was started with a team file whose `run_root` differs from the default team file's. |
 | `<run-id>` | The name of the run folder: the `run=` value of a built verb's line (the `apply --approved` line uses `run=` for a count of rows; the name is also the last part of `dir=`). The command takes it after `--resume` and `--status`; the driver takes the folder in `--run`. |
 | `--session <id>` | The id of this session: the value given, else the environment variable `ITERPLAN_SESSION`, else the word `session`. It names the holder of the run lock; it is not the run id. |
-| `<checkout>` | The git checkout this session works in. `--root <checkout>` tells the driver where to look for the project copy of the agent (in a checkout of this project also the shipped copy); a project copy is used only if it is byte-identical to the user-level copy or to the shipped copy, and any other project copy stops the wave with `E-ITER-WORKER-STALLED`; the guard is always the one in the user's own hooks folder. It defaults to the current folder. |
+| `<checkout>` | The git checkout this session works in. `--root <checkout>` tells the driver where to look for the project copy of the agent (in a checkout of this project also the shipped copy); a project copy is used only if it is byte-identical to the user-level copy or to the shipped copy, and any other project copy stops the wave with `E-ITER-WORKER-STALLED` (`refs/cards.md` lists every cause of that stop); the guard is always the one in the user's own hooks folder. It defaults to the current folder. |
 
 ## Rules
 
 - A person runs this skill, or a coordinator on the person's recorded authorization. The command file tells the session to stop with `E-ITER-NOT-A-PERSON-SESSION` and print no block when it is started as a worker; the driver does not check this. There is no `--unattended` mode.
-- Run every step as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> --session <id>`. A verb prints one line `ITERPLAN <verb> <status> key=value ...` (a wait adds its `DECISION NEEDED:` line, and `status` adds the result block) and exits 0 (done), 1 (a check failed or a write did not read back: fix the input, rerun), 2 (usage, config or run-folder error, or a verb or flag that is not built in this version), 3 (a GitHub read failed), 4 (refused by a guard) or 5 (needs a person).
+- Run every step as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir> --session <id>`. A verb prints one line `ITERPLAN <verb> <status> key=value ...` (a wait adds its `DECISION NEEDED:` line, `status` adds the result block, and `ruling list` prints one row per ruling before it) and exits 0 (done), 1 (a check failed or a write did not read back: fix the input, rerun), 2 (usage, config or run-folder error, or a verb or flag that is not built in this version), 3 (a GitHub read failed), 4 (refused by a guard) or 5 (needs a person).
 - Scripts decide; workers only judge. `Task` starts the `iterplan-worker` agent and nothing else. Each worker fills the stub file the driver wrote with `Edit`; the next stage reads only that file, never the worker's reply.
 - Start a worker with the `Task` tool: `subagent_type: iterplan-worker`, no `model` parameter, and the one-line prompt `Read <run dir>/prompts/<worker id>.md` (`<run dir>` as the absolute path). Start all the workers of a wave together. Never fill a stub yourself and never use a worker's reply as its result.
 - A job the end check of the wave rejects gets one replacement worker; a second failure of the same stub stops the run with `E-ITER-WORKER-STALLED`.
-- Every run file the session writes starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete` (and `status --final` flips `record.md`).
-- A ruling is appended with `ruling add` (never edited), and each rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the exact approval line, `--at`, `--by` and `--channel` (and `--relayed-by` for a relay); it refuses a plan that a later live read or ruling made stale, a missing or old brief, and a plan review that has not passed (`refs/approve.md`).
-- This version writes the run folder and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names, and `Approved` is written only by the guarded function and only from the approver's account.
-- The skill makes no Orca call, names no person, repository, organization or branch, and fixes no other skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill`.
+- Every run file that a worker or the session fills in place starts as a stub (first line `Status: incomplete`); only a checker verb flips it to `Status: complete` (and `status --final` flips `record.md`). The files the driver builds whole (the plan record, overviews, `approval-brief.md`, `result.md`, the status reports, the apply files) carry no such line.
+- A ruling is appended with `ruling add` (never edited), and each rule that needs the approver carries the approver's own words. Approval is `ruling approve` with the exact approval line, `--at`, `--by` and `--channel` (and `--relayed-by` for a relay); it refuses a person who is not the approver (`E-ITER-NOT-APPROVER`), a relay without a coordinator's name, `--relayed-by` on the chat channel, an `--at` that is not an ISO 8601 time that Python's `datetime.fromisoformat` reads (a trailing `Z` counts as UTC; a time with no UTC offset passes this check, but `apply --approved` then compares it with a time that has one and ends with an uncaught error and no `ITERPLAN` line, so give the offset), a line that is not the exact line, names another run or carries an `accept-findings` token that is not an open Decision row at its cap (`E-ITER-APPROVAL-REFUSED`), a line for an old plan code or a missing or old brief (`E-ITER-APPROVAL-STALE`), a plan that a later live read or ruling made stale (`E-ITER-LIVE-STALE`), an unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row (`E-ITER-REVIEW-CAP`) and a plan review that has not passed (`E-ITER-REVIEW-STALE`) (`refs/approve.md`).
+- This version writes the run folder (and the run root folder when it is missing, and, during a worker wave, pointer files under `~/.local/state/superclaude/iteration-plan/pointers`) and, only in wave 11 (`apply --approved`), the approved board and issue rows; a value already set is never overwritten, except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names (a Status of `Backlog` counts as not set), and `Approved` is written only by the guarded function and only from the approver's account.
+- The skill makes no Orca call, names no person, repository, organization or branch, and fixes no other skill or command: the publish and ClickUp skills come only from the config fields `publish_skill` and `clickup_skill` (the config loader gives each field a default when it is absent).
 - Resume with `--resume <run-id>`: waves 0 to 7, 10 and 11 record input and output hashes in receipts (waves 8 and 12 end by their record line, wave 9 by the review ledger, wave 13 by `record.md` and `result.md`), and the run continues at the first unfinished or stale wave. `status --final` releases the run lock, and the verbs that work on the plan need it (`status` does not), so a run closed with `--final` is not resumed.
 
 ## Files of this skill
@@ -63,13 +63,13 @@ Every file of the first build, grouped, with what uses it. A test compares this
 | `refs/apply.md` | wave 11, built: the board write, the journal states, the count rule and the ready check |
 | `refs/handoffs.md` `refs/publish.md` `refs/refresh.md` | waves 8, 12 and R: scaffolding, not built in this version |
 | `scripts/iterplan.py` | the one driver, a verb per mechanical step |
-| `scripts/lib/__init__.py` `scripts/lib/config.py` `scripts/lib/keys.py` `scripts/lib/gh.py` `scripts/lib/state.py` `scripts/lib/tables.py` | config loader, keys, the read-only `gh` wrapper, the run folder and its state, TSV files |
+| `scripts/lib/__init__.py` `scripts/lib/config.py` `scripts/lib/keys.py` `scripts/lib/gh.py` `scripts/lib/state.py` `scripts/lib/tables.py` | config loader, keys, the `gh` wrapper (reads, and the closed list of writes that `apply` and the `Approved` guard make), the run folder and its state, TSV files |
 | `scripts/lib/rulings.py` `scripts/lib/branches.py` `scripts/lib/render.py` `scripts/lib/workers.py` | rulings, branch roles, owner-facing text, worker preflight and wave-end check |
 | `scripts/lib/intake.py` `scripts/lib/snapshot.py` `scripts/lib/cards.py` `scripts/lib/themes.py` `scripts/lib/links.py` | waves 0 to 4 |
 | `scripts/lib/selection.py` `scripts/lib/assignment.py` `scripts/lib/workmap.py` `scripts/lib/mapcheck.py` `scripts/lib/planrecord.py` | waves 5 to 7 |
 | `scripts/lib/qa.py` `scripts/lib/review.py` | the review rounds and the ledger gate of waves 4 and 9 |
 | `scripts/lib/live.py` `scripts/lib/writeplan.py` `scripts/lib/brief.py` `scripts/lib/closeout.py` | wave 10 and wave 13 |
-| `scripts/lib/journal.py` `scripts/lib/apply.py` `scripts/lib/readycheck.py` | wave 11: the action journal (the only writer of `apply-journal.tsv`), `apply` with its checks and rows, and the read-only `ready-check` |
+| `scripts/lib/journal.py` `scripts/lib/apply.py` `scripts/lib/readycheck.py` | wave 11: the action journal (the only writer of `apply-journal.tsv`), `apply` with its checks and rows, and `ready-check`, which reads GitHub only |
 | `data/vocabulary.json` `data/thresholds.json` `data/tsv-schemas.json` `data/qa-reads.json` `data/release-pieces.json` | the closed lists, numbers, table columns, live reads per review target and release vocabularies the scripts read |
 | `data/error-codes.json` | the 38 error codes |
 | `templates/record.md` `templates/card-file.md` `templates/buckets.md` `templates/links-report.md` `templates/qa-report.md` | class A: stub-first run files that a worker or the session fills in place (wave 0, 2, 3, 4, 4 and 9) |
@@ -87,36 +87,36 @@ Run the waves in order. Read each ref only when the session reaches that wave.
 
 | Wave | Name | Ref | Ends when | Gate |
 |---|---|---|---|---|
-| 0 | Intake | `refs/intake.md` | config valid, auth passed, repositories read, roles resolved, record stub made, review engine present | G1 |
-| 1 | Snapshot and state of work | `refs/snapshot.md` | `pull` ended ok with the snapshot equal to a second live count, and the keys, carry-over and ongoing files exist | none |
+| 0 | Intake | `refs/intake.md` | config valid, auth passed, the gh login is the configured writer, repositories read (owner, name and fork parent checked), the Project and its Iteration field resolved, an Iteration picked, roles resolved, record stub made, review engine present | G1 |
+| 1 | Snapshot and state of work | `refs/snapshot.md` | `pull` ended ok with the snapshot equal to a second live count and the board items read equal to the Project's own total, and the keys, carry-over and ongoing files exist | none |
 | 2 | Cards | `refs/cards.md` | every card passes `check cards` and is quiet | G2 |
-| 3 | Themes and dependencies | `refs/themes.md`, `refs/dependencies.md` | every issue in one theme, every theme in one feature, no cycle | G3 |
+| 3 | Themes and dependencies | `refs/themes.md`, `refs/dependencies.md` | every issue in one theme, every theme in one feature and within `link_slice_size` of `data/thresholds.json`, every dependency edge with its evidence (a `partial` edge with its scope, a `conditional` edge with its condition), no cycle, and the buckets file quiet and flipped to `Status: complete` | G3 |
 | 4 | Cross-issue analysis | `refs/links.md` | `no-pairs` with no slices file, or `check links` and `apply links` ended ok, `apply links --dry-run` changes no file, and the links review ledger passes | G4, G5 |
 | 5 | Selection | `refs/select.md` | `select` ended ok (its accounting held) and `plan/selection.tsv` exists | G6 |
 | 6 | Assignment | `refs/assign.md` | `assign` ended ok (one owner per story; an owner whose access cannot be verified still passes) and `plan/assignment.tsv` exists | G7 |
 | 7 | Work map and self-check | `refs/map.md` | lanes and tasks built, `check map` passes | G8 |
 | 8 | Handoffs | `refs/handoffs.md` | not built in this version | G9 |
-| 9 | Independent review | `refs/review.md` | the plan ledger's last verdict is PASS, no `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved, and the plan is unchanged since that round (deferred Decision rows count as accepted at the cap) | G10 |
+| 9 | Independent review | `refs/review.md` | the plan ledger's last verdict is PASS, no `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved, and the plan is unchanged since that round (deferred Decision rows count as accepted at the cap); the ledger is the one of the current loop, named by a hash of the config slice, `live/plan-facts.tsv` and `keys.tsv`, so a change to any of them hides an earlier PASS and the last verdict reads as none | G10 |
 | 10 | Live check and approval | `refs/approve.md` | `approvals.tsv` holds a row with the current plan hash | G11, G12 |
-| 11 | Apply to the board | `refs/apply.md` | the newest `apply --approved` ended ok for an approval of the current plan hash, every row not dropped by `without` or switched off in the config has a journal state and none ends in `intent`, `failed` or `drift`, `ready-check` ended ok and its file is newer than the journal, and the write plan is not stale | G13 |
+| 11 | Apply to the board | `refs/apply.md` | the newest `apply --approved` that recorded an approval (a later refused attempt does not count) ended ok for an approval of the current plan hash, every row not dropped by `without` or switched off in the config has a journal state and none ends in `intent`, `failed` or `drift`, `ready-check` ended ok and its file is newer than the journal (that test applies only when a journal exists; with none, the approval or the config must have taken every row out of the run), and the write plan is not stale | G13 |
 | 12 | Publish brief and messages | `refs/publish.md` | not built in this version | G14 |
 | 13 | Close and return | `refs/return-contract.md` | `record.md` starts with `Status: complete` and `result.md` exists | none |
 | R | Refresh | `refs/refresh.md` | not built in this version | none |
 
-An unbuilt wave ends when `record.md` holds its one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial`.
+`live` and `plan-writes` of wave 10 run before the wave 9 plan review, because the reviewed candidate includes `apply-plan.tsv` (`refs/review.md`, `refs/approve.md`). An unbuilt wave ends when `record.md` holds its one line `wave <n> not built in this version`; wave 13 then reports `outcome: partial`.
 
 ## The four waits
 
-A wait prints no result block. A verb that needs a person exits 5 and prints one line that starts exactly `DECISION NEEDED:` followed by the question; end the message with that line unchanged. Nothing else waits on a person.
+A wait prints no result block. A verb that needs a person exits 5 and prints one line that starts exactly `DECISION NEEDED:` followed by the question (the branch role wait first prints one explanation line for each unresolved role); end the message with that line unchanged. Nothing else waits on a person.
 
 - Branch role (wave 0): a repository and role that resolved nowhere. DECISION NEEDED: the line names the repository and the role.
-- Review cap: `prepare qa` (waves 4 and 9) raises it when the ledger holds three rounds or its last decision is ESCALATE; `brief` and `ruling approve` raise it while a `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved. DECISION NEEDED: the line names the blocking rows still open, or says none is open; a row of those four kinds is fixed, never accepted.
+- Review cap: `prepare qa` (waves 4 and 9) raises it when the ledger holds three rounds or its last decision is ESCALATE; `brief`, `ruling approve` and `apply --approved` raise it while a `safety`, `data-loss`, `missing-requirement` or unreadable row is unresolved. DECISION NEEDED: the line names the blocking rows still open, or says none is open; a row of those four kinds is fixed, never accepted.
 - Approval (wave 10): the brief is shown. DECISION NEEDED: the line gives the exact approval line to send.
 - Publication hand-off (wave 12): not built in this version; once built it ends with its own `DECISION NEEDED:` line.
 
 ## Return contract
 
-The `status` verb prints one block last, once, for `status --final` and for `status --stop <code>`; a verb that stops prints only its `ITERPLAN` line. The block has the root key `iteration_plan_return` with nine keys (`run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`). `outcome` is `complete`, `partial` or `stopped`. The form and the rules are in `refs/return-contract.md`. `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the two waits (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) print no block.
+The `status` verb prints one block last, once, for `status --final`, for `status --stop <code>` and for a plain `status --run`; a verb that stops prints only its `ITERPLAN` line. The block has the root key `iteration_plan_return` with nine keys (`run`, `wave`, `outcome`, `plan`, `board`, `published`, `escalations`, `stop`, `next`). `outcome` is `complete`, `partial` or `stopped`. The form and the rules are in `refs/return-contract.md`. `E-ITER-USAGE`, `E-ITER-NOT-A-PERSON-SESSION` and the two waits (`E-ITER-ROLE-UNRESOLVED`, `E-ITER-REVIEW-CAP`) print no block.
 
 ## Error handling
 
@@ -125,61 +125,61 @@ Exit codes, shared by every verb: 0 done, 1 a check failed (fix the input and re
 | Code | Wave | When | Effect | Exit |
 |---|---|---|---|---|
 | `E-ITER-NOT-A-PERSON-SESSION` | before 0 | the command is started as a worker | the command stops; no result block | none |
-| `E-ITER-RUN-NOT-FOUND` | before 0 | a run id names no run folder | usage stop | 2 |
-| `E-ITER-USAGE` | any | a usage error: an unknown verb, a missing or unknown flag, or a bad flag value | usage stop; no result block | 2 |
+| `E-ITER-RUN-NOT-FOUND` | any | a run id or a `--run` folder names no run, the run has no `facts.json` or no readable `config.lock.json` (`status` does not raise it for those two: it writes its report without them), or a worker or `quiet` call is refused for its arguments (not a worker wave, a bad or reused id, no `--stub`, a missing stub or one written after the wave started or whose first line is not exactly `Status: incomplete`, a reused prompt file name, a path outside the run folder, or a `quiet` path that is not an existing file) | usage stop; a `status --stop` call that leaves out `--run`, or names an existing run, still prints the result block for it | 2 |
+| `E-ITER-USAGE` | any | a usage error: no verb or a first word that starts with a dash, an unknown verb, a missing or unknown flag, or a bad flag value; a key or table refusal prints this code too, with exit 1 | usage stop; no result block | 2 |
 | `E-ITER-CONFIG-MISSING` | 0 | the team file or a pointer target does not exist | stop | 2 |
-| `E-ITER-CONFIG-INVALID` | 0 | the team file breaks a rule; the key path is named | stop | 2 |
-| `E-ITER-GH-AUTH` | 0 | gh is not signed in or lacks a scope | stop | 4 |
-| `E-ITER-WRITER` | 0, 11 | the gh login is not the configured writer | stop | 4 |
-| `E-ITER-REPO-REFUSED` | 0, 11 | a repository is not one the config names, or at wave 11 the configured Project is not the one intake recorded | stop | 4 |
+| `E-ITER-CONFIG-INVALID` | any | the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`, an amend changes a key the run cannot take in, a `branches` map sits beside an identity file or an identity file is malformed (both only for a repository that is in scope), or the run's saved copy of the team file (`config.lock.json`) no longer passes the rules when any verb after intake reads it | stop | 2 |
+| `E-ITER-GH-AUTH` | 0 | `gh auth status` fails: gh is not signed in, is missing or timed out (no token scope is checked) | stop | 4 |
+| `E-ITER-WRITER` | 0, 11 | the gh login is not the configured writer, or, at the `Approved` write, the writer's person is not the approver (inside an `apply` row either is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`; the approver case is only ever journaled that way, never a verb stop) | stop | 4 |
+| `E-ITER-REPO-REFUSED` | any | the gh wrapper refuses a call (a repository the config does not name, a command or a write this skill does not use; inside an `apply` row it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`), a repository is not owned by the configured organization (compared without regard to letter case) or is the fork parent of another, or at wave 11 the configured Project is not the one intake recorded | stop | 4 |
 | `E-ITER-REPO-UNREADABLE` | 0 | a configured repository cannot be read | stop | 3 |
-| `E-ITER-REPO-RENAMED` | 0, 10, 11 | a repository's node id no longer matches its name | stop | 4 |
-| `E-ITER-PROJECT-FIELD` | 0 | a Project field or option the config names is missing | stop | 2 |
+| `E-ITER-REPO-RENAMED` | 0 | a repository's live full name differs from the configured one (compared without regard to letter case), or its node id differs from the one the run recorded | stop | 4 |
+| `E-ITER-PROJECT-FIELD` | 0, 11 | the configured Project does not resolve, or its Iteration field is missing or is not an iteration field (a missing Status, Pipeline or Approved name only makes a repository not watcher-ready) | stop | 2 |
 | `E-ITER-NO-ITERATION` | 0 | no Iteration can be picked | stop | 2 |
-| `E-ITER-ROLE-UNRESOLVED` | 0 | a branch role has no identity file entry and no ruling | wait for the approver (branch-role ruling) | 5 |
-| `E-ITER-NO-REVIEW-ENGINE` | 0 | superclaude review merge, ledger or fixcheck is not available | stop before any worker starts | 2 |
-| `E-ITER-RUN-LOCKED` | any | another session holds the run lock | stop | 4 |
-| `E-ITER-GH-READ` | any | a GitHub read failed three times | stop | 3 |
+| `E-ITER-ROLE-UNRESOLVED` | 0 | a branch role the plan needs (`daily` for each in-scope repository, and the handoff roles for the handoff-home repository) has no identity file entry, no team file `branches` entry (counted only when the repository has no identity file) and no ruling | wait for the approver (branch-role ruling) | 5 |
+| `E-ITER-NO-REVIEW-ENGINE` | 0 | `superclaude --version` does not run, or superclaude review merge, ledger or fixcheck is not available | stop before any worker starts | 2 |
+| `E-ITER-RUN-LOCKED` | any | another session holds the run lock, the run has no lock, or a new run folder name already exists (`status` takes no lock; `status --final` is refused only while another session holds it and the run is not stopped) | stop | 4 |
+| `E-ITER-GH-READ` | any | a GitHub read failed three times (the reads of people access, approver list files, the blocked-by list and the trigger label time are recorded as `unknown` instead and do not stop the run), unless the caller changes it: a wave 0 read of a repository itself is `E-ITER-REPO-UNREADABLE`, `status` writes any read failure into its report and exits 0, and inside an `apply` row it is journaled `failed`; a read answer has no Date header (only inside an `apply` row at wave 11, where it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`); or the field values of a board item spill onto a second page (`pull` and `live` then print this code with exit 1) | stop | 3 |
 | `E-ITER-RULING-INVALID` | any | a ruling breaks its rule; 4 when the approver quote is missing | stop | 2 |
-| `E-ITER-SNAPSHOT-COUNT` | 1 | the second live count does not match the snapshot | check failed | 1 |
-| `E-ITER-OVERWRITE-REFUSED` | 1-4, 9, R | a run file was changed outside its one writer, or an installed file hash changed | stop | 4 |
-| `E-ITER-WORKER-STALLED` | 2-4, 9, R | a replacement worker also failed, or the guard preflight refused | stop | 4 |
-| `E-ITER-CYCLE` | 3 | the dependency graph has a cycle | not a stop; fix the input and rerun | 1 |
-| `E-ITER-THEME-TOO-LARGE` | 3 | a theme exceeds the size limit | not a stop; fix the input and rerun | 1 |
-| `E-ITER-REVIEW-CAP` | 4, 9, R, 10-12 | the ledger holds 3 rounds or ended ESCALATE (`prepare qa`), or a safety, data-loss, missing-requirement or unreadable row is unresolved (`brief`, `ruling approve`, `apply --approved`) | wait for the approver | 5 |
+| `E-ITER-SNAPSHOT-COUNT` | 1, 2, 10 (`status`, any wave) | the second live count does not match the snapshot, or the board items read differ from the Project's own total (both after one re-pull; `status` writes this into its report and exits 0), a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none, `carryover` finds the board read incomplete, or `ongoing` writes a row count that differs from the open in-scope issues | check failed | 1 |
+| `E-ITER-OVERWRITE-REFUSED` | any | a run file was changed, or a new file appeared, outside its one writer during a worker wave, a stub a worker started would be overwritten without `--rebuild`, or an installed file hash changed (this last stop marks the run stopped, and a later verb that holds the lock of a stopped run gets this code too; `status` does not) | stop | 4 |
+| `E-ITER-WORKER-STALLED` | 2-4, 9, 10 (`brief`), and any wave for `worker --take-over` | a replacement worker also failed, a stub was already replaced once, an end check finds no start record for its wave, the guard preflight refused, or no `HOME` is set when a worker is started, end-checked or taken over, or when `brief` reads the model list | stop | 4 |
+| `E-ITER-CYCLE` | 3 | `check buckets` finds a cycle among the Dependencies edges of kind hard, partial, completion or planned-order (conditional and after-state edges are not followed) | not a stop; fix the input and rerun | 1 |
+| `E-ITER-THEME-TOO-LARGE` | 3 | `check buckets` finds a theme (or a part of one) that holds more issues than `link_slice_size` of `data/thresholds.json` | not a stop; fix the input and rerun | 1 |
+| `E-ITER-REVIEW-CAP` | 4, 9, 10, 11 | the ledger holds 3 rounds or ended ESCALATE (`prepare qa`), or a safety, data-loss, missing-requirement or unreadable row is unresolved (`brief`, `ruling approve`, `apply --approved`) | wait for the approver (an unresolved strict row is fixed by a new round, never accepted) | 5 |
 | `E-ITER-NO-OWNER` | 6 | a story has no candidate | not a stop; fix the input and rerun | 1 |
-| `E-ITER-ROUTE-MISSING` | 7, 8 | a handoff needs a route and has none | not a stop; fix the input and rerun | 1 |
-| `E-ITER-HAND-EDIT` | 8 | a hand edit inside a fenced body | stop | 4 |
-| `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | a published copy could not be read to verify hand edits | stop | 3 |
-| `E-ITER-LIVE-DRIFT` | 10, 11 | a live value differs from the plan | not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT) | 1 |
-| `E-ITER-LIVE-STALE` | 10, 11 | the live read or apply-plan.tsv is older than the last build or ruling, or at wave 11 the newest live read is not later than the approval | stop | 4 |
-| `E-ITER-REVIEW-STALE` | 10 | the review hashes differ from the current plan hash | stop | 4 |
+| `E-ITER-ROUTE-MISSING` | 7, 8 | a handoff needs a route and has none (no code raises it in this version) | not a stop; fix the input and rerun | 1 |
+| `E-ITER-HAND-EDIT` | 8 | a hand edit inside a fenced body (no code raises it in this version) | stop | 4 |
+| `E-ITER-HAND-EDIT-UNVERIFIED` | 8 | a published copy could not be read to verify hand edits (no code raises it in this version) | stop | 3 |
+| `E-ITER-LIVE-DRIFT` | 10 | `live` finds a value that differs from the previous live read (the snapshot on the first read), a planned key that is not in the earlier read (unless a `move` ruling just added it), or an in-scope issue opened since the snapshot | not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT) | 1 |
+| `E-ITER-LIVE-STALE` | 9-11 | there is no live read, the map or the rulings changed after the newest live read, `apply-plan.tsv` is missing, was edited by hand or no longer matches what the last ok `plan-writes` read (a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale), a newer live read is not among the files `plan-writes` read (also in `prepare qa --target plan`, wave 9), `brief` builds plan rows that differ from the file, or at wave 11 the newest live read is not later than the approval | stop | 4 |
+| `E-ITER-REVIEW-STALE` | 10 | `brief` or `ruling approve` finds the plan review has not run, has not passed, or went stale after a PASS, or ended at its cap with no open Decision row to accept; `ruling approve` also refuses when the approval line does not name every open Decision row of a plan review at its cap | stop | 4 |
 | `E-ITER-NOT-APPROVER` | 10 | the person recording the approval is not the approver | stop | 4 |
-| `E-ITER-APPROVAL-REFUSED` | 10 | the approval line is not the exact line | stop | 4 |
-| `E-ITER-APPROVAL-STALE` | 10-12 | the approval no longer matches the plan hash | stop | 4 |
-| `E-ITER-NOT-APPROVED` | 11 | no approval row is recorded under the id given to `apply --approved` | stop | 4 |
-| `E-ITER-KIND-NOT-APPROVED` | 11 | the plan holds a write kind this version does not run (a blocked-by kind) | stop | 4 |
-| `E-ITER-WRITE-FAILED` | 11 | a write, a read-back or the count rule failed, or the guard refused `approved` | not a stop; outcome partial | 1 |
-| `E-ITER-WRITE-DRIFT` | 11 | a value changed since planning, or the read-back shows another value | not a stop; outcome partial | 1 |
-| `E-ITER-WATCH-NOT-READY` | 11 | ready-check lists a story this run approved that the watcher would skip | not a stop; outcome partial | 1 |
+| `E-ITER-APPROVAL-REFUSED` | 10 | the approval line is not the exact line (a `without` or `accept-findings` part with a bad list, or extra words after the allowed parts), names another run, comes through a relay without a name or with `--relayed-by` on the chat channel, has an `--at` that is not ISO 8601, or names an `accept-findings` token that is not an open Decision row at its cap | stop | 4 |
+| `E-ITER-APPROVAL-STALE` | 10, 11 | the approval no longer matches the plan hash, `ruling approve` is given a line with an old plan code, or `approval-brief.md` is missing or was built for another plan code | stop | 4 |
+| `E-ITER-NOT-APPROVED` | 11 | no approval row is recorded under the id given to `apply --approved` (inside an `apply` row the guard can also give it, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`) | stop | 4 |
+| `E-ITER-KIND-NOT-APPROVED` | 11 | the plan holds a write kind this version does not run (a blocked-by kind) (inside an `apply` row the guard can also give it when the approval line drops `approved`, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`) | stop | 4 |
+| `E-ITER-WRITE-FAILED` | 11 | a write, a read-back or the count rule failed, a read failed inside a row, the trigger label, board item, target iteration or Project option a row needs does not exist, a row it requires failed, ended in drift or never ran, an action is left unsettled (its last state is `intent`), or the guard refused `approved`; it wins over `E-ITER-WRITE-DRIFT` when both hold | not a stop; outcome partial | 1 |
+| `E-ITER-WRITE-DRIFT` | 11 | a value changed since planning, the issue is already approved or its approval cannot be read, or the read-back shows a value that is neither the planned one nor the old one, and nothing failed or is unsettled | not a stop; outcome partial | 1 |
+| `E-ITER-WATCH-NOT-READY` | 11 | ready-check lists a story this run approved that the watcher would skip, or that has an open blocker or a blocker list that could not be read | not a stop; outcome partial | 1 |
 
 ## Will Do
 
 - Read the team file and live GitHub, and record every fact in the run folder.
 - Start one `iterplan-worker` per job and read only the stub it filled.
 - Let the checker verbs, not the session, decide whether a wave ended.
-- Record every person's ruling as an appended row with their own words.
+- Record every ruling as an appended row, with the approver's own words where the rule needs the approver.
 - Build the approval brief from run files and show it with the plan code.
-- After a yes, write the approved rows with `apply --approved`, read each back, and run `ready-check` to see that the watcher would start every approved story.
+- After a yes, and a `live` read later than the approval (which `apply --approved` requires, with a current write plan), write the approved rows with `apply --approved` (it also refuses a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded), read each back, and run `ready-check`, which judges the stories this run approved against what it can read of the watcher's rules (the watcher's own settings on each owner's machine are not read).
 - End each wait with one `DECISION NEEDED:` line.
-- Print the result block last on every stop.
+- Print the result block last on every stop, except a usage stop, a start as a worker and a wait.
 
 ## Will Not Do
 
-- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names), or write to ClickUp or any other board.
+- Write to GitHub outside wave 11 (`apply --approved`), write over a value that is already set (except the Iteration a `move` ruling names and a login an `assignee-remove` ruling names; a Status of `Backlog` counts as not set), or write to ClickUp or any other board.
 - Run an Orca command, a git write or a pull request command.
 - Edit a worker's stub, a script, a hook or the team file.
-- Approve a plan, set `Approved` or answer a wait in the person's place.
+- Approve a plan or answer a wait in the person's place, or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval).
 - Start a worker for a wave whose preflight refused.
 - Name a person, repository, organization or branch in any file of the skill.
-- Run as a worker or read another session's run.
+- Run as a worker, or work on another session's run without `--take-over` (`--status` alone needs no run lock; sessions are told apart by the `--session` value, else `ITERPLAN_SESSION`, else the word `session`, so two sessions that give no id share one lock).
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
index a88c62f94..da55ab41f 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json
@@ -9,15 +9,15 @@
     },
     {
       "code": "E-ITER-RUN-NOT-FOUND",
-      "wave": "before 0",
-      "when": "a run id names no run folder",
-      "effect": "usage stop",
+      "wave": "any",
+      "when": "a run id or a `--run` folder names no run, the run has no `facts.json` or no readable `config.lock.json` (`status` does not raise it for those two: it writes its report without them), or a worker or `quiet` call is refused for its arguments (not a worker wave, a bad or reused id, no `--stub`, a missing stub or one written after the wave started or whose first line is not exactly `Status: incomplete`, a reused prompt file name, a path outside the run folder, or a `quiet` path that is not an existing file)",
+      "effect": "usage stop; a `status --stop` call that leaves out `--run`, or names an existing run, still prints the result block for it",
       "exit": 2
     },
     {
       "code": "E-ITER-USAGE",
       "wave": "any",
-      "when": "a usage error: an unknown verb, a missing or unknown flag, or a bad flag value",
+      "when": "a usage error: no verb or a first word that starts with a dash, an unknown verb, a missing or unknown flag, or a bad flag value; a key or table refusal prints this code too, with exit 1",
       "effect": "usage stop; no result block",
       "exit": 2
     },
@@ -30,29 +30,29 @@
     },
     {
       "code": "E-ITER-CONFIG-INVALID",
-      "wave": "0",
-      "when": "the team file breaks a rule; the key path is named",
+      "wave": "any",
+      "when": "the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`, an amend changes a key the run cannot take in, a `branches` map sits beside an identity file or an identity file is malformed (both only for a repository that is in scope), or the run's saved copy of the team file (`config.lock.json`) no longer passes the rules when any verb after intake reads it",
       "effect": "stop",
       "exit": 2
     },
     {
       "code": "E-ITER-GH-AUTH",
       "wave": "0",
-      "when": "gh is not signed in or lacks a scope",
+      "when": "`gh auth status` fails: gh is not signed in, is missing or timed out (no token scope is checked)",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-WRITER",
       "wave": "0, 11",
-      "when": "the gh login is not the configured writer",
+      "when": "the gh login is not the configured writer, or, at the `Approved` write, the writer's person is not the approver (inside an `apply` row either is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`; the approver case is only ever journaled that way, never a verb stop)",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-REPO-REFUSED",
-      "wave": "0, 11",
-      "when": "a repository is not one the config names, or at wave 11 the configured Project is not the one intake recorded",
+      "wave": "any",
+      "when": "the gh wrapper refuses a call (a repository the config does not name, a command or a write this skill does not use; inside an `apply` row it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`), a repository is not owned by the configured organization (compared without regard to letter case) or is the fork parent of another, or at wave 11 the configured Project is not the one intake recorded",
       "effect": "stop",
       "exit": 4
     },
@@ -65,15 +65,15 @@
     },
     {
       "code": "E-ITER-REPO-RENAMED",
-      "wave": "0, 10, 11",
-      "when": "a repository's node id no longer matches its name",
+      "wave": "0",
+      "when": "a repository's live full name differs from the configured one (compared without regard to letter case), or its node id differs from the one the run recorded",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-PROJECT-FIELD",
-      "wave": "0",
-      "when": "a Project field or option the config names is missing",
+      "wave": "0, 11",
+      "when": "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field (a missing Status, Pipeline or Approved name only makes a repository not watcher-ready)",
       "effect": "stop",
       "exit": 2
     },
@@ -87,28 +87,28 @@
     {
       "code": "E-ITER-ROLE-UNRESOLVED",
       "wave": "0",
-      "when": "a branch role has no identity file entry and no ruling",
+      "when": "a branch role the plan needs (`daily` for each in-scope repository, and the handoff roles for the handoff-home repository) has no identity file entry, no team file `branches` entry (counted only when the repository has no identity file) and no ruling",
       "effect": "wait for the approver (branch-role ruling)",
       "exit": 5
     },
     {
       "code": "E-ITER-NO-REVIEW-ENGINE",
       "wave": "0",
-      "when": "superclaude review merge, ledger or fixcheck is not available",
+      "when": "`superclaude --version` does not run, or superclaude review merge, ledger or fixcheck is not available",
       "effect": "stop before any worker starts",
       "exit": 2
     },
     {
       "code": "E-ITER-RUN-LOCKED",
       "wave": "any",
-      "when": "another session holds the run lock",
+      "when": "another session holds the run lock, the run has no lock, or a new run folder name already exists (`status` takes no lock; `status --final` is refused only while another session holds it and the run is not stopped)",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-GH-READ",
       "wave": "any",
-      "when": "a GitHub read failed three times",
+      "when": "a GitHub read failed three times (the reads of people access, approver list files, the blocked-by list and the trigger label time are recorded as `unknown` instead and do not stop the run), unless the caller changes it: a wave 0 read of a repository itself is `E-ITER-REPO-UNREADABLE`, `status` writes any read failure into its report and exits 0, and inside an `apply` row it is journaled `failed`; a read answer has no Date header (only inside an `apply` row at wave 11, where it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`); or the field values of a board item spill onto a second page (`pull` and `live` then print this code with exit 1)",
       "effect": "stop",
       "exit": 3
     },
@@ -121,44 +121,44 @@
     },
     {
       "code": "E-ITER-SNAPSHOT-COUNT",
-      "wave": "1",
-      "when": "the second live count does not match the snapshot",
+      "wave": "1, 2, 10 (`status`, any wave)",
+      "when": "the second live count does not match the snapshot, or the board items read differ from the Project's own total (both after one re-pull; `status` writes this into its report and exits 0), a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none, `carryover` finds the board read incomplete, or `ongoing` writes a row count that differs from the open in-scope issues",
       "effect": "check failed",
       "exit": 1
     },
     {
       "code": "E-ITER-OVERWRITE-REFUSED",
-      "wave": "1-4, 9, R",
-      "when": "a run file was changed outside its one writer, or an installed file hash changed",
+      "wave": "any",
+      "when": "a run file was changed, or a new file appeared, outside its one writer during a worker wave, a stub a worker started would be overwritten without `--rebuild`, or an installed file hash changed (this last stop marks the run stopped, and a later verb that holds the lock of a stopped run gets this code too; `status` does not)",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-WORKER-STALLED",
-      "wave": "2-4, 9, R",
-      "when": "a replacement worker also failed, or the guard preflight refused",
+      "wave": "2-4, 9, 10 (`brief`), and any wave for `worker --take-over`",
+      "when": "a replacement worker also failed, a stub was already replaced once, an end check finds no start record for its wave, the guard preflight refused, or no `HOME` is set when a worker is started, end-checked or taken over, or when `brief` reads the model list",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-CYCLE",
       "wave": "3",
-      "when": "the dependency graph has a cycle",
+      "when": "`check buckets` finds a cycle among the Dependencies edges of kind hard, partial, completion or planned-order (conditional and after-state edges are not followed)",
       "effect": "not a stop; fix the input and rerun",
       "exit": 1
     },
     {
       "code": "E-ITER-THEME-TOO-LARGE",
       "wave": "3",
-      "when": "a theme exceeds the size limit",
+      "when": "`check buckets` finds a theme (or a part of one) that holds more issues than `link_slice_size` of `data/thresholds.json`",
       "effect": "not a stop; fix the input and rerun",
       "exit": 1
     },
     {
       "code": "E-ITER-REVIEW-CAP",
-      "wave": "4, 9, R, 10-12",
+      "wave": "4, 9, 10, 11",
       "when": "the ledger holds 3 rounds or ended ESCALATE (`prepare qa`), or a safety, data-loss, missing-requirement or unreadable row is unresolved (`brief`, `ruling approve`, `apply --approved`)",
-      "effect": "wait for the approver",
+      "effect": "wait for the approver (an unresolved strict row is fixed by a new round, never accepted)",
       "exit": 5
     },
     {
@@ -171,42 +171,42 @@
     {
       "code": "E-ITER-ROUTE-MISSING",
       "wave": "7, 8",
-      "when": "a handoff needs a route and has none",
+      "when": "a handoff needs a route and has none (no code raises it in this version)",
       "effect": "not a stop; fix the input and rerun",
       "exit": 1
     },
     {
       "code": "E-ITER-HAND-EDIT",
       "wave": "8",
-      "when": "a hand edit inside a fenced body",
+      "when": "a hand edit inside a fenced body (no code raises it in this version)",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-HAND-EDIT-UNVERIFIED",
       "wave": "8",
-      "when": "a published copy could not be read to verify hand edits",
+      "when": "a published copy could not be read to verify hand edits (no code raises it in this version)",
       "effect": "stop",
       "exit": 3
     },
     {
       "code": "E-ITER-LIVE-DRIFT",
-      "wave": "10, 11",
-      "when": "a live value differs from the plan",
+      "wave": "10",
+      "when": "`live` finds a value that differs from the previous live read (the snapshot on the first read), a planned key that is not in the earlier read (unless a `move` ruling just added it), or an in-scope issue opened since the snapshot",
       "effect": "not a stop; `live` exits 1, and inside apply a changed value is a drift row (E-ITER-WRITE-DRIFT)",
       "exit": 1
     },
     {
       "code": "E-ITER-LIVE-STALE",
-      "wave": "10, 11",
-      "when": "the live read or apply-plan.tsv is older than the last build or ruling, or at wave 11 the newest live read is not later than the approval",
+      "wave": "9-11",
+      "when": "there is no live read, the map or the rulings changed after the newest live read, `apply-plan.tsv` is missing, was edited by hand or no longer matches what the last ok `plan-writes` read (a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale), a newer live read is not among the files `plan-writes` read (also in `prepare qa --target plan`, wave 9), `brief` builds plan rows that differ from the file, or at wave 11 the newest live read is not later than the approval",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-REVIEW-STALE",
       "wave": "10",
-      "when": "the review hashes differ from the current plan hash",
+      "when": "`brief` or `ruling approve` finds the plan review has not run, has not passed, or went stale after a PASS, or ended at its cap with no open Decision row to accept; `ruling approve` also refuses when the approval line does not name every open Decision row of a plan review at its cap",
       "effect": "stop",
       "exit": 4
     },
@@ -220,49 +220,49 @@
     {
       "code": "E-ITER-APPROVAL-REFUSED",
       "wave": "10",
-      "when": "the approval line is not the exact line",
+      "when": "the approval line is not the exact line (a `without` or `accept-findings` part with a bad list, or extra words after the allowed parts), names another run, comes through a relay without a name or with `--relayed-by` on the chat channel, has an `--at` that is not ISO 8601, or names an `accept-findings` token that is not an open Decision row at its cap",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-APPROVAL-STALE",
-      "wave": "10-12",
-      "when": "the approval no longer matches the plan hash",
+      "wave": "10, 11",
+      "when": "the approval no longer matches the plan hash, `ruling approve` is given a line with an old plan code, or `approval-brief.md` is missing or was built for another plan code",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-NOT-APPROVED",
       "wave": "11",
-      "when": "no approval row is recorded under the id given to `apply --approved`",
+      "when": "no approval row is recorded under the id given to `apply --approved` (inside an `apply` row the guard can also give it, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`)",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-KIND-NOT-APPROVED",
       "wave": "11",
-      "when": "the plan holds a write kind this version does not run (a blocked-by kind)",
+      "when": "the plan holds a write kind this version does not run (a blocked-by kind) (inside an `apply` row the guard can also give it when the approval line drops `approved`, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`)",
       "effect": "stop",
       "exit": 4
     },
     {
       "code": "E-ITER-WRITE-FAILED",
       "wave": "11",
-      "when": "a write, a read-back or the count rule failed, or the guard refused `approved`",
+      "when": "a write, a read-back or the count rule failed, a read failed inside a row, the trigger label, board item, target iteration or Project option a row needs does not exist, a row it requires failed, ended in drift or never ran, an action is left unsettled (its last state is `intent`), or the guard refused `approved`; it wins over `E-ITER-WRITE-DRIFT` when both hold",
       "effect": "not a stop; outcome partial",
       "exit": 1
     },
     {
       "code": "E-ITER-WRITE-DRIFT",
       "wave": "11",
-      "when": "a value changed since planning, or the read-back shows another value",
+      "when": "a value changed since planning, the issue is already approved or its approval cannot be read, or the read-back shows a value that is neither the planned one nor the old one, and nothing failed or is unsettled",
       "effect": "not a stop; outcome partial",
       "exit": 1
     },
     {
       "code": "E-ITER-WATCH-NOT-READY",
       "wave": "11",
-      "when": "ready-check lists a story this run approved that the watcher would skip",
+      "when": "ready-check lists a story this run approved that the watcher would skip, or that has an open blocker or a blocker list that could not be read",
       "effect": "not a stop; outcome partial",
       "exit": 1
     }
diff --git a/tests/commands/test_iteration_plan_command.py b/tests/commands/test_iteration_plan_command.py
index 5e6ee0aa8..9a3173766 100644
--- a/tests/commands/test_iteration_plan_command.py
+++ b/tests/commands/test_iteration_plan_command.py
@@ -581,3 +581,71 @@ def test_a_missing_never_a_worker_line_fails():
 def test_a_frontmatter_that_does_not_open_with_dashes_fails():
     with pytest.raises(AssertionError, match="open with"):
         check_frontmatter(_command().replace("---\n", "--\n", 1))
+
+
+# -- the sentences the I-2d drift sweep corrected: each is pinned in the command and in the user guide --------------
+
+
+GUIDE = ROOT / "docs/user-guide/commands.md"
+CORRECTED_SENTENCES = [
+    "puts the stub of each job still started back to what the driver wrote when the wave backup holds it (it starts nothing; with no `HOME` set it moves the lock and then stops with `E-ITER-WORKER-STALLED` before any stub is restored)",
+    "writes a new `status/<stamp>.md` in the run folder and takes the group and other permission bits off the folder, and writes nothing to GitHub",
+    "a relative `run_root` is taken from the folder the command runs in",
+    "the edited team file recorded in the run (not another file) into the run; a change to `schema`, `organization`, `project_number`, `iteration_field` or `run_root`, or to the repositories other than a `watched` switch, is refused with `E-ITER-CONFIG-INVALID` (start a new run)",
+    "a run closed with `status --final`, or stopped by an installed-file change (the worker agent, its guard, the `scripts/`, `data/` or `templates/` folder of the skill or the team file found changed at the start or the end of a worker wave, so also a change made between two waves; `--amend-config` moves the baseline of the team file), is not continued or taken over (start a new run)",
+    "one judgment card per open issue of an in-scope repository",
+    "an edit that changes no value (spacing, key order) loads nothing and moves no baseline, so the next worker wave stops the run; without the flag, `intake --run` refuses an edited team file with `E-ITER-CONFIG-INVALID`",
+    "(once the plan files of waves 1 to 6 exist; a failed read is written into the report and does not fail the call)",
+    "the first iteration that starts after today (today in the team file's `time_zone`)",
+    "its exact, case-sensitive title among the active and completed iterations; with none that starts after today, or no title that matches, the run stops with `E-ITER-NO-ITERATION`",
+    "so two sessions that give no id share one lock",
+    "and a folder that already exists is refused with `E-ITER-RUN-LOCKED`",
+    "a `live` read later than the approval",
+]
+COMMAND_ONLY_SENTENCES = [
+    "a Status of `Backlog` counts as not set",
+    "or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval)",
+    "except a usage stop, a start as a worker and a wait",
+    "(it also refuses a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded)",
+]
+GUIDE_ONLY_SENTENCES = [
+    "which may be followed by `without <kind>[,<kind>]` (drops write kinds), `no-publish` and `accept-findings <target>:<ledger id>[,...]` (only an open Decision row of a links or plan review that is at its cap; at the cap the line must name every open Decision row), in that order; it comes by chat or through a relay that names the coordinator",
+    "report the links between issues, and a fresh reviewer checks those links against live GitHub (up to three rounds). The session then selects and assigns the stories",
+    "(and, during a worker wave, pointer files under `~/.local/state/superclaude/iteration-plan/pointers`)",
+    "(not after a usage stop, a start as a worker or a wait)",
+    "or under `~/.local/state/superclaude/iteration-plan/runs` when the file names none) with the run record",
+    "an unresolved Missing, Safety, Data-loss or unreadable review row (as a wait), an account that is not the configured writer and a Project other than the one intake recorded",
+]
+
+
+def check_corrected_sentences(command: str, guide: str) -> None:
+    section = guide.split("### `/sc:iteration-plan` - Plan the Next Iteration", 1)[1]
+    section = section.split("\n### ", 1)[0]
+    for sentence in CORRECTED_SENTENCES:
+        assert sentence in command, f"the command no longer states `{sentence}`"
+        assert sentence in section, f"the user guide no longer states `{sentence}`"
+    for sentence in COMMAND_ONLY_SENTENCES:
+        assert sentence in command, f"the command no longer states `{sentence}`"
+    for sentence in GUIDE_ONLY_SENTENCES:
+        assert sentence in guide, f"the user guide no longer states `{sentence}`"
+    assert "read-only report" not in command + section, "a status report called read-only"
+
+
+def test_the_corrected_sentences_are_in_the_command_and_the_user_guide():
+    check_corrected_sentences(
+        COMMAND.read_text(encoding="utf-8"), GUIDE.read_text(encoding="utf-8")
+    )
+
+
+@pytest.mark.parametrize("sentence", CORRECTED_SENTENCES + COMMAND_ONLY_SENTENCES)
+def test_a_corrected_sentence_dropped_from_the_command_fails(sentence):
+    command = COMMAND.read_text(encoding="utf-8").replace(sentence, "x", 1)
+    with pytest.raises(AssertionError, match="the command no longer states"):
+        check_corrected_sentences(command, GUIDE.read_text(encoding="utf-8"))
+
+
+@pytest.mark.parametrize("sentence", CORRECTED_SENTENCES + GUIDE_ONLY_SENTENCES)
+def test_a_corrected_sentence_dropped_from_the_user_guide_fails(sentence):
+    guide = GUIDE.read_text(encoding="utf-8").replace(sentence, "x", 1)
+    with pytest.raises(AssertionError, match="the user guide no longer states"):
+        check_corrected_sentences(COMMAND.read_text(encoding="utf-8"), guide)
diff --git a/tests/skills/test_iteration_plan_protocol.py b/tests/skills/test_iteration_plan_protocol.py
index 375d2c962..0b0526cc3 100644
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
@@ -829,9 +853,9 @@ REF_PHRASES: dict[str, list[str]] = {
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
@@ -893,7 +917,7 @@ REF_PHRASES: dict[str, list[str]] = {
         "the printed line carries the number of differences and the first one (`drift`, `first`); the full list is in the receipt and in `live/<stamp>.json`",
         "An unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row, of the plan review or of the links review, gives `E-ITER-REVIEW-CAP`",
         "a row counts as unresolved in any status but `resolved`",
-        "It refuses a stale live read first (`E-ITER-LIVE-STALE`, exit 4)",
+        "It refuses a stale live read or a stale write plan first (`E-ITER-LIVE-STALE`, exit 4: no successful `plan-writes` receipt, an input changed since it, a newer live read than the one it used, or an `apply-plan.tsv` edited by hand)",
         "After those checks it refuses an `apply-plan.tsv` that differs from what a fresh plan gives (`E-ITER-LIVE-STALE`, exit 4)",
         "(a changed map also changes the plan code, so a line written for the old code gets `E-ITER-APPROVAL-STALE` first)",
         "when `iteration` is switched off, a story with a `move` ruling gets no row at all",
@@ -918,13 +942,20 @@ REF_PHRASES: dict[str, list[str]] = {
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
         "This holds for the first repeat only: an earlier run's `approved` row that was itself settled as `already-correct` is not `verified`, so on a third and later `apply --approved` the story's `trigger-label`, `pipeline` and `status` rows and its `approved` row read as `drift` (the issue is already approved), the call exits 1 with `E-ITER-WRITE-DRIFT` and wave 11 does not end",
     ],
     "return-contract.md": [
@@ -939,23 +970,34 @@ REF_PHRASES: dict[str, list[str]] = {
         "`status --stop <E-ITER code>` prints the block for a stop and exits 0",
         "the block then has `run`, `wave` and `plan` null, board counts of zero, no escalation and the `next` text `fix the cause the message names, then run the command again`",
         "the `next` text of a stop is `fix the cause the message names, then resume`, except for `E-ITER-OVERWRITE-REFUSED`, where it is `reinstall the skill if a file changed, then start a new run with intake`",
-        "The result line of `status` carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next`",
-        "an unended wave 10 is listed as the approval wait",
-        "each unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
+        "The result line of `status` with a run carries `run`, `dir`, `outcome`, `wave`, `plan`, `report`, `final` and `next` (`status --stop` with no run carries only `outcome` and `stop`)",
+        "only when the run lock exists (a run with none was already closed: no flip and no ClickUp line)",
+        "a stale or unended wave 10 is listed as the approval wait",
+        "(a first stale or unended wave 8 or 12 is not listed;",
+        "(leave `--run` out for a stop before any run, with `--stop` and without `--final`:",
+        "Between them, in this order, come: one sentence naming every unresolved `safety`, `data-loss`, `missing-requirement` or unreadable review row of the plan or links review; one entry for each failed, interrupted (`intent`), drifted or restricted write of the apply journal, with its one next step; each story the watcher would skip, from `ready-check.md`; and the board counts, when any of `closed`, `restricted` or `mismatches` is not zero",
         "`verified` counts as written, `already-correct` as unchanged, `skipped-closed` as closed, `restricted` as restricted, and `drift` and `failed` both as mismatches; `left-alone` and `intent` count nowhere",
         "(once, whatever `clickup_skill` holds and whether or not that skill is installed, and only when the run lock exists)",
     ],
     "refresh.md": [
         "`pull --refresh` and `pairs --new` need `--run`",
-        "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not)",
-        "a run that an installed-file change stopped is not resumed, start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`",
-        "An issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
+        "A run closed with `status --final` has no run lock, and the verbs that work on the plan need it (`status` does not, except that `status --final` is refused with `E-ITER-RUN-LOCKED` while another session holds the lock, unless the run is stopped)",
+        "a run that an installed-file change stopped is not resumed (every verb that holds the lock gives `E-ITER-OVERWRITE-REFUSED`, exit 4), start a new run, and a run another session holds needs `worker --take-over` first, else the first verb that works on the plan gives `E-ITER-RUN-LOCKED`; the take-over also abandons every worker job still started and puts its stub back to the version the driver wrote when the wave backup holds it, and a run with no lock cannot be taken over",
+        "every later wave that has a receipt is stale with the first one; the run resumes at the first stale or unfinished wave, whichever comes first",
+        "`live` compares GitHub now with its baseline `live/plan-facts.tsv` (the wave 1 snapshot when that file does not exist yet) and exits 1 on a difference",
+        "(without it: `E-ITER-SNAPSHOT-COUNT`, exit 1, \"run pull first\")",
+        "(`manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv`, `plan/themes.tsv`; not the work map of wave 7); without one of those it exits 1 with a message and no error code",
+        "The baseline holds the newest values after every call that reads GitHub, also after one that exits 1 on a difference (a call that stops before the read leaves it as it was), so a second `live` does not report the same difference again",
+        "Wave R has no end check of its own and no wave line in `record.md` (the ordinary line a call adds is not one)",
+        "An open issue of an in-scope repository that was opened since the snapshot is compared with the wave 1 `keys.tsv` every time, so it is reported on every `live` until `pull` is run again",
+        "but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt",
     ],
     "handoffs.md": [
         "`prepare qa --target handoffs` and `check qa --target handoffs` also print the not-built line and exit 2",
         "its files are covered the same way, so the plan code then changes",
-        "The hash already covers the fenced body of every file under `handoff/` in this version, so a file put there by hand changes the plan code, and no verb of this version makes one",
-        "but only with a `--run` this session holds (without `--run` they give `E-ITER-USAGE`, exit 2; with a run another session holds, `E-ITER-RUN-LOCKED`, exit 4); they add a line to `record.md` and a receipt, and never the wave 8 line",
+        "The hash already covers the fenced body of every file under `handoff/` in this version (the lines after a line holding `BUILT-START` up to the next line holding `BUILT-END`, or to the end of the file when none follows; a file whose name starts with `.tmp-` is left out, and a file with no such lines still counts through its path), so a file put there by hand changes the plan code, and no verb of this version makes one",
+        "but only with a `--run` this session holds that is not stopped (without `--run` or without `--target` they give `E-ITER-USAGE`, exit 2; a `--run` that is not a run gives `E-ITER-RUN-NOT-FOUND`, exit 2; a run another session holds, or a run with no lock, gives `E-ITER-RUN-LOCKED`, exit 4; a stopped run gives the code of its stop, exit 4, with no not-built line, no record line and no receipt); they add a line to `record.md` and a receipt, and never the wave 8 line",
+        "(a run that is missing, held by another session, without a lock or stopped is skipped with no error and no line)",
         "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
     ],
     "publish.md": [
@@ -964,6 +1006,9 @@ REF_PHRASES: dict[str, list[str]] = {
         "`intake` writes that line into a new run's `record.md`, and `intake --run` adds it to an older run's, so the wave ends and wave 13 reports it without any call of `publish-prep`",
         "while the run is not stopped (a stopped run reports `stopped` and lists no escalation)",
         "that is, no folder inside `publish/`",
+        "the verb appends it (a stopped run gets no line)",
+        "Once `record.md` holds the wave 12 line, wave 13 reports `outcome: partial`",
+        "What gates that call is not stated in this version: the approval line may carry `no-publish` (after any `without` part and before any `accept-findings` part), which the approval row records as `no_publish` (`yes`, else `no`), and nothing reads that value yet",
     ],
     "dependencies.md": [
         "a `partial` line needs its scope and a `conditional` line needs its condition",
@@ -1063,6 +1108,114 @@ SKILL_PHRASES: list[str] = [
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
+    "a repository's live full name differs from the configured one (compared without regard to letter case), or its node id differs from the one the run recorded",
+    "a repository is not owned by the configured organization (compared without regard to letter case)",
+    "(`status` does not raise it for those two: it writes its report without them)",
+    "(both only for a repository that is in scope)",
+    "(the reads of people access, approver list files, the blocked-by list and the trigger label time are recorded as `unknown` instead and do not stop the run)",
+    "a read answer has no Date header (only inside an `apply` row at wave 11, where it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`)",
+    "but `apply --approved` then compares it with a time that has one and ends with an uncaught error and no `ITERPLAN` line, so give the offset",
+    "(and the run root folder when it is missing, and, during a worker wave, pointer files under `~/.local/state/superclaude/iteration-plan/pointers`)",
+    "the gh login is the configured writer, repositories read (owner, name and fork parent checked), the Project and its Iteration field resolved, an Iteration picked",
+    "and the board items read equal to the Project's own total",
+    "every theme in one feature and within `link_slice_size` of `data/thresholds.json`, every dependency edge with its evidence (a `partial` edge with its scope, a `conditional` edge with its condition), no cycle, and the buckets file quiet and flipped to `Status: complete`",
+    "with none, the approval or the config must have taken every row out of the run",
+    "the configured Project does not resolve, or its Iteration field is missing or is not an iteration field",
+    "the gh wrapper refuses a call (a repository the config does not name, a command or a write this skill does not use; inside an `apply` row it is journaled `failed` and the verb exits 1 with `E-ITER-WRITE-FAILED`)",
+    "or a worker or `quiet` call is refused for its arguments (not a worker wave, a bad or reused id, no `--stub`, a missing stub or one written after the wave started or whose first line is not exactly `Status: incomplete`, a reused prompt file name, a path outside the run folder, or a `quiet` path that is not an existing file)",
+    "the team file breaks a rule (the message states the rule broken), the team file changed since the run was made and `intake --run` is called without `--amend`",
+    "or the run's saved copy of the team file (`config.lock.json`) no longer passes the rules when any verb after intake reads it",
+    "| `E-ITER-CONFIG-INVALID` | any |",
+    "a usage error: no verb or a first word that starts with a dash, an unknown verb",
+    "or, at the `Approved` write, the writer's person is not the approver (inside an `apply` row either is journaled `failed`",
+    "or the field values of a board item spill onto a second page (`pull` and `live` then print this code with exit 1)",
+    "unless the caller changes it: a wave 0 read of a repository itself is `E-ITER-REPO-UNREADABLE`, `status` writes any read failure into its report and exits 0, and inside an `apply` row it is journaled `failed`",
+    "or the board items read differ from the Project's own total (both after one re-pull; `status` writes this into its report and exits 0)",
+    "| `E-ITER-SNAPSHOT-COUNT` | 1, 2, 10 (`status`, any wave) |",
+    "a run file was changed, or a new file appeared, outside its one writer during a worker wave",
+    "(this last stop marks the run stopped, and a later verb that holds the lock of a stopped run gets this code too; `status` does not)",
+    "a stub was already replaced once, an end check finds no start record for its wave, the guard preflight refused, or no `HOME` is set when a worker is started, end-checked or taken over, or when `brief` reads the model list",
+    "| `E-ITER-WORKER-STALLED` | 2-4, 9, 10 (`brief`), and any wave for `worker --take-over` |",
+    "usage stop; a `status --stop` call that leaves out `--run`, or names an existing run, still prints the result block for it",
+    "a planned key that is not in the earlier read (unless a `move` ruling just added it)",
+    "a read failed inside a row, the trigger label, board item, target iteration or Project option a row needs does not exist, a row it requires failed, ended in drift or never ran",
+    "the issue is already approved or its approval cannot be read, or the read-back shows",
+    "(inside an `apply` row the guard can also give it, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`)",
+    "(inside an `apply` row the guard can also give it when the approval line drops `approved`, journaled `failed`; the verb then exits 1 with `E-ITER-WRITE-FAILED`)",
+    "(a `without` or `accept-findings` part with a bad list, or extra words after the allowed parts)",
+    "wait for the approver (an unresolved strict row is fixed by a new round, never accepted)",
+    "`check buckets` finds a cycle among the Dependencies edges of kind hard, partial, completion or planned-order (conditional and after-state edges are not followed)",
+    "| `E-ITER-REVIEW-CAP` | 4, 9, 10, 11 |",
+    "| `E-ITER-LIVE-DRIFT` | 10 |",
+    "`live` finds a value that differs from the previous live read (the snapshot on the first read)",
+    "or an in-scope issue opened since the snapshot",
+    "`apply-plan.tsv` is missing, was edited by hand or no longer matches what the last ok `plan-writes` read (a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale), a newer live read is not among the files `plan-writes` read",
+    "`brief` builds plan rows that differ from the file",
+    "`ruling approve` is given a line with an old plan code",
+    "an action is left unsettled (its last state is `intent`), or the guard refused `approved`; it wins over `E-ITER-WRITE-DRIFT` when both hold",
+    "or the read-back shows a value that is neither the planned one nor the old one, and nothing failed or is unsettled",
+    "or that has an open blocker or a blocker list that could not be read",
+    "has no handler (`prepare place`, `build handoffs`, `check handoffs`, `publish-prep`, `prs`)",
+    "the not-built forms of built verbs (`pull --refresh`, `pairs --new`, and `--target handoffs` or `--target refresh` of `prepare qa` and `check qa`) print `run=` and `dir=` after it",
+    "that Python's `datetime.fromisoformat` reads (a trailing `Z` counts as UTC; a time with no UTC offset passes this check",
+    "so a change to any of them hides an earlier PASS and the last verdict reads as none",
+    "the newest `apply --approved` that recorded an approval (a later refused attempt does not count)",
+    "(that test applies only when a journal exists;",
+    "(the branch role wait first prints one explanation line for each unresolved role)",
+    "or set `Approved` other than through `apply --approved` after the approver's recorded line (its guard checks the account and the writer's role, then the approval)",
+    "except a usage stop, a start as a worker and a wait",
+    "so two sessions that give no id share one lock",
+    "and `ready-check`, which reads GitHub only |",
+    "| `E-ITER-RUN-NOT-FOUND` | any |",
+    "| `E-ITER-REPO-REFUSED` | any |",
+    "| `E-ITER-REPO-RENAMED` | 0 |",
+    "| `E-ITER-PROJECT-FIELD` | 0, 11 |",
+    "| `E-ITER-OVERWRITE-REFUSED` | any |",
+    "| `E-ITER-LIVE-STALE` | 9-11 |",
+    "| `E-ITER-APPROVAL-STALE` | 10, 11 |",
+    "| `E-ITER-WRITER` | 0, 11 |",
+    "| `E-ITER-GH-READ` | any |",
+    "| `E-ITER-RUN-LOCKED` | any |",
+    "the map or the rulings changed after the newest live read",
+    "(`status` takes no lock; `status --final` is refused only while another session holds it and the run is not stopped)",
+    "a branch role the plan needs (`daily` for each in-scope repository, and the handoff roles for the handoff-home repository)",
+    "the approver case is only ever journaled that way, never a verb stop",
+    "a `partial` edge with its scope, a `conditional` edge with its condition",
+    "`ruling list` prints one row per ruling before it",
+    "whose first line is not exactly `Status: incomplete`",
+    "ended in drift or never ran",
+    "a rebuild that leaves the same bytes is not stale; with no ok `plan-writes` receipt it is stale",
+    "(it also refuses a plan that changed since the approval, an unresolved Missing, Safety, Data-loss or unreadable review row as a wait, an account that is not the configured writer and a Project other than the one intake recorded)",
+    "holds more issues than `link_slice_size` of `data/thresholds.json`",
+    "and a `live` read later than the approval (which `apply --approved` requires, with a current write plan)",
+    "no team file `branches` entry (counted only when the repository has no identity file) and no ruling",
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
## SKILL.md, data/error-codes.json, the command and the user guide (Task 15)

Code read: every raise site of each of the 38 codes in `scripts/iterplan.py` and `scripts/lib/*.py` (the whole function around each raise site and the callers that catch it), and for the sentences `scripts/iterplan.py` (`_main`, the argument parser and every verb the text names), `scripts/lib/state.py`, `config.py`, `intake.py`, `closeout.py`, `review.py`, `qa.py`, `apply.py`, `writeplan.py`, `live.py`, `rulings.py`, `workers.py`, `gh.py`, `themes.py`, `snapshot.py`, `brief.py`, `data/*.json`.

Verification rows owned: B12 (the waves and causes of `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-GH-AUTH`, `E-ITER-USAGE`): held, fixed. B13 (`SKILL.md:15, 50, 179` and the command: "a value already set is never overwritten" and the Status over `Backlog`): held, fixed. B16 (`status --run` stdout carries `wave=` and `next=`, the resume sentence is in `status/<stamp>.md`, the block is printed for a plain `status --run`): held, fixed. The user guide Output line names the default run root: fixed. IA-D2 (the two skill defaults come from `config.py`): held, fixed. IA-D4 and IA-D7 (`--status` writes `status/<stamp>.md` and tightens permissions, so not read-only): held, fixed. IA-D11 to IA-D23 (the wave and when cells of ten error rows, the review cap bullet naming `apply --approved`, the `ruling approve` bullet's refusals): held, fixed. IA-D36 (the preflight refusals, `--take-over` putting jobs back to stubs): held, fixed. Text lines are the lines of the file before the fix of that read.

The text was read by four independent readers in each round (a new agent each time): the error table rows 1 to 17, the error table rows 18 to 38, the other `SKILL.md` sentences and cells, and the command with the user guide section. Four readers because the file holds 38 table rows and about 60 sentences; each part was read by one agent.

Disagreements reported by read 1: table 1 to 17: 6, table 18 to 38: 9, sentences: 4, command and guide: 12 (31 in all). By read 2: 6, 7, 6 and 5 (24 in all). By read 3: 7, 4, 3 and 7 (21 in all). Three reads, the cap. Every disagreement was re-read at its code line by me; all held except the ones listed below as not changed.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | `E-ITER-CONFIG-INVALID` wave | `iterplan.py:190-204`, `config.py:90` | wave 0 only | the saved copy `config.lock.json` is validated by every verb after intake, and `ConfigError` is not caught there | wave `any`, cause added |
| 1 | `E-ITER-GH-READ` when, exit | `gh.py:380-382`, `snapshot.py:184-192`, `iterplan.py:685-694, 1750-1756`, `apply.py:395-402`, `closeout.py:382-401` | a read failed three times, exit 3 | also a missing Date header and a board item cut off after one page; `pull` and `live` turn the cut-off case into exit 1, `status` writes the failure into its report and exits 0, an `apply` row journals `failed` | causes and the caller conversions added |
| 1 | `E-ITER-WRITER`, `E-ITER-REPO-REFUSED` | `gh.py:671-672`, `apply.py:395-402, 509-513` | stop | also the writer who is not the approver; inside an `apply` row both are journaled `failed` and the verb exits 1 | clauses added |
| 1 | `E-ITER-RUN-NOT-FOUND`, `E-ITER-USAGE` | `workers.py:323-326`, `iterplan.py:515-522, 365-374` | worker and `quiet` refusals listed in part; usage cases in part | no `--stub`, a `quiet` path that is not a file, no verb or a first word that starts with a dash | causes added |
| 1 | `E-ITER-SNAPSHOT-COUNT`, `OVERWRITE-REFUSED` | `snapshot.py:245-256`, `workers.py:511-536`, `state.py:695-705` | only the per-repository count; "a verb touches a run such a stop marked stopped" | also the board total; also a new file in a worker wave; only the installed-file stop marks the run stopped | causes added, scope of the stop made exact |
| 1 | `E-ITER-CYCLE`, `REVIEW-CAP`, `LIVE-DRIFT` | `themes.py:34-39, 174-178`, `qa.py:120-139`, `live.py:125-145` | any cycle; waves 4, 9, R, 10-12; waves 10 and 11 | only four edge kinds in `check buckets`; no raise site in R or 12; `live` only, against the previous live read, and a key missing from the earlier read | rows rewritten |
| 1 | `E-ITER-LIVE-STALE`, `APPROVAL-STALE`, `WRITE-FAILED`, `WRITE-DRIFT`, `WATCH-NOT-READY` | `qa.py:62-81`, `iterplan.py:2167-2175, 2274-2280`, `apply.py:1037-1056`, `readycheck.py:192-193` | older than the last build; two stale causes; failed or drift causes in part | a missing live read, a missing or hand-edited `apply-plan.tsv`, an old plan code on `ruling approve`; failed wins over drift and an unsettled action counts as failed; a story with an open blocker is not ready | rows rewritten |
| 1 | line 36, 49, 99, 101 | `iterplan.py:320-338, 2262`, `qa.py:89-103`, `state.py:869-911` | not-built verbs print only `message=`; `--at` is ISO 8601; wave 9 ends on a PASS; wave 11 ends on the newest `apply` | five verbs only; the check is `fromisoformat`; the ledger is named by a hash of the config slice, `plan-facts.tsv` and `keys.tsv`; a refused attempt does not count and the journal test applies only when a journal exists | sentences rewritten |
| 1 | command and guide A1 to A11 | `apply.py:60-95`, `intake.py:204-224`, `brief.py:449-520`, `workers.py:256-262`, `state.py:44-48` | `Approved` is never set; "the next iteration"; one fixed approval line; links review after the map; installed-file stop; run folder only; the block on every stop | the skill sets `Approved` through `apply --approved`; the first iteration that starts after today; optional `without`, `no-publish`, `accept-findings` parts and a relay; links review before the selection; the team file is in the stop; pointer files outside the run folder; no block after a usage stop, a start as a worker or a wait | sentences rewritten in the command, the guide and `SKILL.md` |
| 1 | not changed | `gh.py:137-144` | "Run ... a pull request command" (1d A12) | the wrapper allows `gh pr list` and `gh pr view` as reads, and nothing calls them | recorded, text kept: the sentence is about running one |
| 2 | `E-ITER-RUN-NOT-FOUND` effect, `E-ITER-REPO-RENAMED`, `E-ITER-GH-READ`, `E-ITER-CONFIG-INVALID` | `closeout.py:42, 65-72`, `intake.py:95-103, 333-352, 395-396, 437-438`, `snapshot.py:132-133`, `live.py:197-198` | "usage stop" read as no block; names "differ"; read failure always stops; identity file rules for every repository | `RUN-NOT-FOUND` prints a block through `status --stop`; names are compared without regard to letter case; four reads are recorded as `unknown`; identity file rules only for an in-scope repository; `status` raises neither missing-file cause | cells rewritten |
| 2 | `E-ITER-WORKER-STALLED`, `OVERWRITE-REFUSED`, `SNAPSHOT-COUNT`, `LIVE-DRIFT`, `WRITE-DRIFT`, `WRITE-FAILED`, `NOT-APPROVED`, `KIND-NOT-APPROVED`, `APPROVAL-REFUSED`, `REVIEW-CAP` | `workers.py:51-57, 330, 481, 604`, `state.py:716-723`, `closeout.py:378-401`, `live.py:135-138`, `apply.py:392, 489-499, 763-794`, `brief.py:482-519` | wave cell with R; "a later verb that touches a stopped run"; `status` absent; drift and failed causes in part; guard cases absent | wave 2-4, 9 and take-over; `status` takes no lock; `status` hits the count failure and exits 0; a planned key missing from the earlier read is drift; an unreadable approval is drift; six more causes end a row `failed`; the guard can give two more codes inside a row; three more approval line refusals; a strict row is fixed by a new round | cells rewritten |
| 2 | lines 49, 50, 90, 91, 93, 101 | `iterplan.py:2262`, `workers.py:60-68`, `intake.py:454-473`, `snapshot.py:245-246`, `themes.py:224-299`, `state.py:895-911` | `--at` passes; run folder only; wave 0, 1, 3 and 11 end cells | an offset-less time passes and then ends `apply --approved` with an uncaught error; pointer files and the run root folder are written; wave 0 also needs the writer login, owner, name, fork parent, Project and Iteration; wave 1 also the board total; wave 3 also the size limit, edge rules and the quiet file; wave 11 also accepts rows switched off in the config | cells and sentences rewritten |
| 2 | command and guide | `workers.py:256-262`, `state.py:663-678`, `apply.py:60-95`, `iterplan.py:929-934` | installed-file stop "during a worker wave"; two conditions of `apply --approved`; one card per issue; guide: no block after usage stop or wait | a change between two waves also stops the run, and the skill folder means `scripts/`, `data/` and `templates/`; four more refusals; cards only for open issues of an in-scope repository; also a start as a worker | sentences rewritten |
| 3 | `E-ITER-RUN-LOCKED`, `GH-READ`, `ROLE-UNRESOLVED`, `WRITER`, `RUN-NOT-FOUND` | `iterplan.py:2551`, `closeout.py:463-475`, `intake.py:89-94, 355-363, 374`, `branches.py:87-111`, `workers.py:347-348`, `iterplan.py:2525` | the lock refusal for every verb; read failure stops; roles for every repository; stop 4 for the approver case; "starting with"; `status --stop` prints a block | `status` takes no lock; the caller conversions; only the roles the plan needs; the approver case is only journaled; the first line must be exactly the text; `status --stop` with a missing `--run` prints no block | cells rewritten |
| 3 | `E-ITER-WORKER-STALLED`, `NOT-APPROVED`, `KIND-NOT-APPROVED`, `WRITE-FAILED`, `LIVE-STALE` | `workers.py:51-57`, `brief.py:99-123`, `apply.py:295-296, 384-393, 509-524`, `live.py:416-428`, `qa.py:62-81` | no `HOME` only for take-over; guard case without the exit; a required row that failed or never ran; "older than the last build" | `brief` at wave 10 and every worker verb raise it; the verb exits 1 with `E-ITER-WRITE-FAILED`; also a required row that ended in drift; hashes are compared, not times, and a rebuild with the same bytes is not stale | cells rewritten |
| 3 | lines 44, 93, 173 | `iterplan.py:494-503`, `themes.py:285-299`, `review.py:399-411` | one `ITERPLAN` line; every edge needs scope or condition; three review row kinds | `ruling list` prints one row per ruling first; a scope only for a `partial` edge and a condition only for a `conditional` edge; the unreadable row blocks too | sentences rewritten |
| 3 | command and guide | `review.py:267-309`, `intake.py:681-705`, `iterplan.py:576-585, 839-841`, `gh.py:667-682`, `brief.py:499-513` | three review row kinds; `--amend-config` moves the baseline; the edited file without the flag; take-over; `accept-findings`; the guard checks the approval first | the unreadable row too; an edit that changes no value loads nothing and moves no baseline; `intake --run` refuses an edited file without the flag; with no `HOME` the lock moves and then the call stops; only an open Decision row of a review at its cap, and the line must name every one; the account and the writer's role come first | sentences rewritten |

Fixes made after read 3 have no read after them (the cap of three reads).

Fixes made after the first QA review of this task (a model review that is not one of the independent reads; no independent read followed them): the wave cell of ten rows (`RUN-NOT-FOUND`, `REPO-REFUSED`, `REPO-RENAMED`, `PROJECT-FIELD`, `OVERWRITE-REFUSED`, `LIVE-STALE`, `APPROVAL-STALE`, `WRITER`, `GH-READ`, `RUN-LOCKED`) is now pinned by its own phrase, because a wave cell put back to its old value passed every test; the by-wave error list of both design copies (`docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, section 12) was patched for the rows whose waves or causes it stated differently (`RUN-NOT-FOUND`, `CONFIG-INVALID`, `WRITER`, `REPO-REFUSED`, `PROJECT-FIELD`, `USAGE`, `SNAPSHOT-COUNT`, `OVERWRITE-REFUSED`, `WORKER-STALLED`, `LIVE-STALE`); the default run root of the guide Output line is pinned; this line was written.

Left after the last read (notes only, not changed): the gate labels G1 to G14 of the Waves table have no code to compare with; `-h` prints help and exits 0 with no `ITERPLAN` line; the `E-ITER-GH-AUTH` message in `intake.py:57` says "or lacks a scope this skill needs" while only `gh auth status` runs (the table says so); `E-ITER-CONFIG-INVALID` is also raised for an empty or non-text `gh` call (`gh.py:107-108`), which no user input reaches; `status` writes only the message of a count failure, not the code; "finds none" of `E-ITER-SNAPSHOT-COUNT` is looser than the code (a missing `board.tsv` or `keys.tsv`); the review cap is the ledger's `cap_reviews`, default 3; an `ongoing` count failure prints the code in the result line but not in its error list; `apply --approved` takes an approval id and its read-back count rule can end the run with exit 1 (the text does not name the id); the `--resume`, `--take-over` and `--amend-config` rules of the command file are enforced by the session, not by the driver; the reviewer of a round is itself an `iterplan-worker` agent, so "one fresh reviewer" is a role, not an agent type.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F3.1 ac=scope at=docs/designs/sc-iteration-plan.md:781 anchor=src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md:65 chk=n,y,n,n family=design-copy-not-patched fix=remove "; also 7" from the E-ITER-CYCLE entry in both design copies: both design copies said E-ITER-CYCLE is also raised at wave 7, but a wave 7 cycle is a failure with no code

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
