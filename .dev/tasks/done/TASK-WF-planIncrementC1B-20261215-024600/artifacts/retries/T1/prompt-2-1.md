68a4ce30f651e14745a11fafa657392dc0721855
Review one task for spec compliance.

Task brief: Task T1. Its text and acceptance criteria (AC ids in source order):

## Task 1: Rewrite `SKILL.md` with the Files table and the Error handling matrix

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (98 lines; keep `## Result block`, `## Will Do`, `## Will Not Do` and the frontmatter word for word). Follow revised-design.md sections 3.8, 3.9, 4.1 and 4.3 and merged-requirements.md section 4.3.

- Line 9 ("This file is a router: it holds the rules, the step table, the waits, the error code names and the result block pointer..."): rewrite it to name the sections the file now holds, so it stays true.
- Add `## Files of this skill` after the opening paragraphs: a table with columns Path and Loaded or used, one row per file or group of files of the folder except `SKILL.md`: the 13 refs (`intake.md` S0; `import.md` "S0, only when a receipt is waiting"; `read.md` S1; `derive.md` S2; `rollover.md` "S2 and S4"; `handmade.md` S2; `texts.md` S3; `preview.md` S4; `approve.md` S5, not built; `apply.md` S6 to S8, not built; `return-contract.md` "S9 and every stop of a `--plan-run` start"; `errors.md` "any stop"; `files.md` "S0 and `--status`"), `scripts/iterclick.py`, the `scripts/lib/` modules (the row for `lib/gh_read.py` says "reads GitHub"), the 14 templates and the 4 data files. Path cells hold paths only; any row that names `preview.md`, `rollover.md` or `handmade.md` carries the `refs/` or `templates/build/` prefix, so `check_no_session_read_of_owner_files` (protocol test line 390) still passes.
- Line 20 ("Read a ref only when its step starts."): add "and `refs/errors.md` at any stop". Keep line 21 (the five never-Read names) word for word.
- Line 27 ("Every file of the skill and of a run is listed in `refs/files.md`."): replace it with a pointer to the Files table for the skill folder and to `refs/files.md` for the run and state files only.
- Steps table, S4 row (line 45): the Ref cell names `refs/preview.md` and `refs/rollover.md`.
- Replace `## Error codes` (lines 62 to 73, names only) with `## Error handling`: first the rule for a stop (revised-design.md section 4.3: for a block whose `stop` is a code of kind `stop` and whose `waits` list is empty, read `refs/errors.md`, print the code's told sentence as one line, add the detail the `ITERCLICK` line gave for it, relay the block unchanged and last; a block with a non-empty `waits` list follows the wait rule of `## The three waits`; a null `stop` (the line says `reason=unexpected`) is reported as an unexpected end and the block relayed; an unreadable `refs/errors.md` is said and the block relayed; a usage stop and `E-CLK-NOT-A-PERSON-SESSION` print no block and a code of kind `finding` does not stop the run); then a table with columns Scenario, Codes, What the session does and the eleven rows of merged-requirements.md section 4.3 (the eleven rows hold 1, 0, 2, 7, 4, 1, 4, 2, 2, 6 and 3 codes in the order listed there, 32 in all: the usage-stop row names none). The "what the session does" cells are written from the refs and the driver lines the section cites, and each sentence is checked against them. Where a code's kind differs on a `--plan-run` start, at S2 or at S9, the row says so (`E-CLK-AMBIGUOUS` is a finding on a `--plan-run` start; `E-CLK-UNMAPPED-MATCH` is a finding at S2; `E-CLK-PAGE-CAP`, `E-CLK-RATE-LIMITED` and `E-CLK-READ` are notes at S9; `E-CLK-CONFIG-MISSING` and `E-CLK-NO-TOKEN` mark the contract skipped).
- The headings end up in this order, each once: `## Files of this skill`, `## Rules`, `## Steps`, `## The three waits`, `## Result block`, `## Error handling`, `## Will Do`, `## Will Not Do`.

Acceptance criteria:
- `SKILL.md` holds those eight headings once each, in that order, and keeps `name: sc:iteration-clickup-protocol` and the exact `allowed-tools: Read, Bash(uv run --no-project python *), Task, Agent`.
- The path cells of the Files table equal, as sets, the files of the skill folder except `SKILL.md` (ignoring `__pycache__` and `.pyc`), and no Loaded or used cell is empty.
- Each of the 32 codes of `data/error-codes.json` appears exactly once in the Codes column of the Error handling table and no other code appears in that column; the usage-stop row's Codes cell says none.
- Every sentence of the Error handling section that states what a ref or the driver does is traceable to a line of that ref or of `scripts/iterclick.py` (for example `refs/read.md`, `refs/texts.md`, `refs/intake.md`, `refs/return-contract.md`), and no sentence promises a write, an adopt answer or an approval this version does not build.
- No line of `SKILL.md` contains `gh api`, `gh pr`, an em dash or an en dash, and `uv run pytest tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes on the new text.

AC ids:
T1.AC1: `SKILL.md` holds those eight headings once each, in that order, and keeps `name: sc:iteration-clickup-protocol` and the exact `allowed-tools: Read, Bash(uv run --no-project python *), Task, Agent`.
T1.AC2: The path cells of the Files table equal, as sets, the files of the skill folder except `SKILL.md` (ignoring `__pycache__` and `.pyc`), and no Loaded or used cell is empty.
T1.AC3: Each of the 32 codes of `data/error-codes.json` appears exactly once in the Codes column of the Error handling table and no other code appears in that column; the usage-stop row's Codes cell says none.
T1.AC4: Every sentence of the Error handling section that states what a ref or the driver does is traceable to a line of that ref or of `scripts/iterclick.py` (for example `refs/read.md`, `refs/texts.md`, `refs/intake.md`, `refs/return-contract.md`), and no sentence promises a write, an adopt answer or an approval this version does not build.
T1.AC5: No line of `SKILL.md` contains `gh api`, `gh pr`, an em dash or an en dash, and `uv run pytest tests/skills/test_turn_end_marker.py tests/skills/test_worker_contract.py -q` passes on the new text.
Global constraints: 
## Constraints

- Inputs are snapshots in this package: ./artifacts/inputs/audit-result.md (section 4 is the change list), ./artifacts/inputs/revised-design.md (the governing wording; sections 3, 4 and 5), ./artifacts/inputs/merged-requirements.md (sections 4.2 to 4.4 hold the eleven matrix rows and the check list) and ./artifacts/inputs/evidence.md. Where revised-design.md and merged-requirements.md differ, revised-design.md wins (its section 2 lists the differences). Verify each line number against the live files before acting; line numbers were read on 15 December 2026 at the head of this branch.
- No replacement number: a count may appear only as a measured fact, never as a limit or a rule. Closed lists (the 32 codes, the 14 templates) are compared by name. The runtime guards of the scripts (the team file 64 KB bound, the page limit `max_pages` with `E-CLK-PAGE-CAP`) stay.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit the finished C-1 package under `.dev/tasks/done/`, `tests/skills/test_iteration_plan_protocol.py`, any script under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, any template, or the four data files other than the five `told` sentences of `data/error-codes.json`. The ClickUp tests import nine names from the planning test module (`DENY_BRANCHES`, `DENY_NAMES`, `_files`, `_frontmatter`, `_rel`, `_section`, `_table_rows` in the protocol test; `DENY_BRANCHES`, `DENY_NAMES` in the command test); `_section(text, start, end)` raises `ValueError` when a heading is missing because it uses `text.index`.
- The skill text may not hold the words `gh api` or `gh pr` (the write-verb scan of `tests/skills/test_worker_contract.py`), nor a turn-end marker phrase such as "approve the plan" (`tests/skills/test_turn_end_marker.py` lines 30 to 41, which scans `.md` files only) without a `DECISION NEEDED:` line near it. No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call or a GitHub write. Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff version pinned by the project. Never print the token.
- Review cap: three review attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1b.md`; the executor's later attempts (A4 and A5 of its retry ladder) are not used.
- The per-kind and per-count asserts of `tests/skills/iteration_clickup/test_data_files.py` (`KIND_COUNTS` and the `len(codes)` check) are not edited: the request names only the two static tests. The result file records this as a known gap.
- The skill text and the command are also scanned for git and GitHub write verbs by `tests/skills/test_worker_contract.py` (`git add`, `commit`, `push`, `merge`, `stash`, `update-ref`, `worktree add` and `remove`, as well as `gh api` and `gh pr`); the new text avoids all of them.
- The second copy of the design in the planning-skill worktree is another worktree's file and is not touched.
- C-1's plan criterion that a ref may not be over-long is superseded by this increment: no test limits the length of a skill text file.
Start sha: 68a4ce30f651e14745a11fafa657392dc0721855
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
index 6d77e00a5..aec10cac6 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
@@ -6,25 +6,56 @@ allowed-tools: Read, Bash(uv run --no-project python *), Task, Agent
 
 # /sc:iteration-clickup protocol
 
-The command (`~/.claude/commands/sc/iteration-clickup.md`; the project `.claude/commands/sc/iteration-clickup.md` copy serves a dev checkout) loads this skill first. This file is a router: it holds the rules, the step table, the waits, the error code names and the result block pointer. Everything else is in a ref, read only when its step starts.
+The command (`~/.claude/commands/sc/iteration-clickup.md`; the project `.claude/commands/sc/iteration-clickup.md` copy serves a dev checkout) loads this skill first. This file is the protocol. It holds the table of the skill's files, the rules, the step table, the waits, the result block, the error handling table and the boundaries. What only one step needs is in a ref, read only when that step starts.
 
 The skill takes one approved iteration plan from the planning skill and the previous iteration's records, reads live ClickUp and GitHub, works out the items to create and the old items to settle, has one guarded worker write the item text, and ends at a plain-English preview, a return contract and a result block.
 
 `<skill base>` is the directory that holds this file: the installed copy `~/.claude/skills/sc-iteration-clickup-protocol/` first, the project `.claude/skills/sc-iteration-clickup-protocol/` copy second.
 
+## Files of this skill
+
+Every file of the skill folder except this one. The step, or the rule, in the second column says when a session reads or runs it. The files a run and its state folder hold are in `refs/files.md`.
+
+| Path | Loaded or used |
+|---|---|
+| `refs/intake.md` | S0 |
+| `refs/import.md` | S0, only when a receipt is waiting |
+| `refs/read.md` | S1 |
+| `refs/derive.md` | S2 |
+| `refs/rollover.md` | S2 and S4 |
+| `refs/handmade.md` | S2 |
+| `refs/texts.md` | S3 |
+| `refs/preview.md` | S4 |
+| `refs/approve.md` | S5, not built in this version |
+| `refs/apply.md` | S6 to S8, not built in this version |
+| `refs/return-contract.md` | S9, and every stop of a `--plan-run` start |
+| `refs/errors.md` | any stop |
+| `refs/files.md` | S0 and `--status` |
+| `scripts/iterclick.py` | the one driver, run for every verb |
+| `scripts/lib/__init__.py`, `scripts/lib/config.py`, `scripts/lib/state.py`, `scripts/lib/inputs.py`, `scripts/lib/journal.py` | imported by the driver: package marker, team file loader, run folder and locks, planning run reader, journal and mapping |
+| `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/rollover.py`, `scripts/lib/texts.py`, `scripts/lib/preview.py`, `scripts/lib/approvals.py` | imported by the driver: the one ClickUp client, the reader that reads GitHub, the rollover rules, item text and its checks, the preview rows and owner file text, the approval digest |
+| `templates/record.md`, `templates/texts.md` | filled in place by the verbs: class A stubs |
+| `templates/prompts/prompt-clickup-text.md` | S3: the worker prompt, filled by `texts --prepare` |
+| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | S2 and S4: a feature item and a task item |
+| `templates/build/preview.md`, `templates/build/rollover.md`, `templates/build/handmade.md` | S4: the three owner files |
+| `templates/build/close-comment.md`, `templates/build/parent-close-comment.md` | S4: the close comments |
+| `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | S9 and `--status`: the receipt, the result block, the status report |
+| `templates/build/probe-results.md` | not used in this version: scaffold for the C-0 write half |
+| `data/api-surface.json`, `data/error-codes.json`, `data/jargon.json`, `data/vocabulary.json` | read by the scripts and the tests: the ClickUp calls with their evidence, the 32 codes, the refused words, the closed word lists |
+
 ## Rules
 
 - First check whether this session is a worker run: its prompt carries an Orca dispatch preamble with a Task ID and a Dispatch ID. If it does, stop at once with `E-CLK-NOT-A-PERSON-SESSION`, run nothing and print no block.
 - Run only driver verbs, as `uv run --no-project python "<skill base>/scripts/iterclick.py" <verb> ...`. Read only their one line `ITERCLICK <verb> <ok|wait|stop> key=value ...` (a stop carries `code=`, or `reason=unexpected`; a line with no stop holds only the verb's own fields, so the result block decides), their counts and paths, and the result block. A usage error prints usage and no block.
 - A verb with `--run` takes the folder `<state root>/<key>/runs/<run id>`; the state root is the `state_root` of the team file (`refs/intake.md`). After `intake`, `run=` and `key=` of its line give the run id and the key. After `resume`, or for any later verb, take the run id from `run=` of the first line that prints it (or the one the person gave); `<key>` is that run id without its leading `icu-` and its trailing `-<yyyymmdd>-<hhmm>` and optional `-<n>`, and may itself hold hyphens.
-- Read a ref only when its step starts.
+- Read a ref only when its step starts, and `refs/errors.md` at any stop.
 - Never Read `preview.md`, `rollover.md`, `handmade.md`, `texts.md` or the prompt file; relay their paths to the person.
 - Never print, store or pass the ClickUp token. It is never asked for in chat.
 - Start the text worker with `Task` or `Agent` (the name the installed Claude Code accepts) only after `texts --prepare` printed `ok`, with the agent name that line prints (`agent=`) and a spawn prompt that only names the prompt file to Read first. Nothing else starts a worker.
 - Every class A file (`record.md`, `texts.md`) is a stub before any content; only a verb flips its first line.
 - A person runs this skill, or a coordinator on the person's recorded authorization. There is no unattended mode.
 
-Every file of the skill and of a run is listed in `refs/files.md`.
+The files of the skill folder are in the table `## Files of this skill`; the files a run and its state folder hold are in `refs/files.md`.
 
 ## Steps
 
@@ -42,7 +73,7 @@ Start forms, one per call. Run the verbs in table order until one prints `wait`
 | S1 | `read` | `refs/read.md` | lists every task of the search scope and reads GitHub |
 | S2 | `derive` | `refs/derive.md`, `refs/rollover.md`, `refs/handmade.md` | builds the wanted items, the rollover review and the hand-made list |
 | S3 | `texts --prepare`, worker, `texts --check` | `refs/texts.md` | one guarded worker writes two fields per item; scripts check them; one replacement |
-| S4 | `preview` | `refs/preview.md` | writes `preview.md`, `rollover.md`, `handmade.md` and the three codes |
+| S4 | `preview` | `refs/preview.md`, `refs/rollover.md` | writes `preview.md`, `rollover.md`, `handmade.md` and the three codes |
 | S5 | none | `refs/approve.md` | records an approval line: not built in this version |
 | S6 | none | `refs/apply.md` | creates the approved items: not built in this version |
 | S7 | none | `refs/apply.md` | writes the approved rollover changes: not built in this version |
@@ -59,23 +90,30 @@ A wait is a printed block whose `waits` list is not empty or whose `stop` is a c
 
 A call from the planning skill's wave 13 prints the block and returns with no `DECISION NEEDED:` line: the wait travels in the contract file. A `--plan-run` start meets `E-CLK-AMBIGUOUS` as a finding in part 4 of the preview, not a wait.
 
-## Error codes
-
-Names only; the table (step, exit, kind, what the person is told) is in `refs/errors.md` and `data/error-codes.json`.
-
-E-CLK-NOT-A-PERSON-SESSION E-CLK-RUN-NOT-FOUND E-CLK-RUN-LOCKED E-CLK-CONFIG-MISSING
-E-CLK-CONFIG-INVALID E-CLK-NO-TOKEN E-CLK-PLAN-NOT-READY E-CLK-PLAN-SHAPE
-E-CLK-NEEDS-PLAN-SKILL E-CLK-AUTH E-CLK-LIST E-CLK-NO-DUE-DATE
-E-CLK-WRITER E-CLK-STATE-INVALID E-CLK-ITERATION-KEY E-CLK-PREVIOUS-MISSING
-E-CLK-IMPORT-UNMATCHED E-CLK-PAGE-CAP E-CLK-RATE-LIMITED E-CLK-READ
-E-CLK-AMBIGUOUS E-CLK-WORKER-STALLED E-CLK-TEXT-CHECK E-CLK-APPROVAL-REFUSED
-E-CLK-APPROVAL-STALE E-CLK-NOT-APPROVED E-CLK-DELETE-REFUSED E-CLK-UNMAPPED-MATCH
-E-CLK-WRITE-UNKNOWN E-CLK-WRITE-FAILED E-CLK-DRIFT E-CLK-DUPLICATE-FOUND
-
 ## Result block
 
 Every stop and wait, and `finish` and `status`, print one block last, once: the root key `iteration_clickup_return` with ten keys (`run`, `step`, `outcome`, `preview`, `codes`, `counts`, `waits`, `escalations`, `stop`, `next`). `outcome` is `awaiting-approval`, `complete`, `partial`, `skipped` or `stopped`. On a `--plan-run` start the verbs also write the contract file in the planning run folder; the session never writes it. The form and the rules are in `refs/return-contract.md`. A usage stop and `E-CLK-NOT-A-PERSON-SESSION` print none.
 
+## Error handling
+
+When a block's `stop` is a code of kind `stop` in `data/error-codes.json` and its `waits` list is empty, read `refs/errors.md`, print that code's told sentence as one line, add the detail the `ITERCLICK` line gave for it (the key path, path, time, cause, item, rule, condition or call that the sentence calls "shown"), then relay the block unchanged and last. When `waits` is not empty, the rule of `## The three waits` applies instead and the message ends with its `DECISION NEEDED:` line. When `stop` is null (the line says `reason=unexpected`), say that the run ended unexpectedly and relay the block. When `refs/errors.md` cannot be read, say so and relay the block. A usage stop and `E-CLK-NOT-A-PERSON-SESSION` print no block, and a code of kind `finding` does not stop the run.
+
+`refs/errors.md` holds every code with its exit, kind, steps and the sentence the person is told; the meaning of a code and its plan-run and S9 variants are in `data/error-codes.json`.
+
+| Scenario | Codes | What the session does |
+|---|---|---|
+| The session is a worker run | `E-CLK-NOT-A-PERSON-SESSION` | Stop at once, run nothing and print no block |
+| A flag is wrong or missing, a start form is missing or doubled, or a path is relative | none | The command prints its usage and stops before any verb runs: nothing is written and no block is printed |
+| The run id has no folder, or the run is locked | `E-CLK-RUN-NOT-FOUND`, `E-CLK-RUN-LOCKED` | Stop and relay the block. A lock held by a session that ended is moved only by `--take-over` with the person's quoted words |
+| Setup is refused at S0 | `E-CLK-CONFIG-MISSING`, `E-CLK-CONFIG-INVALID`, `E-CLK-NO-TOKEN`, `E-CLK-NEEDS-PLAN-SKILL`, `E-CLK-WRITER`, `E-CLK-LIST`, `E-CLK-NO-DUE-DATE` | Stop and relay `stop`, `escalations` and `next` unchanged; the token is never asked for in chat. On a `--plan-run` start `E-CLK-CONFIG-MISSING` and `E-CLK-NO-TOKEN` mark the contract `skipped` |
+| The plan or the previous iteration cannot be used | `E-CLK-PLAN-NOT-READY`, `E-CLK-PLAN-SHAPE`, `E-CLK-PREVIOUS-MISSING`, `E-CLK-IMPORT-UNMATCHED` | Stop and relay. A plan that changed after S0 cannot be resumed: the person starts a new `--plan-run` |
+| A run file or the state folder cannot be read | `E-CLK-STATE-INVALID` | Stop and relay. When `read` stops, it writes no `live/` file, and when `preview` stops, it writes none of its files |
+| A read of ClickUp fails or does not end | `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-PAGE-CAP` | Stop and relay; when `read` stops, no `live/` file is written. After `E-CLK-PAGE-CAP` the person raises `max_pages` in the team file and starts a new `--plan-run`. At S9 only the page cap is a note in the result (the duplicate scan is marked incomplete); a rate limit or a failed read there is a stop |
+| The text step fails | `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK` | Stop and relay. After the cause `install-changed` every later verb of that run refuses it, so the person starts a new run; after any other cause `resume` starts S3 again at `texts --prepare` |
+| A decision only a person can make | `E-CLK-ITERATION-KEY`, `E-CLK-AMBIGUOUS` | A wait: print the block, then end the message with the one `DECISION NEEDED:` line of `## The three waits`. Under the planning skill's call the wait travels in the contract file. On a `--plan-run` start `E-CLK-AMBIGUOUS` is a finding in part 4 of the preview, not a wait |
+| Approvals and writes, which this version does not build | `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-DELETE-REFUSED`, `E-CLK-UNMAPPED-MATCH`, `E-CLK-WRITE-UNKNOWN` | Two are raised here: `intake` raises `E-CLK-APPROVAL-REFUSED` for a refused iteration-key ruling, and `E-CLK-UNMAPPED-MATCH` is a finding of S2, listed in part 4 of the preview, which the person settles by adding the receipt to `receipt_imports` and starting a new run. For the others, a message that asks for an approval or a write is answered with the fixed sentence of `refs/approve.md` and no verb runs |
+| A finding that ends the run as partial | `E-CLK-WRITE-FAILED`, `E-CLK-DRIFT`, `E-CLK-DUPLICATE-FOUND` | Not a stop: the outcome is `partial`. For a duplicate the person closes the extra task by hand with a comment and never deletes it; the other two come only from steps this version does not build |
+
 ## Will Do
 
 - Read one approved planning run, the previous iteration's records and live ClickUp and GitHub, and write a plain-English preview of every item to create, every old item to close, comment on or reassign, and every hand-made task it can see.

Q2b note: no code symbol changed (skill text only); Grep/Read floor.


Codegraph context:
index_state: fresh
checked_at: 2026-12-15T02:59:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): see the note after the diff, if any.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md b/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
index fe2646060..aec10cac6 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md
@@ -36,7 +36,7 @@ Every file of the skill folder except this one. The step, or the rule, in the se
 | `scripts/lib/clickup_api.py`, `scripts/lib/gh_read.py`, `scripts/lib/rollover.py`, `scripts/lib/texts.py`, `scripts/lib/preview.py`, `scripts/lib/approvals.py` | imported by the driver: the one ClickUp client, the reader that reads GitHub, the rollover rules, item text and its checks, the preview rows and owner file text, the approval digest |
 | `templates/record.md`, `templates/texts.md` | filled in place by the verbs: class A stubs |
 | `templates/prompts/prompt-clickup-text.md` | S3: the worker prompt, filled by `texts --prepare` |
-| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | S4: a feature item and a task item |
+| `templates/build/item-parent.md`, `templates/build/item-subtask.md` | S2 and S4: a feature item and a task item |
 | `templates/build/preview.md`, `templates/build/rollover.md`, `templates/build/handmade.md` | S4: the three owner files |
 | `templates/build/close-comment.md`, `templates/build/parent-close-comment.md` | S4: the close comments |
 | `templates/build/receipt.json`, `templates/build/result.md`, `templates/build/status.md` | S9 and `--status`: the receipt, the result block, the status report |
@@ -107,8 +107,8 @@ When a block's `stop` is a code of kind `stop` in `data/error-codes.json` and it
 | The run id has no folder, or the run is locked | `E-CLK-RUN-NOT-FOUND`, `E-CLK-RUN-LOCKED` | Stop and relay the block. A lock held by a session that ended is moved only by `--take-over` with the person's quoted words |
 | Setup is refused at S0 | `E-CLK-CONFIG-MISSING`, `E-CLK-CONFIG-INVALID`, `E-CLK-NO-TOKEN`, `E-CLK-NEEDS-PLAN-SKILL`, `E-CLK-WRITER`, `E-CLK-LIST`, `E-CLK-NO-DUE-DATE` | Stop and relay `stop`, `escalations` and `next` unchanged; the token is never asked for in chat. On a `--plan-run` start `E-CLK-CONFIG-MISSING` and `E-CLK-NO-TOKEN` mark the contract `skipped` |
 | The plan or the previous iteration cannot be used | `E-CLK-PLAN-NOT-READY`, `E-CLK-PLAN-SHAPE`, `E-CLK-PREVIOUS-MISSING`, `E-CLK-IMPORT-UNMATCHED` | Stop and relay. A plan that changed after S0 cannot be resumed: the person starts a new `--plan-run` |
