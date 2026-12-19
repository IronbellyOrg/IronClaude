45bd336da480c0b2220613740f9fe6b9eec743d4
Review one task for spec compliance.

Task brief: ## Task 2: Make the told, meaning and steps cells of the second group of codes true, in the data and in refs/errors.md

Depends on: Task 1

Edit the same two files (told and steps in both; meaning in the data only) for these 12 codes: E-CLK-PAGE-CAP, E-CLK-RATE-LIMITED, E-CLK-READ, E-CLK-AMBIGUOUS, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-APPROVAL-STALE, E-CLK-NOT-APPROVED, E-CLK-DELETE-REFUSED, E-CLK-UNMAPPED-MATCH, E-CLK-WRITE-UNKNOWN, E-CLK-WRITE-FAILED, and any other code an entry of list A or list B names that Task 1 did not cover. Read list A D-8, D-9, D-14, D-18, D-21 and list B D-1 to D-3, D-10 to D-14, D-18, D-19, D-21 and the verification's B-2, Note-3, Note-4, then the code lines they cite. Required content:

- E-CLK-WORKER-STALLED (B-2): the told sentence says "Fix the cause and run resume" only for the causes where `resume` accepts the run, and says to start a new run for the causes `install-changed` (the run is blocked by `texts --check`, iterclick.py:2578-2584, :2628-2629, :3006) and `prompt-marker` (the fix changes the plan or the team file, so `resume` stops with E-CLK-PLAN-NOT-READY or E-CLK-CONFIG-INVALID; iterclick.py:2479-2482, :3013-3014, :2945-2946). Its meaning names the causes the driver gives (the worker verb refused or gave no usable answer; driver-missing, driver-failed, driver-timeout, bad-answer from lib/texts.py, and any other cause word the planning driver prints; prompt-marker; foreign-change; no-output and guard-not-run after the replacement job); its steps say S3 and that a blocked run refuses every later verb.
- E-CLK-RATE-LIMITED and E-CLK-READ: keep "run resume", and add that at the first step (S0) resume says to start again (refs/intake.md) and that a stopped status check is run again; steps become S0, S1, S2, S6 to S9 and `--status`; the meaning of E-CLK-RATE-LIMITED also names the pause after an answer with `X-RateLimit-Remaining` 0 whose reset is over the maximum wait away (clickup_api.py:241-256), a stop with no 429 on that request.
- E-CLK-AMBIGUOUS: settle the tasks in ClickUp, then run resume with the refresh flag (without it the same listing is used, iterclick.py:3016-3017).
- E-CLK-PAGE-CAP: raise the page limit in the team file and start a new run (the run keeps its own copy, iterclick.py:1636, :2945-2946); steps S1, S6, S9 as a note only, and `--status`; not S2.
- E-CLK-TEXT-CHECK: the item shown may be none (lib/texts.py, iterclick.py:2556).
- E-CLK-APPROVAL-STALE: in this version it is raised only by `preview` (lib/approvals.py:59-62, :125; iterclick.py:2856, :2871), when an owner file has no single approval-lines block or cannot be read, and nothing was approved, so "the files you approved have changed" is false on that path. The told sentence and the meaning must be true for the `preview` path (a preview file cannot be hashed or has no single approval-lines block, `preview` has already written its files, nothing was written to ClickUp) and for the later steps S6 to S8 and `probe --cleanup` (the files approved have changed since; read the new preview and approve again); steps add S4; the told sentence says "to ClickUp".
- E-CLK-NOT-APPROVED, E-CLK-DELETE-REFUSED, E-CLK-WRITE-UNKNOWN, E-CLK-WRITE-FAILED (steps not built in this version; judge against the design page `docs/designs/sc-iteration-clickup.md` lines 755, 800, 816, 820, 838, 839): "wrote nothing to ClickUp" for the first; the second says no delete was sent and a scratch task is removed by hand only if the probe made one; the third adds that after a probe the scratch list is searched by hand; the fourth says the changes that do not depend on the failed one went on.
- E-CLK-UNMAPPED-MATCH: add its receipt to the receipt imports and start a new run (SKILL.md row for the plan; `resume` refuses a changed team file).

