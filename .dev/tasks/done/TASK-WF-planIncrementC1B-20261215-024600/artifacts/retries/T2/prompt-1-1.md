9508e802cbc62508261427012b96760c199a3c6d
Review one task for spec compliance.

Task brief: Task T2. Its text and acceptance criteria (AC ids in source order):

## Task 2: Add the Told column to `refs/errors.md` and reword five told sentences in `data/error-codes.json`

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md` (38 lines; table of Code, Exit, Kind, Steps for the 32 codes) and `src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json`. Follow revised-design.md sections 3.9, 4.2 and 4.4.

- In `data/error-codes.json` change only the `told` string of these five codes, keeping every other field: `E-CLK-PLAN-NOT-READY` (line 61: replace "finish or approve the plan" with wording like "finish the plan and get it approved", which does not match the turn-end marker pattern); `E-CLK-RATE-LIMITED` (line 159: drop "The same approval still holds."); `E-CLK-UNMAPPED-MATCH` (line 234: drop "or give an adopt answer", keep "import its receipt"); `E-CLK-DUPLICATE-FOUND` (line 266: say the person closes the extra task by hand with a comment, keep "Nothing is deleted"); `E-CLK-AMBIGUOUS` (line 177: say the person settles the tasks in ClickUp instead of "say which one to keep with an adopt answer").
- In `refs/errors.md` add a fifth column Told to the table, each cell equal word for word to the code's `told` in the data file after the rewording. Rewrite line 3 so it says the ref now shows the told sentence and that the meaning and the plan-run and S9 variants stay in `data/error-codes.json`; keep the phrase "plan-run and S9 variants" (seven codes carry a second field, pinned by `tests/skills/iteration_clickup/test_data_files.py`). Keep the line that says exit "none" means no block is printed.

Acceptance criteria:
- `refs/errors.md` has five cells in every one of the 32 rows and the Told cell of each row equals `told` of that code in the data file.
- `data/error-codes.json` parses, still holds the same 32 codes in the same order with the same `code`, `exit`, `kind`, `steps`, `meaning` and second fields, and the five reworded sentences contain none of "approve the plan", "same approval still holds" or "adopt answer".
- `uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes under the env guard, and `uv run pytest tests/skills/test_turn_end_marker.py -q` (its PAUSE_PATTERNS scan of skill files) passes on `refs/errors.md` and the data file.

AC ids:
T2.AC1: `refs/errors.md` has five cells in every one of the 32 rows and the Told cell of each row equals `told` of that code in the data file.
T2.AC2: `data/error-codes.json` parses, still holds the same 32 codes in the same order with the same `code`, `exit`, `kind`, `steps`, `meaning` and second fields, and the five reworded sentences contain none of "approve the plan", "same approval still holds" or "adopt answer".
T2.AC3: `uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes under the env guard, and `uv run pytest tests/skills/test_turn_end_marker.py -q` (its PAUSE_PATTERNS scan of skill files) passes on `refs/errors.md` and the data file.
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
Start sha: 9508e802cbc62508261427012b96760c199a3c6d
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
index 37c2406bf..732a5f0d9 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
@@ -58,7 +58,7 @@
       "kind": "stop",
       "steps": ["S0", "every resume"],
       "meaning": "The intake test failed, naming the first condition, or the plan hash of the planning run changed since S0.",
-      "told": "The planning run is not ready or has changed since this run began; finish or approve the plan, then start a new ClickUp run."
+      "told": "The planning run is not ready or has changed since this run began; finish the plan and get it approved, then start a new ClickUp run."
     },
     {
       "code": "E-CLK-PLAN-SHAPE",
@@ -156,7 +156,7 @@
       "note_in_s9": true,
       "steps": ["S0", "S1", "S6 to S9"],
       "meaning": "HTTP 429 that the helper's rule does not absorb.",
-      "told": "ClickUp asked us to slow down; run resume after the time shown. The same approval still holds."
+      "told": "ClickUp asked us to slow down; run resume after the time shown."
     },
     {
       "code": "E-CLK-READ",
@@ -174,7 +174,7 @@
       "kind_in_plan_run": "finding",
       "steps": ["S2", "S6"],
       "meaning": "Two or more live tasks carry one item's recovery line.",
-      "told": "Two or more ClickUp tasks look like the same item; say which one to keep with an adopt answer."
+      "told": "Two or more ClickUp tasks look like the same item; settle them in ClickUp."
     },
     {
       "code": "E-CLK-WORKER-STALLED",
@@ -231,7 +231,7 @@
       "kind_in_derive": "finding",
       "steps": ["S2", "S6"],
       "meaning": "A task that looks like this skill's item is in no mapping and no receipt import.",
-      "told": "A ClickUp task looks like one of our items but is in no record; import its receipt or give an adopt answer."
+      "told": "A ClickUp task looks like one of our items but is in no record; import its receipt."
     },
     {
       "code": "E-CLK-WRITE-UNKNOWN",
@@ -263,7 +263,7 @@
       "kind": "finding",
       "steps": ["S9"],
       "meaning": "An item of this iteration exists twice in the search scope.",
-      "told": "An item exists twice in ClickUp; say which one to keep with an adopt answer. Nothing is deleted."
+      "told": "An item exists twice in ClickUp; close the extra task by hand with a comment. Nothing is deleted."
     }
   ]
 }
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
index 2f9e8962a..f8b3bba5b 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
@@ -1,38 +1,38 @@
 # Error codes
 
-The 32 codes. The long sentences (meaning, what the person is told, the plan-run and S9 variants) are in `data/error-codes.json`. Exit "none" means no block is printed.
+The 32 codes, each with the sentence the person is told. Print that sentence at any stop of kind stop (`SKILL.md`, `## Error handling`). The meaning of each code and its plan-run and S9 variants stay in `data/error-codes.json`. Exit "none" means no block is printed.
 