-| A run file or the state folder cannot be read | `E-CLK-STATE-INVALID` | Stop and relay; nothing was written for that iteration |
-| A read of ClickUp fails or does not end | `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-PAGE-CAP` | Stop and relay; when `read` stops, no `live/` file is written. After `E-CLK-PAGE-CAP` the person raises `max_pages` in the team file and starts a new `--plan-run`. At S9, `E-CLK-RATE-LIMITED`, `E-CLK-READ` and `E-CLK-PAGE-CAP` are a note in the result, not a stop |
+| A run file or the state folder cannot be read | `E-CLK-STATE-INVALID` | Stop and relay. When `read` stops, it writes no `live/` file, and when `preview` stops, it writes none of its files |
+| A read of ClickUp fails or does not end | `E-CLK-AUTH`, `E-CLK-RATE-LIMITED`, `E-CLK-READ`, `E-CLK-PAGE-CAP` | Stop and relay; when `read` stops, no `live/` file is written. After `E-CLK-PAGE-CAP` the person raises `max_pages` in the team file and starts a new `--plan-run`. At S9 only the page cap is a note in the result (the duplicate scan is marked incomplete); a rate limit or a failed read there is a stop |
 | The text step fails | `E-CLK-WORKER-STALLED`, `E-CLK-TEXT-CHECK` | Stop and relay. After the cause `install-changed` every later verb of that run refuses it, so the person starts a new run; after any other cause `resume` starts S3 again at `texts --prepare` |
 | A decision only a person can make | `E-CLK-ITERATION-KEY`, `E-CLK-AMBIGUOUS` | A wait: print the block, then end the message with the one `DECISION NEEDED:` line of `## The three waits`. Under the planning skill's call the wait travels in the contract file. On a `--plan-run` start `E-CLK-AMBIGUOUS` is a finding in part 4 of the preview, not a wait |
 | Approvals and writes, which this version does not build | `E-CLK-APPROVAL-REFUSED`, `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-DELETE-REFUSED`, `E-CLK-UNMAPPED-MATCH`, `E-CLK-WRITE-UNKNOWN` | Two are raised here: `intake` raises `E-CLK-APPROVAL-REFUSED` for a refused iteration-key ruling, and `E-CLK-UNMAPPED-MATCH` is a finding of S2, listed in part 4 of the preview, which the person settles by adding the receipt to `receipt_imports` and starting a new run. For the others, a message that asks for an approval or a write is answered with the fixed sentence of `refs/approve.md` and no verb runs |

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T1.AC4 at=src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:111 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:3611 chk=n,y,n,n family=s9-read-notes fix=Say only E-CLK-PAGE-CAP is a note at S9; a rate-limited or failed read in the S9 scan ends finish as a stop first=start origin=new: The row says "At S9, E-CLK-RATE-LIMITED, E-CLK-READ and E-CLK-PAGE-CAP are a note in the result, not a stop". _finish_run calls _duplicate_scan (iterclick.py:3611), which calls list_tasks with no handler (3337); a ClickUpError re-raises (3585-3597) and becomes a stop; only the page cap is a note (iterclick.py:3334, 3689; refs/return-contract.md:12). Parent Read-back: lines 3337, 3585-3597 and 3689 read, contradiction confirmed.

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
