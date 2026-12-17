de9fe3f4aef0ea7e055e1b59210fb0bf3bd1e495
Review one task for spec compliance.

Task brief: ## Task 1: Make the told, meaning and steps cells of the first group of codes true, in the data and in refs/errors.md

Edit `SKILL/data/error-codes.json` (`told`, `meaning`, `steps`) and the rows of `SKILL/refs/errors.md` (`told` and `steps` only; the Meaning column does not exist) for these 13 codes: E-CLK-RUN-NOT-FOUND, E-CLK-RUN-LOCKED, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID, E-CLK-PLAN-NOT-READY, E-CLK-PLAN-SHAPE, E-CLK-AUTH, E-CLK-LIST, E-CLK-STATE-INVALID, E-CLK-ITERATION-KEY, E-CLK-PREVIOUS-MISSING, E-CLK-IMPORT-UNMATCHED, E-CLK-APPROVAL-REFUSED. Also edit any other code outside this task's second group for which an entry of list A or list B names its told, meaning or steps cell (E-CLK-NO-TOKEN is judged against list B; E-CLK-NEEDS-PLAN-SKILL, E-CLK-NO-DUE-DATE, E-CLK-WRITER, E-CLK-DRIFT and E-CLK-DUPLICATE-FOUND have no entry and stay unless the executor finds a false cell). Read list A D-12, D-13, D-15 to D-17, D-23, D-25 to D-28 and list B D-4 to D-9, D-15 to D-17, D-22, then the code lines they cite. Required content (the executor may word it differently but each sentence must be true for every cause the code can give):

- E-CLK-RUN-NOT-FOUND: meaning and told also cover a run folder given with `--run` that has no `state.json` (iterclick.py:814); steps "before S0" and the start of any verb that takes `--run`.
- E-CLK-RUN-LOCKED: steps S0 (`intake`, `import`), S2 (`derive`), resume, status (`state.lock` raises it; `read`, `texts`, `preview`, `finish` adopt a held `run.lock`, iterclick.py:815-821). Causes: a held `run.lock` or `writer.lock`, and a run folder that already exists (lib/state.py:338-342). Told says a take-over is `resume` with its take-over flag and the owner's quoted words (`state.take_over`), and that a lock left by a start that never made its run (a `writer.lock` with no run named) has no take-over.
- E-CLK-CONFIG-MISSING and E-CLK-CONFIG-INVALID: any verb that loads the team file or the run's own copy (`config.lock.json`) can raise them, not only S0; E-CLK-CONFIG-INVALID is also raised at S2 (iterclick.py:1797) and at resume and status (:2946). Key path `config` means the file given is not the one the run started with, or it changed while the run started (:1263, :2946): the told sentence says to put that file back or start a new run. A missing run copy means start a new run.
- E-CLK-PLAN-NOT-READY: the conditions include the planning run folder and the iteration id (lib/inputs.py:180, :443-448), so the told sentence names the correction (finish and approve the plan, or correct the path or the iteration id).
- E-CLK-PLAN-SHAPE: steps S0, S2, S3 (`texts --prepare`, iterclick.py:2442) and every resume (inputs plan hash); the previous published handoff's `stories.json` is a cause too (lib/inputs.py:746-771).
- E-CLK-AUTH: also an unset or empty token variable on any call after S0 (clickup_api.py:164-166) and a refused task read whose `GET /user` check also fails (:315-322); told and meaning say so; steps include `--status`.
- E-CLK-LIST: meaning says that only a 404 or another 4xx other than 401, 403 and 429, or an answer that is not a JSON object, on the S0 list read (and a list in another folder than the folder id) is this code; a 5xx or a lost connection is E-CLK-READ (iterclick.py:1309-1337).
- E-CLK-STATE-INVALID: no path is printed (`_as_stop` keeps only `iteration`, iterclick.py:790-794), so the told sentence must not say "at the path shown"; meaning names receipts and run files.
- E-CLK-ITERATION-KEY: for an iteration named in the receipt imports no answer is taken (iterclick.py:1167, :1429-1431; lib/state.py:553); told says to send the start command again with that answer for the run's own iteration.
- E-CLK-PREVIOUS-MISSING: steps S0 and S2 (iterclick.py:2036); meaning names every cause (lib/state.py:662, :691; lib/inputs.py:740; iterclick.py:1389).
- E-CLK-IMPORT-UNMATCHED: steps S0 only (lib/journal.py:1248 through intake and `import`).
- E-CLK-APPROVAL-REFUSED: raised at S0 by `intake --ruling` (iterclick.py:1284, lib/state.py:551-574); steps add S0; told covers the iteration-key answer.