Acceptance criteria:
- Each of the 12 codes, and each other code an entry of the two lists names, has told, meaning and steps cells true against the cited code and design lines; the told sentence of E-CLK-WORKER-STALLED no longer tells the person to run resume for `install-changed` or `prompt-marker`; the told sentence and meaning of E-CLK-APPROVAL-STALE are true for the `preview` path where nothing was approved and for S6 to S8.
- `refs/errors.md` agrees with `data/error-codes.json` on the told and steps cell of every row, no Meaning column is added: `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/iteration_clickup/test_data_files.py tests/skills/iteration_clickup/test_resume_status.py tests/skills/iteration_clickup/test_texts_verbs.py -q` passes.
- No told or meaning cell contains a phrase of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK`, an em dash, an en dash or a size number used as a limit; `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).

AC ids, in source order:
T2.AC1: Each of the 12 codes, and each other code an entry of the two lists names, has told, meaning and steps cells true against the cited code and design lines; the told sentence of E-CLK-WORKER-STALLED no longer tells the person to run resume for `install-changed` or `prompt-marker`; the told sentence and meaning of E-CLK-APPROVAL-STALE are true for the `preview` path where nothing was approved and for S6 to S8.
T2.AC2: `refs/errors.md` agrees with `data/error-codes.json` on the told and steps cell of every row, no Meaning column is added: `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/iteration_clickup/test_data_files.py tests/skills/iteration_clickup/test_resume_status.py tests/skills/iteration_clickup/test_texts_verbs.py -q` passes.
T2.AC3: No told or meaning cell contains a phrase of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK`, an em dash, an en dash or a size number used as a limit; `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).
Global constraints: - Text only. Do not change `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (driver and libraries), the planning skill or its tests, or any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Where a true sentence disagrees with the driver's `next` field, make the sentence true and record the driver defect in the result file. The skill folder is called SKILL below: `src/superclaude/skills/sc-iteration-clickup-protocol`. The design page is `docs/designs/sc-iteration-clickup.md`; its tracked copy is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy's line numbers are the page's plus 2 after line 17; the two differ on purpose only in names and ids; make the same text edit in both and check with `diff`). The planning worktree's copy of the design is not touched.
- Evidence: the two lists `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-a.md` (exit codes and steps; Part 3 entries "D-n" are called list A D-n here) and `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-b.md` (told sentences and `next`; list B D-n), and the verification `../iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-3.md` (a read-only sibling checkout; the two lists carry the content a task needs, R2-F2) section 6 (B-1, B-2, Med-1, Med-2, Note-1 to Note-5). Each entry names the code lines it relies on. Before writing a sentence, read the entry and re-read every cited code line in `scripts/`; the lists are leads and may be wrong, the code decides. A sentence the code cannot back is not written.
- Code facts that every task relies on (all in `scripts/iterclick.py` and `scripts/lib/clickup_api.py`, re-read them): a stop's exit value is `_CODES[code]["exit"] or 2` (iterclick.py:973); an exception no rule names is exit 1 with no code (:973, :1047); usage is exit 2; `finish` ends 0 for `complete`, 5 for `awaiting-approval`, 1 for `partial` (:3658-3663). By exit value in this version: exit 1 is `partial` and the unexpected stop; exit 2 is usage, E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID, E-CLK-NO-TOKEN, E-CLK-PLAN-SHAPE, E-CLK-NEEDS-PLAN-SKILL, E-CLK-LIST, E-CLK-NO-DUE-DATE, E-CLK-PREVIOUS-MISSING; exit 3 is E-CLK-PAGE-CAP, E-CLK-RATE-LIMITED, E-CLK-READ; exit 4 is E-CLK-RUN-LOCKED, E-CLK-PLAN-NOT-READY, E-CLK-AUTH, E-CLK-WRITER, E-CLK-STATE-INVALID, E-CLK-IMPORT-UNMATCHED, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-APPROVAL-REFUSED, E-CLK-APPROVAL-STALE; exit 5 is the two waits and `awaiting-approval`. A 401 or 403 is E-CLK-AUTH, except that a 401 or 403 on a task read where `GET /user` still works is recorded as `inaccessible` and is never a stop (clickup_api.py:315-322, iterclick.py:1585-1599); a 4xx other than 401, 403, 429 (or an answer that is not a JSON object) on the S0 list read is E-CLK-LIST; a task that is not found or hidden is recorded as `missing` or `inaccessible` and never a stop; a 429 on a GET whose wait is within the maximum wait is waited for and tried once more; every other failed read (a second 429, a wait or a rate-limit pause over the maximum wait, a 5xx, another 4xx, a lost connection, an answer that is not JSON) stops at once as E-CLK-READ or E-CLK-RATE-LIMITED (clickup_api.py:164-166, :172, :186-195, :214-224, :241-256, :315-325).
- Step facts: ClickUp is read at S0 (`intake`, `import`), S1 (`read`), S2 (`derive`, only the read-back of an adopted create), S9 (`finish`, one listing) and by `--status`; `texts`, `preview` and `resume` send no request. E-CLK-PAGE-CAP stops only `read` and `--status` (a note at S9, never raised by `derive`). E-CLK-APPROVAL-STALE is raised in this version by `preview` (S4). E-CLK-IMPORT-UNMATCHED is raised only at S0. E-CLK-PREVIOUS-MISSING is raised at S0 and at S2. In a `--plan-run` start E-CLK-AMBIGUOUS and E-CLK-UNMAPPED-MATCH make the outcome `awaiting-approval` (exit 5), not `partial`. `RESUMABLE` (iterclick.py:652-660) holds exactly E-CLK-RATE-LIMITED, E-CLK-READ, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-AMBIGUOUS. A run is blocked only by `texts --check` with the cause `install-changed` (`_block_run`, :2578-2584, called at :2628-2629): it then refuses every later verb including `resume` (`refuse_if_blocked` :826-834, :3006) and its `next` is the start command. `texts --prepare` raises a plain stop and `lib/texts.py` returns any cause word the planning driver prints.
- The two shared cells of the error data: `data/error-codes.json` holds `code`, `exit`, `kind`, `steps`, `meaning` and `told` for each code; `refs/errors.md` has five columns (Code, Exit, Kind, Steps, Told) and no Meaning column, and the protocol test compares exactly those five (tests/skills/test_iteration_clickup_protocol.py:336-345). So only `told` and `steps` (with `exit` and `kind`) are kept equal between the data and `refs/errors.md`; `meaning` lives in the data only and is checked by reading it against the code. Do not add a Meaning column.
- Bans for every task: no live ClickUp call and no ClickUp token printed anywhere; no GitHub write of any kind (the one allowed write, a normal push of the branch, is made by the supervising session after the executor ends); no pull request; any file that is reported is created as a header stub first and filled section by section (the result file is already such a stub).
- Not done by any task here: after the executor ends, the supervising session stages `.dev/tasks` (`git add .dev/tasks`; never anything under `.claude/`), runs the independent reads and pushes the branch normally. The independent reads: each changed file is given to a separate fresh reviewer that has not seen the edit notes; that reviewer reads every sentence against the whole function it names; edit and review repeat until a reviewer finds none that matter, within three attempts per file; then the supervising session stops and writes down what is left, and records per file what changed and how many disagreements each independent read found.
- Rules of the house for every task: no size number is a limit anywhere (no new "at most N", no count of lines or files as a rule); plain English; no em dash or en dash (in Python tests write them as escapes, as the existing files do); the told and meaning cells of `data/error-codes.json` may not contain the phrases of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` in `tests/skills/iteration_clickup/test_data_files.py` ("after its retries", "nothing was written", "nothing more was written", "nothing was sent"), so write "wrote nothing to ClickUp" and not "nothing was written"; `uv run` for Python; ruff pinned `0.15.20` (`uvx ruff@0.15.20 check` and `format --check` on every changed Python file); never stage anything under `.claude/`; run `make sync-dev` then `make verify-sync` after a change under `src/superclaude/`.
Start sha: 45bd336da480c0b2220613740f9fe6b9eec743d4
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
index 595a858c4..1ae95067a 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
@@ -145,25 +145,25 @@
       "exit": 3,
       "kind": "stop",
       "note_in_s9": true,