-| Code | Exit | Kind | Steps |
-|---|---|---|---|
-| `E-CLK-NOT-A-PERSON-SESSION` | none | stop-no-block | before S0 |
-| `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0 |
-| `E-CLK-RUN-LOCKED` | 4 | stop | any writing step |
-| `E-CLK-CONFIG-MISSING` | 2 | stop | S0 |
-| `E-CLK-CONFIG-INVALID` | 2 | stop | S0 |
-| `E-CLK-NO-TOKEN` | 2 | stop | S0 |
-| `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every resume |
-| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2 |
-| `E-CLK-NEEDS-PLAN-SKILL` | 2 | stop | S0 |
-| `E-CLK-AUTH` | 4 | stop | any step with a ClickUp call |
-| `E-CLK-LIST` | 2 | stop | S0 |
-| `E-CLK-NO-DUE-DATE` | 2 | stop | S0 |
-| `E-CLK-WRITER` | 4 | stop | S0 |
-| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 |
-| `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start |
-| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 |
-| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 |
-| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 |
-| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 |
-| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 |
-| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 |
-| `E-CLK-WORKER-STALLED` | 4 | stop | S3 |
-| `E-CLK-TEXT-CHECK` | 4 | stop | S3 |
-| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5, C-0 probe write half, C-0 probe-delete line |
-| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup |
-| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup |
-| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup |
-| `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 |
-| `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8, C-0 probe |
-| `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 |
-| `E-CLK-DRIFT` | 1 | finding | S6 to S8 |
-| `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 |
+| Code | Exit | Kind | Steps | Told |
+|---|---|---|---|---|
+| `E-CLK-NOT-A-PERSON-SESSION` | none | stop-no-block | before S0 | This skill only runs in a session a person started, so it did not run. |
+| `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0 | No run with that id exists in the team state folder; check the run id and the state folder. |
+| `E-CLK-RUN-LOCKED` | 4 | stop | any writing step | Another run holds the lock; wait for it to end, or take it over by name if you are sure it is dead. |
+| `E-CLK-CONFIG-MISSING` | 2 | stop | S0 | The team file was not found; create it or pass the path with the config flag. |
+| `E-CLK-CONFIG-INVALID` | 2 | stop | S0 | The team file breaks a rule at the key path shown; fix that key and start again. |
+| `E-CLK-NO-TOKEN` | 2 | stop | S0 | The ClickUp token is not set; set it in the shell that runs Claude Code. It is never asked for in chat. |
+| `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every resume | The planning run is not ready or has changed since this run began; finish the plan and get it approved, then start a new ClickUp run. |
+| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2 | A planning file has a shape this skill does not know, or one story sits on two tasks; fix the plan and start again. |
+| `E-CLK-NEEDS-PLAN-SKILL` | 2 | stop | S0 | The planning skill is not installed; install it, or correct the text worker or planning scripts setting, and start again. |
+| `E-CLK-AUTH` | 4 | stop | any step with a ClickUp call | The token's account cannot read or write the list; check the token's user and its access to the workspace. |
+| `E-CLK-LIST` | 2 | stop | S0 | The target list cannot be read or is in another folder than the one the team file names; check the list id and folder id. |
+| `E-CLK-NO-DUE-DATE` | 2 | stop | S0 | The plan has no end date for this iteration, so no due date can be set; add the end date to the plan. |
+| `E-CLK-WRITER` | 4 | stop | S0 | The token's account and the writer in the team file must be the same person. |
+| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 | The state folder or one iteration's records cannot be trusted at the path shown; nothing was written for that iteration. |
+| `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start | This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again. |
+| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 | The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none. |
+| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 | A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan. |
+| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 | A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again. |
+| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 | ClickUp asked us to slow down; run resume after the time shown. |
+| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 | A ClickUp read failed after its retries, so nothing more was written; run resume when ClickUp answers again. |
+| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 | Two or more ClickUp tasks look like the same item; settle them in ClickUp. |
+| `E-CLK-WORKER-STALLED` | 4 | stop | S3 | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume. |
+| `E-CLK-TEXT-CHECK` | 4 | stop | S3 | The written text for the item shown failed the rule shown twice; run resume to try that step again. |
+| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run, from the approver, and sent by chat or a coordinator's relay. |
+| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup | The files you approved have changed since, so nothing was written; read the new preview and approve again. |
+| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so nothing was written; send the approval line first. |
+| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; nothing was sent, so remove it by hand. |
+| `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 | A ClickUp task looks like one of our items but is in no record; import its receipt. |
+| `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8, C-0 probe | ClickUp did not answer after a create was sent; run resume, which checks first. Nothing is sent twice. |
+| `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 | ClickUp refused one change, for the item and call shown; the other changes went on. |
+| `E-CLK-DRIFT` | 1 | finding | S6 to S8 | Someone changed this item since the preview, so it was left alone; a new run shows a new preview. |
+| `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 | An item exists twice in ClickUp; close the extra task by hand with a comment. Nothing is deleted. |

Q2b note: no code symbol changed (a data file and a ref table); readers of data/error-codes.json: tests/skills/iteration_clickup/test_data_files.py (passes), scripts read only exit and kind; tests/skills/test_iteration_clickup_protocol.py check_error_codes reads refs/errors.md (its Told column is read by the test change of a later task).


Codegraph context:
index_state: fresh
checked_at: 2026-12-15T02:59:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): see the note after the diff, if any.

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