Acceptance criteria:
- Each of the 13 codes, and each other code an entry of the two lists names that is not one of Task 2's 12 codes (R2-F1), has its told, meaning and steps cells true against the code lines cited above; each told sentence that tells the person to do something works for every cause listed for that code.
- `refs/errors.md` and `data/error-codes.json` agree on the told and steps cell of every row and no Meaning column is added: `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/iteration_clickup/test_data_files.py -q` passes.
- The `meaning` of E-CLK-LIST says a 5xx or a lost connection on the list read is E-CLK-READ.
- No told or meaning cell contains a phrase of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK`, an em dash, an en dash, or a size number used as a limit.
- `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).

AC ids, in source order:
T1.AC1: Each of the 13 codes, and each other code an entry of the two lists names that is not one of Task 2's 12 codes (R2-F1), has its told, meaning and steps cells true against the code lines cited above; each told sentence that tells the person to do something works for every cause listed for that code.
T1.AC2: `refs/errors.md` and `data/error-codes.json` agree on the told and steps cell of every row and no Meaning column is added: `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/iteration_clickup/test_data_files.py -q` passes.
T1.AC3: The `meaning` of E-CLK-LIST says a 5xx or a lost connection on the list read is E-CLK-READ.
T1.AC4: No told or meaning cell contains a phrase of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK`, an em dash, an en dash, or a size number used as a limit.
T1.AC5: `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).
Global constraints: - Text only. Do not change `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (driver and libraries), the planning skill or its tests, or any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Where a true sentence disagrees with the driver's `next` field, make the sentence true and record the driver defect in the result file. The skill folder is called SKILL below: `src/superclaude/skills/sc-iteration-clickup-protocol`. The design page is `docs/designs/sc-iteration-clickup.md`; its tracked copy is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy's line numbers are the page's plus 2 after line 17; the two differ on purpose only in names and ids; make the same text edit in both and check with `diff`). The planning worktree's copy of the design is not touched.
- Evidence: the two lists `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-a.md` (exit codes and steps; Part 3 entries "D-n" are called list A D-n here) and `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-b.md` (told sentences and `next`; list B D-n), and the verification `../iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-3.md` (a read-only sibling checkout; the two lists carry the content a task needs, R2-F2) section 6 (B-1, B-2, Med-1, Med-2, Note-1 to Note-5). Each entry names the code lines it relies on. Before writing a sentence, read the entry and re-read every cited code line in `scripts/`; the lists are leads and may be wrong, the code decides. A sentence the code cannot back is not written.
- Code facts that every task relies on (all in `scripts/iterclick.py` and `scripts/lib/clickup_api.py`, re-read them): a stop's exit value is `_CODES[code]["exit"] or 2` (iterclick.py:973); an exception no rule names is exit 1 with no code (:973, :1047); usage is exit 2; `finish` ends 0 for `complete`, 5 for `awaiting-approval`, 1 for `partial` (:3658-3663). By exit value in this version: exit 1 is `partial` and the unexpected stop; exit 2 is usage, E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID, E-CLK-NO-TOKEN, E-CLK-PLAN-SHAPE, E-CLK-NEEDS-PLAN-SKILL, E-CLK-LIST, E-CLK-NO-DUE-DATE, E-CLK-PREVIOUS-MISSING; exit 3 is E-CLK-PAGE-CAP, E-CLK-RATE-LIMITED, E-CLK-READ; exit 4 is E-CLK-RUN-LOCKED, E-CLK-PLAN-NOT-READY, E-CLK-AUTH, E-CLK-WRITER, E-CLK-STATE-INVALID, E-CLK-IMPORT-UNMATCHED, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-APPROVAL-REFUSED, E-CLK-APPROVAL-STALE; exit 5 is the two waits and `awaiting-approval`. A 401 or 403 is E-CLK-AUTH, except that a 401 or 403 on a task read where `GET /user` still works is recorded as `inaccessible` and is never a stop (clickup_api.py:315-322, iterclick.py:1585-1599); a 4xx other than 401, 403, 429 (or an answer that is not a JSON object) on the S0 list read is E-CLK-LIST; a task that is not found or hidden is recorded as `missing` or `inaccessible` and never a stop; a 429 on a GET whose wait is within the maximum wait is waited for and tried once more; every other failed read (a second 429, a wait or a rate-limit pause over the maximum wait, a 5xx, another 4xx, a lost connection, an answer that is not JSON) stops at once as E-CLK-READ or E-CLK-RATE-LIMITED (clickup_api.py:164-166, :172, :186-195, :214-224, :241-256, :315-325).
- Step facts: ClickUp is read at S0 (`intake`, `import`), S1 (`read`), S2 (`derive`, only the read-back of an adopted create), S9 (`finish`, one listing) and by `--status`; `texts`, `preview` and `resume` send no request. E-CLK-PAGE-CAP stops only `read` and `--status` (a note at S9, never raised by `derive`). E-CLK-APPROVAL-STALE is raised in this version by `preview` (S4). E-CLK-IMPORT-UNMATCHED is raised only at S0. E-CLK-PREVIOUS-MISSING is raised at S0 and at S2. In a `--plan-run` start E-CLK-AMBIGUOUS and E-CLK-UNMAPPED-MATCH make the outcome `awaiting-approval` (exit 5), not `partial`. `RESUMABLE` (iterclick.py:652-660) holds exactly E-CLK-RATE-LIMITED, E-CLK-READ, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-AMBIGUOUS. A run is blocked only by `texts --check` with the cause `install-changed` (`_block_run`, :2578-2584, called at :2628-2629): it then refuses every later verb including `resume` (`refuse_if_blocked` :826-834, :3006) and its `next` is the start command. `texts --prepare` raises a plain stop and `lib/texts.py` returns any cause word the planning driver prints.
- The two shared cells of the error data: `data/error-codes.json` holds `code`, `exit`, `kind`, `steps`, `meaning` and `told` for each code; `refs/errors.md` has five columns (Code, Exit, Kind, Steps, Told) and no Meaning column, and the protocol test compares exactly those five (tests/skills/test_iteration_clickup_protocol.py:336-345). So only `told` and `steps` (with `exit` and `kind`) are kept equal between the data and `refs/errors.md`; `meaning` lives in the data only and is checked by reading it against the code. Do not add a Meaning column.
- Bans for every task: no live ClickUp call and no ClickUp token printed anywhere; no GitHub write of any kind (the one allowed write, a normal push of the branch, is made by the supervising session after the executor ends); no pull request; any file that is reported is created as a header stub first and filled section by section (the result file is already such a stub).
- Not done by any task here: after the executor ends, the supervising session stages `.dev/tasks` (`git add .dev/tasks`; never anything under `.claude/`), runs the independent reads and pushes the branch normally. The independent reads: each changed file is given to a separate fresh reviewer that has not seen the edit notes; that reviewer reads every sentence against the whole function it names; edit and review repeat until a reviewer finds none that matter, within three attempts per file; then the supervising session stops and writes down what is left, and records per file what changed and how many disagreements each independent read found.
- Rules of the house for every task: no size number is a limit anywhere (no new "at most N", no count of lines or files as a rule); plain English; no em dash or en dash (in Python tests write them as escapes, as the existing files do); the told and meaning cells of `data/error-codes.json` may not contain the phrases of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` in `tests/skills/iteration_clickup/test_data_files.py` ("after its retries", "nothing was written", "nothing more was written", "nothing was sent"), so write "wrote nothing to ClickUp" and not "nothing was written"; `uv run` for Python; ruff pinned `0.15.20` (`uvx ruff@0.15.20 check` and `format --check` on every changed Python file); never stage anything under `.claude/`; run `make sync-dev` then `make verify-sync` after a change under `src/superclaude/`.
Start sha: de9fe3f4aef0ea7e055e1b59210fb0bf3bd1e495
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
index 9eca597e3..595a858c4 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
@@ -14,34 +14,34 @@
       "code": "E-CLK-RUN-NOT-FOUND",
       "exit": 2,
       "kind": "stop",