-      "steps": ["S1", "S2", "S6", "S9"],
-      "meaning": "A listing reached the page limit before ClickUp's last page flag or an empty page.",
-      "told": "A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again."
+      "steps": ["S1", "S6", "S9 (a note only)", "--status"],
+      "meaning": "A listing reached the page limit before ClickUp's last page flag or an empty page; read and status stop on it, and at S9 it is only a note.",
+      "told": "A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit in the team file and start a new run."
     },
     {
       "code": "E-CLK-RATE-LIMITED",
       "exit": 3,
       "kind": "stop",
-      "steps": ["S0", "S1", "S6 to S9"],
-      "meaning": "HTTP 429 that the helper's rule does not absorb.",
-      "told": "ClickUp asked us to slow down; run resume after the time shown."
+      "steps": ["S0", "S1", "S2", "S6 to S9", "--status"],
+      "meaning": "HTTP 429 that the helper's rule does not absorb (a second 429, or a wait over the maximum wait), or a pause kept after an answer with X-RateLimit-Remaining 0 whose reset is over the maximum wait away, so the next call is not sent.",
+      "told": "ClickUp asked us to slow down; run resume after the time shown (at the first step resume tells you to start again; after a stopped status check, run the status check again)."
     },
     {
       "code": "E-CLK-READ",
       "exit": 3,
       "kind": "stop",
-      "steps": ["S0", "S1", "S6 to S9"],
-      "meaning": "A ClickUp read failed; the run stops, at S9 as at every other step.",
-      "told": "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again."
+      "steps": ["S0", "S1", "S2", "S6 to S9", "--status"],
+      "meaning": "A ClickUp read failed (a lost connection, a 5xx, another 4xx, an answer that is not JSON, or an answer with no user at S0); the run stops, at S9 as at every other step.",
+      "told": "A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again (at the first step resume tells you to start again; after a stopped status check, run the status check again)."
     },
     {
       "code": "E-CLK-AMBIGUOUS",
@@ -172,15 +172,15 @@
       "kind_in_plan_run": "finding",
       "steps": ["S2", "S6"],
       "meaning": "Two or more live tasks carry one item's recovery line.",
-      "told": "Two or more ClickUp tasks look like the same item; settle them in ClickUp."
+      "told": "Two or more ClickUp tasks look like the same item; settle them in ClickUp, then run resume with the refresh flag."
     },
     {
       "code": "E-CLK-WORKER-STALLED",
       "exit": 4,
       "kind": "stop",
-      "steps": ["S3"],
-      "meaning": "The text worker failed twice, or the planning skill's worker verb refused (its guard preflight, or its end check).",
-      "told": "The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume."
+      "steps": ["S3", "every later verb of a run that texts --check blocked"],
+      "meaning": "The text step could not finish: the planning skill's worker verb refused or gave no usable answer (its guard preflight, its end check, a cause word such as driver-missing, driver-failed, driver-timeout or bad-answer, or any other cause word it prints), the prompt held a marker (prompt-marker), the worker changed the run folder (foreign-change), or the replacement job failed (no-output or guard-not-run); after the cause install-changed the run is blocked and refuses every later verb.",
+      "told": "The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume; for the causes install-changed and prompt-marker, start a new run instead."
     },
     {
       "code": "E-CLK-TEXT-CHECK",
@@ -188,7 +188,7 @@
       "kind": "stop",
       "steps": ["S3"],
       "meaning": "The worker's text failed a check of the texts check twice, naming the item and the rule.",
-      "told": "The written text for the item shown failed the rule shown twice; run resume to try that step again."
+      "told": "The written text failed the rule shown twice (for the item shown, or the whole file when none is shown); run resume to try that step again."
     },
     {
       "code": "E-CLK-APPROVAL-REFUSED",
@@ -202,9 +202,9 @@
       "code": "E-CLK-APPROVAL-STALE",
       "exit": 4,
       "kind": "stop",
-      "steps": ["S6 to S8", "probe --cleanup"],
-      "meaning": "The digest of the line's files today differs from the recorded one.",
-      "told": "The files you approved have changed since, so this step wrote nothing; read the new preview and approve again."
+      "steps": ["S4", "S6 to S8", "probe --cleanup"],
+      "meaning": "The digest of the line's files today differs from the recorded one; in this version `preview` raises it when an owner file has no single approval-lines block or cannot be read, and nothing was approved on that path.",
+      "told": "A preview file cannot be read or hashed, or the files you approved have changed since, so this step wrote nothing to ClickUp; read the new preview, and approve again if an approval is being asked for (a preview that stopped here has already written its files: start a new run)."
     },
     {
       "code": "E-CLK-NOT-APPROVED",
@@ -212,7 +212,7 @@
       "kind": "stop",
       "steps": ["S6 to S8", "probe --cleanup"],
       "meaning": "An apply step, or the probe's cleanup, has no recorded line for its part.",
-      "told": "That part has no recorded approval, so this step wrote nothing; send the approval line first."
+      "told": "That part has no recorded approval, so this step wrote nothing to ClickUp; send the approval line first."
     },
     {
       "code": "E-CLK-DELETE-REFUSED",
@@ -220,7 +220,7 @@
       "kind": "stop",
       "steps": ["C-0 probe", "probe --cleanup"],
       "meaning": "A delete that the one exception for the probe's scratch task does not allow; one of its six conditions fails. Nothing is sent.",
-      "told": "The scratch task was not deleted, for the condition shown; no delete was sent, so remove it by hand."
+      "told": "The scratch task was not deleted, for the condition shown; no delete was sent. If the probe made a scratch task, remove it by hand."
     },
     {
       "code": "E-CLK-UNMAPPED-MATCH",
@@ -229,7 +229,7 @@
       "kind_in_derive": "finding",
       "steps": ["S2", "S6"],
       "meaning": "A task that looks like this skill's item is in no mapping and no receipt import.",
-      "told": "A ClickUp task looks like one of our items but is in no record; import its receipt."
+      "told": "A ClickUp task looks like one of our items but is in no record; add its receipt to the receipt imports and start a new run."
     },
     {
       "code": "E-CLK-WRITE-UNKNOWN",
@@ -237,7 +237,7 @@
       "kind": "stop",
       "steps": ["S6 to S8", "C-0 probe"],
       "meaning": "No answer came after a create was sent; it is never resent automatically.",
-      "told": "ClickUp did not answer after a create was sent; run resume, which checks first. Nothing is sent twice."
+      "told": "ClickUp did not answer after a create was sent; run resume, which checks first (after a probe, look in the scratch list for the task and remove it by hand). Nothing is sent twice."
     },
     {
       "code": "E-CLK-WRITE-FAILED",
@@ -245,7 +245,7 @@
       "kind": "finding",
       "steps": ["S6 to S8"],
       "meaning": "ClickUp refused one call with a 4xx other than 401, 403 or 429.",
-      "told": "ClickUp refused one change, for the item and call shown; the other changes went on."
+      "told": "ClickUp refused one change, for the item and call shown; the changes that do not depend on it went on."
     },
     {
       "code": "E-CLK-DRIFT",
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
index cf08987e6..f585c15b0 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
@@ -21,18 +21,18 @@ The 32 codes, each with the sentence the person is told. Print that sentence at
 | `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start | This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the start command again with that answer. For an iteration named in the receipt imports no answer is taken: correct that entry. |
 | `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0, S2 | The previous iteration cannot be read; add its receipt to the receipt imports, correct the handoff folder or the state root, or pass previous none. |
 | `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0 | A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan. |
-| `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 | A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again. |
-| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 | ClickUp asked us to slow down; run resume after the time shown. |
-| `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 | A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again. |
-| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 | Two or more ClickUp tasks look like the same item; settle them in ClickUp. |
-| `E-CLK-WORKER-STALLED` | 4 | stop | S3 | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume. |
-| `E-CLK-TEXT-CHECK` | 4 | stop | S3 | The written text for the item shown failed the rule shown twice; run resume to try that step again. |
+| `E-CLK-PAGE-CAP` | 3 | stop | S1, S6, S9 (a note only), --status | A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit in the team file and start a new run. |
+| `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S2, S6 to S9, --status | ClickUp asked us to slow down; run resume after the time shown (at the first step resume tells you to start again; after a stopped status check, run the status check again). |
+| `E-CLK-READ` | 3 | stop | S0, S1, S2, S6 to S9, --status | A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again (at the first step resume tells you to start again; after a stopped status check, run the status check again). |
+| `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 | Two or more ClickUp tasks look like the same item; settle them in ClickUp, then run resume with the refresh flag. |
+| `E-CLK-WORKER-STALLED` | 4 | stop | S3, every later verb of a run that texts --check blocked | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume; for the causes install-changed and prompt-marker, start a new run instead. |
+| `E-CLK-TEXT-CHECK` | 4 | stop | S3 | The written text failed the rule shown twice (for the item shown, or the whole file when none is shown); run resume to try that step again. |
 | `E-CLK-APPROVAL-REFUSED` | 4 | stop | S0, S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run (an iteration-key answer: for this iteration), from the approver, and sent by chat or a coordinator's relay. |
-| `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup | The files you approved have changed since, so this step wrote nothing; read the new preview and approve again. |
-| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so this step wrote nothing; send the approval line first. |
-| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; no delete was sent, so remove it by hand. |
-| `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 | A ClickUp task looks like one of our items but is in no record; import its receipt. |
-| `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8, C-0 probe | ClickUp did not answer after a create was sent; run resume, which checks first. Nothing is sent twice. |
-| `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 | ClickUp refused one change, for the item and call shown; the other changes went on. |
+| `E-CLK-APPROVAL-STALE` | 4 | stop | S4, S6 to S8, probe --cleanup | A preview file cannot be read or hashed, or the files you approved have changed since, so this step wrote nothing to ClickUp; read the new preview, and approve again if an approval is being asked for (a preview that stopped here has already written its files: start a new run). |
+| `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so this step wrote nothing to ClickUp; send the approval line first. |
+| `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; no delete was sent. If the probe made a scratch task, remove it by hand. |
+| `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 | A ClickUp task looks like one of our items but is in no record; add its receipt to the receipt imports and start a new run. |
+| `E-CLK-WRITE-UNKNOWN` | 1 | stop | S6 to S8, C-0 probe | ClickUp did not answer after a create was sent; run resume, which checks first (after a probe, look in the scratch list for the task and remove it by hand). Nothing is sent twice. |
+| `E-CLK-WRITE-FAILED` | 1 | finding | S6 to S8 | ClickUp refused one change, for the item and call shown; the changes that do not depend on it went on. |
 | `E-CLK-DRIFT` | 1 | finding | S6 to S8 | Someone changed this item since the preview, so it was left alone; a new run shows a new preview. |
 | `E-CLK-DUPLICATE-FOUND` | 1 | finding | S9 | An item exists twice in ClickUp; close the extra task by hand with a comment. Nothing is deleted. |
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
index a86e51706..1ae95067a 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
@@ -179,7 +179,7 @@
       "exit": 4,
       "kind": "stop",
       "steps": ["S3", "every later verb of a run that texts --check blocked"],
-      "meaning": "The text step could not finish: the planning skill's worker verb refused or gave no usable answer (its guard preflight, its end check, or a cause such as driver-missing, driver-failed, driver-timeout or bad-answer), the prompt held a marker, the worker changed the run folder (foreign-change), or the replacement job also failed; after the cause install-changed the run is blocked and refuses every later verb.",
+      "meaning": "The text step could not finish: the planning skill's worker verb refused or gave no usable answer (its guard preflight, its end check, a cause word such as driver-missing, driver-failed, driver-timeout or bad-answer, or any other cause word it prints), the prompt held a marker (prompt-marker), the worker changed the run folder (foreign-change), or the replacement job failed (no-output or guard-not-run); after the cause install-changed the run is blocked and refuses every later verb.",
       "told": "The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume; for the causes install-changed and prompt-marker, start a new run instead."
     },
     {
@@ -204,7 +204,7 @@
       "kind": "stop",
       "steps": ["S4", "S6 to S8", "probe --cleanup"],
       "meaning": "The digest of the line's files today differs from the recorded one; in this version `preview` raises it when an owner file has no single approval-lines block or cannot be read, and nothing was approved on that path.",
-      "told": "An approval file cannot be read or hashed, or the files you approved have changed since, so this step wrote nothing to ClickUp; read the new preview, and approve again if an approval is being asked for."
+      "told": "A preview file cannot be read or hashed, or the files you approved have changed since, so this step wrote nothing to ClickUp; read the new preview, and approve again if an approval is being asked for (a preview that stopped here has already written its files: start a new run)."
     },
     {
       "code": "E-CLK-NOT-APPROVED",
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
index 4ce0df441..f585c15b0 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
@@ -28,7 +28,7 @@ The 32 codes, each with the sentence the person is told. Print that sentence at
 | `E-CLK-WORKER-STALLED` | 4 | stop | S3, every later verb of a run that texts --check blocked | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume; for the causes install-changed and prompt-marker, start a new run instead. |
 | `E-CLK-TEXT-CHECK` | 4 | stop | S3 | The written text failed the rule shown twice (for the item shown, or the whole file when none is shown); run resume to try that step again. |
 | `E-CLK-APPROVAL-REFUSED` | 4 | stop | S0, S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run (an iteration-key answer: for this iteration), from the approver, and sent by chat or a coordinator's relay. |
-| `E-CLK-APPROVAL-STALE` | 4 | stop | S4, S6 to S8, probe --cleanup | An approval file cannot be read or hashed, or the files you approved have changed since, so this step wrote nothing to ClickUp; read the new preview, and approve again if an approval is being asked for. |
+| `E-CLK-APPROVAL-STALE` | 4 | stop | S4, S6 to S8, probe --cleanup | A preview file cannot be read or hashed, or the files you approved have changed since, so this step wrote nothing to ClickUp; read the new preview, and approve again if an approval is being asked for (a preview that stopped here has already written its files: start a new run). |
 | `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so this step wrote nothing to ClickUp; send the approval line first. |
 | `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; no delete was sent. If the probe made a scratch task, remove it by hand. |
 | `E-CLK-UNMAPPED-MATCH` | 4 | stop | S2, S6 | A ClickUp task looks like one of our items but is in no record; add its receipt to the receipt imports and start a new run. |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json:182 anchor="Its meaning names the causes the driver gives" chk=n,n,n,y family=worker-stalled-meaning fix=name prompt-marker, no-output and guard-not-run first=start origin=new: the meaning does not name the cause words prompt-marker, no-output and guard-not-run.
Saved-probe re-check hit locations (may be empty): 182:      "meaning": "The text step could not finish: the planning skill's worker verb refused or gave no usable answer 
183:      "told": "The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause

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