-      "steps": ["before S0"],
-      "meaning": "A resume or status names a run id with no run folder under the state root of the team file.",
-      "told": "No run with that id exists in the team state folder; check the run id and the state folder."
+      "steps": ["before S0", "the start of any verb that takes --run"],
+      "meaning": "A resume or status names a run id with no run folder under the state root of the team file, or a verb that takes a run folder is given one with no state file.",
+      "told": "No run with that id or folder exists in the team state folder; check the run id or folder and the state folder."
     },
     {
       "code": "E-CLK-RUN-LOCKED",
       "exit": 4,
       "kind": "stop",
-      "steps": ["any writing step"],
-      "meaning": "A run lock or the writer lock is held; a lock is never removed for its age, only a take-over moves it.",
-      "told": "Another run holds the lock; wait for it to end, or take it over by name if you are sure it is dead."
+      "steps": ["S0", "S2", "resume", "status"],
+      "meaning": "A run lock or the writer lock is held, or the run folder to make already exists; a lock is never removed for its age, only a take-over moves it.",
+      "told": "Another run holds the lock; wait for it to end, or, if you are sure it is dead, take it over with resume and its take-over flag, giving the owner's quoted words. A lock left by a start that never made its run has no take-over: ask the owner of the state folder. When the run folder was already made by another start, send the start again."
     },
     {
       "code": "E-CLK-CONFIG-MISSING",
       "exit": 2,
       "kind": "stop",
       "contract_status": "skipped",
-      "steps": ["S0"],
-      "meaning": "No team file at the default path or the config path, or the target of a pointer is missing.",
-      "told": "The team file was not found; create it or pass the path with the config flag."
+      "steps": ["S0", "every verb that loads the team file or the run's copy of it", "resume", "status"],
+      "meaning": "No team file at the default path or the config path, the target of a pointer is missing, or the run's own copy of the team file is missing.",
+      "told": "The team file was not found; create it or pass the path with the config flag. When the run's own copy of it is missing, start a new run."
     },
     {
       "code": "E-CLK-CONFIG-INVALID",
       "exit": 2,
       "kind": "stop",
-      "steps": ["S0"],
-      "meaning": "A rule of the team file is broken; the message names the key path and never repeats a value.",
-      "told": "The team file breaks a rule at the key path shown; fix that key and start again."
+      "steps": ["S0", "S2", "every verb that loads the team file or the run's copy of it", "resume", "status"],
+      "meaning": "A rule of the team file is broken; the message names the key path and never repeats a value. The key path config means the team file given is not the file the run started with, or it changed while the run started.",
+      "told": "The team file breaks a rule at the key path shown; fix that key and start again. For the key path config the file is not the one this run started with: put that file back, or start a new run."
     },
     {
       "code": "E-CLK-NO-TOKEN",
@@ -57,16 +57,16 @@
       "exit": 4,
       "kind": "stop",
       "steps": ["S0", "every resume"],
-      "meaning": "The intake test failed, naming the first condition, or the plan hash of the planning run changed since S0.",
-      "told": "The planning run is not ready or has changed since this run began; finish the plan and get it approved, then start a new ClickUp run."
+      "meaning": "The intake test failed, naming the first condition (the planning run folder is not a folder, its waves have not ended, the plan is not approved, or its facts hold no title or start date or name another iteration id), or the plan hash of the planning run changed since S0.",
+      "told": "The planning run is not ready, is not the iteration named, or has changed since this run began; fix what the condition shown says (finish and approve the plan, or correct the planning folder path or the iteration id), then start a new ClickUp run."
     },
     {
       "code": "E-CLK-PLAN-SHAPE",
       "exit": 2,
       "kind": "stop",
-      "steps": ["S0", "S2"],
-      "meaning": "A planning run file has a shape the read contract does not know, or one story is on two wanted tasks.",
-      "told": "A planning file has a shape this skill does not know, or one story sits on two tasks; fix the plan and start again."
+      "steps": ["S0", "S2", "S3", "every resume"],
+      "meaning": "A planning run file or the previous published handoff has a shape the read contract does not know, one story is on two wanted tasks, or an item name cannot be written into a text file.",
+      "told": "A planning file or the previous published handoff has a shape this skill does not know, one story sits on two tasks, or an item name cannot be written; fix the plan, the previous published handoff or the item prefix in the team file, as the detail shown says (some causes show no detail), and start again."
     },
     {
       "code": "E-CLK-NEEDS-PLAN-SKILL",
@@ -80,16 +80,16 @@
       "code": "E-CLK-AUTH",
       "exit": 4,
       "kind": "stop",
-      "steps": ["any step with a ClickUp call"],
-      "meaning": "ClickUp answered with HTTP 401 or 403.",
-      "told": "The token's account cannot read or write the list; check the token's user and its access to the workspace."
+      "steps": ["any step or verb with a ClickUp call, including --status"],
+      "meaning": "ClickUp answered with HTTP 401 or 403, or the token variable is unset or empty on any verb but intake (intake stops with E-CLK-NO-TOKEN instead), or a task read was refused and the check of the token with a read of the user failed too.",
+      "told": "ClickUp refused the token, or no token is set in this shell; check that the token variable is set, the token's user, and its access to the workspace."
     },
     {
       "code": "E-CLK-LIST",
       "exit": 2,
       "kind": "stop",
       "steps": ["S0"],
-      "meaning": "The target list cannot be read, or it sits in another folder than the folder id.",
+      "meaning": "The target list read at S0 answers 404 or another 4xx other than 401, 403 and 429, or an answer that is not a JSON object (invalid JSON included), or the list sits in another folder than the folder id. A 5xx or a lost connection on that read is E-CLK-READ.",
       "told": "The target list cannot be read or is in another folder than the one the team file names; check the list id and folder id."
     },
     {
@@ -113,30 +113,30 @@
       "exit": 4,
       "kind": "stop",
       "steps": ["S0 to S9"],
-      "meaning": "The state root is unusable, or one iteration's journal or mapping is unreadable or contradicts itself; the stop applies to that iteration.",
-      "told": "The state folder or one iteration's records cannot be trusted at the path shown."
+      "meaning": "The state root is unusable, or one iteration's journal or mapping is unreadable or contradicts itself, or a receipt or a run file of the run cannot be read or has a shape the skill does not know, or a step ran before the step it needs; the stop names that iteration when it has one.",
+      "told": "The state folder, a record of the run or of one iteration, or a receipt cannot be read or does not agree, or a step was run before the step it needs; the iteration or detail shown, when there is one, says which."
     },
     {
       "code": "E-CLK-ITERATION-KEY",
       "exit": 5,
       "kind": "wait",
       "steps": ["S0 of a plan-run start"],
-      "meaning": "The iteration key is bound to another iteration id, or another id has the same dates.",
-      "told": "This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again."
+      "meaning": "The iteration key is bound to another iteration, or another id has the same dates; this is also raised for an iteration named in the receipt imports.",
+      "told": "This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the start command again with that answer. For an iteration named in the receipt imports no answer is taken: correct that entry."
     },
     {
       "code": "E-CLK-PREVIOUS-MISSING",
       "exit": 2,
       "kind": "stop",
-      "steps": ["S0"],
-      "meaning": "The previous iteration named or found has no mapping and no receipt import.",
-      "told": "The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none."
+      "steps": ["S0", "S2"],
+      "meaning": "The previous iteration named or found has no mapping and no receipt import, has no handoff folder on record, or its handoff folder does not exist; a handoff folder named with the previous flag belongs to no iteration of the index and to no receipt import; at S2 its mapping file is missing.",
+      "told": "The previous iteration cannot be read; add its receipt to the receipt imports, correct the handoff folder or the state root, or pass previous none."
     },
     {
       "code": "E-CLK-IMPORT-UNMATCHED",
       "exit": 4,
       "kind": "stop",
-      "steps": ["S0", "S2"],
+      "steps": ["S0"],
       "meaning": "A receipt item of this run's iteration matches no wanted item, so a push could create its twin.",
       "told": "A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan."
     },
@@ -194,9 +194,9 @@
       "code": "E-CLK-APPROVAL-REFUSED",
       "exit": 4,
       "kind": "stop",
-      "steps": ["S5", "C-0 probe write half", "C-0 probe-delete line"],
-      "meaning": "A line or a yes that is not exact, not for this run and code, not from the approver, or not by an allowed channel.",
-      "told": "That line was not accepted: it must be exact, for this run, from the approver, and sent by chat or a coordinator's relay."
+      "steps": ["S0", "S5", "C-0 probe write half", "C-0 probe-delete line"],
+      "meaning": "A line or a yes that is not exact, not for this run and code, not from the approver, or not by an allowed channel; at S0 the same for the iteration-key answer given with a start.",
+      "told": "That line was not accepted: it must be exact, for this run (an iteration-key answer: for this iteration), from the approver, and sent by chat or a coordinator's relay."
     },
     {
       "code": "E-CLK-APPROVAL-STALE",
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
index bbc861eba..cf08987e6 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
@@ -5,29 +5,29 @@ The 32 codes, each with the sentence the person is told. Print that sentence at
 | Code | Exit | Kind | Steps | Told |
 |---|---|---|---|---|
 | `E-CLK-NOT-A-PERSON-SESSION` | none | stop-no-block | before S0 | This skill only runs in a session a person started, so it did not run. |
-| `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0 | No run with that id exists in the team state folder; check the run id and the state folder. |
-| `E-CLK-RUN-LOCKED` | 4 | stop | any writing step | Another run holds the lock; wait for it to end, or take it over by name if you are sure it is dead. |
-| `E-CLK-CONFIG-MISSING` | 2 | stop | S0 | The team file was not found; create it or pass the path with the config flag. |
-| `E-CLK-CONFIG-INVALID` | 2 | stop | S0 | The team file breaks a rule at the key path shown; fix that key and start again. |
+| `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0, the start of any verb that takes --run | No run with that id or folder exists in the team state folder; check the run id or folder and the state folder. |
+| `E-CLK-RUN-LOCKED` | 4 | stop | S0, S2, resume, status | Another run holds the lock; wait for it to end, or, if you are sure it is dead, take it over with resume and its take-over flag, giving the owner's quoted words. A lock left by a start that never made its run has no take-over: ask the owner of the state folder. When the run folder was already made by another start, send the start again. |
+| `E-CLK-CONFIG-MISSING` | 2 | stop | S0, every verb that loads the team file or the run's copy of it, resume, status | The team file was not found; create it or pass the path with the config flag. When the run's own copy of it is missing, start a new run. |
+| `E-CLK-CONFIG-INVALID` | 2 | stop | S0, S2, every verb that loads the team file or the run's copy of it, resume, status | The team file breaks a rule at the key path shown; fix that key and start again. For the key path config the file is not the one this run started with: put that file back, or start a new run. |
 | `E-CLK-NO-TOKEN` | 2 | stop | S0 | The ClickUp token is not set; set it in the shell that runs Claude Code. It is never asked for in chat. |
-| `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every resume | The planning run is not ready or has changed since this run began; finish the plan and get it approved, then start a new ClickUp run. |
-| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2 | A planning file has a shape this skill does not know, or one story sits on two tasks; fix the plan and start again. |
+| `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every resume | The planning run is not ready, is not the iteration named, or has changed since this run began; fix what the condition shown says (finish and approve the plan, or correct the planning folder path or the iteration id), then start a new ClickUp run. |
+| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2, S3, every resume | A planning file or the previous published handoff has a shape this skill does not know, one story sits on two tasks, or an item name cannot be written; fix the plan, the previous published handoff or the item prefix in the team file, as the detail shown says (some causes show no detail), and start again. |
 | `E-CLK-NEEDS-PLAN-SKILL` | 2 | stop | S0 | The planning skill is not installed; install it, or correct the text worker or planning scripts setting, and start again. |
-| `E-CLK-AUTH` | 4 | stop | any step with a ClickUp call | The token's account cannot read or write the list; check the token's user and its access to the workspace. |
+| `E-CLK-AUTH` | 4 | stop | any step or verb with a ClickUp call, including --status | ClickUp refused the token, or no token is set in this shell; check that the token variable is set, the token's user, and its access to the workspace. |
 | `E-CLK-LIST` | 2 | stop | S0 | The target list cannot be read or is in another folder than the one the team file names; check the list id and folder id. |
 | `E-CLK-NO-DUE-DATE` | 2 | stop | S0 | The plan has no end date for this iteration, so no due date can be set; add the end date to the plan. |
 | `E-CLK-WRITER` | 4 | stop | S0 | The token's account and the writer in the team file must be the same person. |
-| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 | The state folder or one iteration's records cannot be trusted at the path shown. |
-| `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start | This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the same command again. |
-| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0 | The previous iteration cannot be read; add its receipt to the receipt imports, correct the state root, or pass previous none. |
-| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0, S2 | A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan. |
+| `E-CLK-STATE-INVALID` | 4 | stop | S0 to S9 | The state folder, a record of the run or of one iteration, or a receipt cannot be read or does not agree, or a step was run before the step it needs; the iteration or detail shown, when there is one, says which. |
+| `E-CLK-ITERATION-KEY` | 5 | wait | S0 of a plan-run start | This iteration's key is already bound to another iteration; give the iteration-key answer shown and send the start command again with that answer. For an iteration named in the receipt imports no answer is taken: correct that entry. |
+| `E-CLK-PREVIOUS-MISSING` | 2 | stop | S0, S2 | The previous iteration cannot be read; add its receipt to the receipt imports, correct the handoff folder or the state root, or pass previous none. |
+| `E-CLK-IMPORT-UNMATCHED` | 4 | stop | S0 | A receipt item matches nothing the plan wants, so a push could create a twin of it; fix the receipt or the plan. |
 | `E-CLK-PAGE-CAP` | 3 | stop | S1, S2, S6, S9 | A ClickUp listing is longer than the page limit, so no duplicate can be ruled out; raise the page limit and run again. |
 | `E-CLK-RATE-LIMITED` | 3 | stop | S0, S1, S6 to S9 | ClickUp asked us to slow down; run resume after the time shown. |
 | `E-CLK-READ` | 3 | stop | S0, S1, S6 to S9 | A ClickUp read failed, so the run stopped there; run resume when ClickUp answers again. |
 | `E-CLK-AMBIGUOUS` | 5 | wait | S2, S6 | Two or more ClickUp tasks look like the same item; settle them in ClickUp. |
 | `E-CLK-WORKER-STALLED` | 4 | stop | S3 | The text writer could not finish its job, for the cause shown; no other writer is used. Fix the cause and run resume. |
 | `E-CLK-TEXT-CHECK` | 4 | stop | S3 | The written text for the item shown failed the rule shown twice; run resume to try that step again. |
-| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run, from the approver, and sent by chat or a coordinator's relay. |
+| `E-CLK-APPROVAL-REFUSED` | 4 | stop | S0, S5, C-0 probe write half, C-0 probe-delete line | That line was not accepted: it must be exact, for this run (an iteration-key answer: for this iteration), from the approver, and sent by chat or a coordinator's relay. |
 | `E-CLK-APPROVAL-STALE` | 4 | stop | S6 to S8, probe --cleanup | The files you approved have changed since, so this step wrote nothing; read the new preview and approve again. |
 | `E-CLK-NOT-APPROVED` | 4 | stop | S6 to S8, probe --cleanup | That part has no recorded approval, so this step wrote nothing; send the approval line first. |
 | `E-CLK-DELETE-REFUSED` | 4 | stop | C-0 probe, probe --cleanup | The scratch task was not deleted, for the condition shown; no delete was sent, so remove it by hand. |
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
index 2826d383c..595a858c4 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
@@ -24,7 +24,7 @@
       "kind": "stop",
       "steps": ["S0", "S2", "resume", "status"],
       "meaning": "A run lock or the writer lock is held, or the run folder to make already exists; a lock is never removed for its age, only a take-over moves it.",
-      "told": "Another run holds the lock; wait for it to end, or, if you are sure it is dead, take it over with resume and its take-over flag, giving the owner's quoted words. A lock left by a start that never made its run has no take-over: ask the owner of the state folder."
+      "told": "Another run holds the lock; wait for it to end, or, if you are sure it is dead, take it over with resume and its take-over flag, giving the owner's quoted words. A lock left by a start that never made its run has no take-over: ask the owner of the state folder. When the run folder was already made by another start, send the start again."
     },
     {
       "code": "E-CLK-CONFIG-MISSING",
@@ -57,7 +57,7 @@
       "exit": 4,
       "kind": "stop",
       "steps": ["S0", "every resume"],
-      "meaning": "The intake test failed, naming the first condition (the planning run folder is not a folder, its waves have not ended, the plan is not approved, or its facts name another iteration id), or the plan hash of the planning run changed since S0.",
+      "meaning": "The intake test failed, naming the first condition (the planning run folder is not a folder, its waves have not ended, the plan is not approved, or its facts hold no title or start date or name another iteration id), or the plan hash of the planning run changed since S0.",
       "told": "The planning run is not ready, is not the iteration named, or has changed since this run began; fix what the condition shown says (finish and approve the plan, or correct the planning folder path or the iteration id), then start a new ClickUp run."
     },
     {
@@ -66,7 +66,7 @@
       "kind": "stop",
       "steps": ["S0", "S2", "S3", "every resume"],
       "meaning": "A planning run file or the previous published handoff has a shape the read contract does not know, one story is on two wanted tasks, or an item name cannot be written into a text file.",
-      "told": "A planning file or the previous published handoff has a shape this skill does not know, or one story sits on two tasks; fix the file shown and start again."
+      "told": "A planning file or the previous published handoff has a shape this skill does not know, one story sits on two tasks, or an item name cannot be written; fix the plan, the previous published handoff or the item prefix in the team file, as the detail shown says (some causes show no detail), and start again."
     },
     {
       "code": "E-CLK-NEEDS-PLAN-SKILL",
@@ -80,8 +80,8 @@
       "code": "E-CLK-AUTH",
       "exit": 4,
       "kind": "stop",
-      "steps": ["any step or verb with a ClickUp call"],
-      "meaning": "ClickUp answered with HTTP 401 or 403, or the token variable is unset or empty on a call after S0, or a task read was refused and the check of the token with a read of the user failed too.",
+      "steps": ["any step or verb with a ClickUp call, including --status"],
+      "meaning": "ClickUp answered with HTTP 401 or 403, or the token variable is unset or empty on any verb but intake (intake stops with E-CLK-NO-TOKEN instead), or a task read was refused and the check of the token with a read of the user failed too.",
       "told": "ClickUp refused the token, or no token is set in this shell; check that the token variable is set, the token's user, and its access to the workspace."
     },
     {
@@ -129,7 +129,7 @@
       "exit": 2,
       "kind": "stop",
       "steps": ["S0", "S2"],
-      "meaning": "The previous iteration named or found has no mapping and no receipt import, has no handoff folder on record, or its handoff folder does not exist; at S2 its mapping file is missing.",
+      "meaning": "The previous iteration named or found has no mapping and no receipt import, has no handoff folder on record, or its handoff folder does not exist; a handoff folder named with the previous flag belongs to no iteration of the index and to no receipt import; at S2 its mapping file is missing.",
       "told": "The previous iteration cannot be read; add its receipt to the receipt imports, correct the handoff folder or the state root, or pass previous none."
     },
     {
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
index 4bed7873c..cf08987e6 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
@@ -6,14 +6,14 @@ The 32 codes, each with the sentence the person is told. Print that sentence at
 |---|---|---|---|---|
 | `E-CLK-NOT-A-PERSON-SESSION` | none | stop-no-block | before S0 | This skill only runs in a session a person started, so it did not run. |
 | `E-CLK-RUN-NOT-FOUND` | 2 | stop | before S0, the start of any verb that takes --run | No run with that id or folder exists in the team state folder; check the run id or folder and the state folder. |
-| `E-CLK-RUN-LOCKED` | 4 | stop | S0, S2, resume, status | Another run holds the lock; wait for it to end, or, if you are sure it is dead, take it over with resume and its take-over flag, giving the owner's quoted words. A lock left by a start that never made its run has no take-over: ask the owner of the state folder. |
+| `E-CLK-RUN-LOCKED` | 4 | stop | S0, S2, resume, status | Another run holds the lock; wait for it to end, or, if you are sure it is dead, take it over with resume and its take-over flag, giving the owner's quoted words. A lock left by a start that never made its run has no take-over: ask the owner of the state folder. When the run folder was already made by another start, send the start again. |
 | `E-CLK-CONFIG-MISSING` | 2 | stop | S0, every verb that loads the team file or the run's copy of it, resume, status | The team file was not found; create it or pass the path with the config flag. When the run's own copy of it is missing, start a new run. |
 | `E-CLK-CONFIG-INVALID` | 2 | stop | S0, S2, every verb that loads the team file or the run's copy of it, resume, status | The team file breaks a rule at the key path shown; fix that key and start again. For the key path config the file is not the one this run started with: put that file back, or start a new run. |
 | `E-CLK-NO-TOKEN` | 2 | stop | S0 | The ClickUp token is not set; set it in the shell that runs Claude Code. It is never asked for in chat. |
 | `E-CLK-PLAN-NOT-READY` | 4 | stop | S0, every resume | The planning run is not ready, is not the iteration named, or has changed since this run began; fix what the condition shown says (finish and approve the plan, or correct the planning folder path or the iteration id), then start a new ClickUp run. |
-| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2, S3, every resume | A planning file or the previous published handoff has a shape this skill does not know, or one story sits on two tasks; fix the file shown and start again. |
+| `E-CLK-PLAN-SHAPE` | 2 | stop | S0, S2, S3, every resume | A planning file or the previous published handoff has a shape this skill does not know, one story sits on two tasks, or an item name cannot be written; fix the plan, the previous published handoff or the item prefix in the team file, as the detail shown says (some causes show no detail), and start again. |
 | `E-CLK-NEEDS-PLAN-SKILL` | 2 | stop | S0 | The planning skill is not installed; install it, or correct the text worker or planning scripts setting, and start again. |
-| `E-CLK-AUTH` | 4 | stop | any step or verb with a ClickUp call | ClickUp refused the token, or no token is set in this shell; check that the token variable is set, the token's user, and its access to the workspace. |
+| `E-CLK-AUTH` | 4 | stop | any step or verb with a ClickUp call, including --status | ClickUp refused the token, or no token is set in this shell; check that the token variable is set, the token's user, and its access to the workspace. |
 | `E-CLK-LIST` | 2 | stop | S0 | The target list cannot be read or is in another folder than the one the team file names; check the list id and folder id. |
 | `E-CLK-NO-DUE-DATE` | 2 | stop | S0 | The plan has no end date for this iteration, so no due date can be set; add the end date to the plan. |
 | `E-CLK-WRITER` | 4 | stop | S0 | The token's account and the writer in the team file must be the same person. |
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC1 at=src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json:132 anchor="meaning names every cause" chk=y,n,n,n family=previous-missing-meaning fix=add the --previous folder cause first=start origin=new: the E-CLK-PREVIOUS-MISSING meaning leaves out the cause of a handoff folder named with --previous that no index line or receipt import has (lib/state.py:691).
F1.2 sev=blocking trigger=B2 ac=T1.AC1 at=src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json:69 anchor=src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:790-794 chk=n,y,n,n family=plan-shape-told fix=name what is printed per cause first=start origin=new: "fix the file shown" is false where no file is shown (StateError keeps only the iteration, :790-794; item-name cause can come from the team file prefix).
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
