---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-c1EPlanSourceR2-20261215-205838
version: "1"
priority: Medium
created_date: "2026-12-15"
---

# ClickUp skill increment C-1e: make every exit-code, step and told sentence true to the code

Source: ./source.md
Goal: Every sentence of the ClickUp skill (its data, refs and protocol file) and of its design page that says what an exit code means, which code stops which step, or what the person is told to do after a stop is true for every cause the code can give, and a test fails when a told sentence says "run resume" for a code or cause that the driver refuses to resume. The result file records what changed, the two code-derived lists and the code defects found and left alone.

## Constraints

- Text only. Do not change `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (driver and libraries), the planning skill or its tests, or any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Where a true sentence disagrees with the driver's `next` field, make the sentence true and record the driver defect in the result file. The skill folder is called SKILL below: `src/superclaude/skills/sc-iteration-clickup-protocol`. The design page is `docs/designs/sc-iteration-clickup.md`; its tracked copy is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy's line numbers are the page's plus 2 after line 17; the two differ on purpose only in names and ids; make the same text edit in both and check with `diff`). The planning worktree's copy of the design is not touched.
- Evidence: the two lists `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-a.md` (exit codes and steps; Part 3 entries "D-n" are called list A D-n here) and `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-b.md` (told sentences and `next`; list B D-n), and the verification `../iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-3.md` (a read-only sibling checkout; the two lists carry the content a task needs, R2-F2) section 6 (B-1, B-2, Med-1, Med-2, Note-1 to Note-5). Each entry names the code lines it relies on. Before writing a sentence, read the entry and re-read every cited code line in `scripts/`; the lists are leads and may be wrong, the code decides. A sentence the code cannot back is not written.
- Code facts that every task relies on (all in `scripts/iterclick.py` and `scripts/lib/clickup_api.py`, re-read them): a stop's exit value is `_CODES[code]["exit"] or 2` (iterclick.py:973); an exception no rule names is exit 1 with no code (:973, :1047); usage is exit 2; `finish` ends 0 for `complete`, 5 for `awaiting-approval`, 1 for `partial` (:3658-3663). By exit value in this version: exit 1 is `partial` and the unexpected stop; exit 2 is usage, E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID, E-CLK-NO-TOKEN, E-CLK-PLAN-SHAPE, E-CLK-NEEDS-PLAN-SKILL, E-CLK-LIST, E-CLK-NO-DUE-DATE, E-CLK-PREVIOUS-MISSING; exit 3 is E-CLK-PAGE-CAP, E-CLK-RATE-LIMITED, E-CLK-READ; exit 4 is E-CLK-RUN-LOCKED, E-CLK-PLAN-NOT-READY, E-CLK-AUTH, E-CLK-WRITER, E-CLK-STATE-INVALID, E-CLK-IMPORT-UNMATCHED, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-APPROVAL-REFUSED, E-CLK-APPROVAL-STALE; exit 5 is the two waits and `awaiting-approval`. A 401 or 403 is E-CLK-AUTH, except that a 401 or 403 on a task read where `GET /user` still works is recorded as `inaccessible` and is never a stop (clickup_api.py:315-322, iterclick.py:1585-1599); a 4xx other than 401, 403, 429 (or an answer that is not a JSON object) on the S0 list read is E-CLK-LIST; a task that is not found or hidden is recorded as `missing` or `inaccessible` and never a stop; a 429 on a GET whose wait is within the maximum wait is waited for and tried once more; every other failed read (a second 429, a wait or a rate-limit pause over the maximum wait, a 5xx, another 4xx, a lost connection, an answer that is not JSON) stops at once as E-CLK-READ or E-CLK-RATE-LIMITED (clickup_api.py:164-166, :172, :186-195, :214-224, :241-256, :315-325).
- Step facts: ClickUp is read at S0 (`intake`, `import`), S1 (`read`), S2 (`derive`, only the read-back of an adopted create), S9 (`finish`, one listing) and by `--status`; `texts`, `preview` and `resume` send no request. E-CLK-PAGE-CAP stops only `read` and `--status` (a note at S9, never raised by `derive`). E-CLK-APPROVAL-STALE is raised in this version by `preview` (S4). E-CLK-IMPORT-UNMATCHED is raised only at S0. E-CLK-PREVIOUS-MISSING is raised at S0 and at S2. In a `--plan-run` start E-CLK-AMBIGUOUS and E-CLK-UNMAPPED-MATCH make the outcome `awaiting-approval` (exit 5), not `partial`. `RESUMABLE` (iterclick.py:652-660) holds exactly E-CLK-RATE-LIMITED, E-CLK-READ, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-AMBIGUOUS. A run is blocked only by `texts --check` with the cause `install-changed` (`_block_run`, :2578-2584, called at :2628-2629): it then refuses every later verb including `resume` (`refuse_if_blocked` :826-834, :3006) and its `next` is the start command. `texts --prepare` raises a plain stop and `lib/texts.py` returns any cause word the planning driver prints.
- The two shared cells of the error data: `data/error-codes.json` holds `code`, `exit`, `kind`, `steps`, `meaning` and `told` for each code; `refs/errors.md` has five columns (Code, Exit, Kind, Steps, Told) and no Meaning column, and the protocol test compares exactly those five (tests/skills/test_iteration_clickup_protocol.py:336-345). So only `told` and `steps` (with `exit` and `kind`) are kept equal between the data and `refs/errors.md`; `meaning` lives in the data only and is checked by reading it against the code. Do not add a Meaning column.
- Bans for every task: no live ClickUp call and no ClickUp token printed anywhere; no GitHub write of any kind (the one allowed write, a normal push of the branch, is made by the supervising session after the executor ends); no pull request; any file that is reported is created as a header stub first and filled section by section (the result file is already such a stub).
- Not done by any task here: after the executor ends, the supervising session stages `.dev/tasks` (`git add .dev/tasks`; never anything under `.claude/`), runs the independent reads and pushes the branch normally. The independent reads: each changed file is given to a separate fresh reviewer that has not seen the edit notes; that reviewer reads every sentence against the whole function it names; edit and review repeat until a reviewer finds none that matter, within three attempts per file; then the supervising session stops and writes down what is left, and records per file what changed and how many disagreements each independent read found.
- Rules of the house for every task: no size number is a limit anywhere (no new "at most N", no count of lines or files as a rule); plain English; no em dash or en dash (in Python tests write them as escapes, as the existing files do); the told and meaning cells of `data/error-codes.json` may not contain the phrases of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` in `tests/skills/iteration_clickup/test_data_files.py` ("after its retries", "nothing was written", "nothing more was written", "nothing was sent"), so write "wrote nothing to ClickUp" and not "nothing was written"; `uv run` for Python; ruff pinned `0.15.20` (`uvx ruff@0.15.20 check` and `format --check` on every changed Python file); never stage anything under `.claude/`; run `make sync-dev` then `make verify-sync` after a change under `src/superclaude/`.

## Phase 1: The told sentences, their data and a test that pins them

## Task 1: Make the told, meaning and steps cells of the first group of codes true, in the data and in refs/errors.md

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

## Task 2: Make the told, meaning and steps cells of the second group of codes true, in the data and in refs/errors.md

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

## Task 3: Add a test that fails when a told sentence says "run resume" for a code or cause the driver refuses to resume

Depends on: Task 2

In `tests/skills/iteration_clickup/test_data_files.py` add a check function and its test, in the style of `check_error_codes` (a check returns a list of problems; the real data gives an empty list; a paired negative breaks one thing in a copy and the same function reports it). Rules: (a) read `RESUMABLE` from the driver source `SKILL/scripts/iterclick.py` with `ast` (never a copied list) and the code written into `state.json` key `blocked` by `_block_run` (resolve the module constant `_WORKER_STALLED`); (b) every code whose told sentence contains the phrase "run resume" must be in `RESUMABLE`; a told sentence that names a take-over through resume uses other words ("resume with its take-over flag") and is not matched by the phrase; (c) the told sentence of the blocked code must also say that a new run is needed for the blocked cause (`install-changed`); (d) a code that appears in no raise site of the driver or libraries (the unbuilt S5 to S8 codes; today E-CLK-WRITE-UNKNOWN) may keep "run resume" only through a named closed exception set in the test, and the test fails when a code of that set is raised by the driver (so building the step removes the exception). Failing cases: a told sentence with "run resume" for a code outside `RESUMABLE`; the blocked code's sentence without the new-run clause (the sentence of C-1d, "Fix the cause and run resume.", must be reported); a code in the exception set that the driver raises.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes, and the new failing cases show the check reports the C-1d sentence for E-CLK-WORKER-STALLED and a "run resume" sentence of a code outside `RESUMABLE`.
- The check reads `RESUMABLE` and `_block_run` through `ast` from `scripts/iterclick.py` (no copied list) and does not import the driver's side effects; the real E-CLK-RUN-LOCKED told sentence (which names a take-over through resume) is not reported.
- `uvx ruff@0.15.20 check` and `uvx ruff@0.15.20 format --check` on `tests/skills/iteration_clickup/test_data_files.py` pass; the file holds no em dash, no en dash and no size number as a limit.

## Phase 2: The protocol file and the refs

## Task 4: Correct the Error handling table and waits of SKILL.md

Depends on: Task 2

Edit `SKILL/SKILL.md` (the `## The three waits` list and the `## Error handling` table and its lead paragraph; do not touch other sections). Read list A D-18, D-27, D-33, D-35 and list B D-3, D-5, D-10, the verification's Med-2 and Note-5, then the code lines they cite. Required content:

- Row "Setup is refused at S0" (line 108): the config codes can also stop later verbs, `resume` and `status`; say so (list A D-27).
- Row "A run file or the state folder cannot be read" (line 110): `read` writes no `live/` file when it stops, and a `preview` that stops before its machine-file loop (an input missing, `texts.md` not complete, or a failure while it builds its parts) writes none of its files; one that stops at the machine-file check (iterclick.py:2845-2847) has written the machine files before the failing one (R1-F1); a `preview` that stops at its digest check (E-CLK-APPROVAL-STALE or E-CLK-STATE-INVALID, iterclick.py:2854-2871) has already written its machine files and owner files (Med-2).
- Row "A read of ClickUp fails or does not end" (line 111): E-CLK-STATE-INVALID also stops S9, and E-CLK-PAGE-CAP also stops `--status` (Note-5).
- Row "The text step fails" (line 112): after the causes `install-changed` and `prompt-marker` start a new run; after any other cause `resume` starts S3 again at `texts --prepare`.
- Row "Approvals and writes, which this version does not build" (line 114): three codes are raised here: `intake` raises E-CLK-APPROVAL-REFUSED for a refused iteration-key ruling, `preview` can raise E-CLK-APPROVAL-STALE, and E-CLK-UNMAPPED-MATCH is a finding of S2; the others are answered with the fixed sentence of `refs/approve.md`.
- The waits list: for E-CLK-AMBIGUOUS the person settles the tasks in ClickUp and then resumes with the refresh flag.
- One sentence under the table says every verb that takes `--run` can also stop with E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID and, in a blocked run, E-CLK-WORKER-STALLED (list A D-33).

Acceptance criteria:
- Every changed sentence is true against the driver lines named in the entries read; the Codes column of the table still lists each of the 32 codes exactly where the protocol test expects.
- `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/commands/test_iteration_clickup_command.py -q` passes.
- No size number is stated as a limit; no em dash or en dash is added; `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).

## Task 5: Correct the Stops sections and exit sentences of the refs

Depends on: Task 2

Edit these refs of `SKILL/refs/`: `read.md` (the Stops list: line 34 E-CLK-AUTH also covers an unset token and a failed `GET /user` re-check; line 35 E-CLK-RATE-LIMITED gets the third way, an earlier answer with `X-RateLimit-Remaining` 0 whose reset is over the maximum wait away so the next call is not sent, clickup_api.py:241-256, which is the verification's Med-1), `intake.md` (line 38: only a 4xx other than 401, 403 and 429 or an answer that is not a JSON object on the list read is E-CLK-LIST, a 5xx or a lost connection is E-CLK-READ; iterclick.py:1309-1337; also the clause on resume at S0 if a sentence there is false), `import.md` (Stops: E-CLK-ITERATION-KEY as a wait, E-CLK-PREVIOUS-MISSING and E-CLK-PLAN-SHAPE for a receipt with bare numbers; list A D-34), `texts.md` (an end check that fails for a cause other than guard-not-run stops at once; list A D-36), `derive.md` and `preview.md` (Stops that the code can give: list A D-20, D-33, D-10), `apply.md` (line 10: E-CLK-APPROVAL-STALE is also raised by `preview`). Read the entries named, then the whole function each sentence names, before editing; leave a sentence that is already true.

Acceptance criteria:
- `refs/read.md` gives all three ways E-CLK-RATE-LIMITED is raised, each with the clickup_api.py behaviour it comes from.
- Each Stops or exit sentence of the six refs is true against the driver; `refs/apply.md` no longer lists E-CLK-APPROVAL-STALE as raised only by unbuilt steps.
- `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/skills/iteration_clickup/test_inputs_contract.py -q` passes; no em dash, no en dash, no size number as a limit; `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).

## Task 6: Pin the first sentence of the planning-run read section against the false "read, never written"

Depends on: Task 5

In `tests/skills/iteration_clickup/test_inputs_contract.py` (the verification's Note-1) add a check so that a copy of `SKILL/refs/return-contract.md` whose first sentence of `## What this skill reads of a planning run` says the planning run folder is "read, never written" is reported, and that the real sentence names the one file this skill writes there, `clickup/return-contract.yaml` (`lib/state.py` `write_contract`, :770-791). Follow the style of `check_read_section` and its failing-case test `test_the_read_section_check_fails_on` (a paired negative that puts the old sentence back and expects a report). Do not change the ref's meaning.

Acceptance criteria:
- `uv run pytest tests/skills/iteration_clickup/test_inputs_contract.py -q` passes and the new failing case reports the sentence "read, never written".
- `uvx ruff@0.15.20 check` and `format --check` on `tests/skills/iteration_clickup/test_inputs_contract.py` pass; no em dash, no en dash, no size number as a limit.

## Phase 3: The design page and its copy

## Task 7: Make the exit-code sentences of the design true

Edit `docs/designs/sc-iteration-clickup.md` lines 499, 843 and 1062 and the last clause of row 866, and the same lines of the tracked copy `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (501, 845, 1064, 868); the edited text of each place is identical in the page and the copy. Read list A D-1 to D-4 and the verification's B-1 (its suggested wording is a lead), then the code facts in the Constraints. State for each exit value what the code does: exit 1 (`partial` for a finding that is not a stop or a step left unfinished, a write that did not read back, an exception no rule names; a failed text check is exit 4), exit 2 (usage, config and the other input errors of its codes), exit 3 (a ClickUp read did not finish, with the 429 retry rule, the stops at once, and "nothing is written to ClickUp after it", a failed GitHub read and a task not found or hidden never being a stop), exit 4 (adds the token refused, a state folder or plan that cannot be trusted, a failed text step), exit 5. A 401 or 403 is E-CLK-AUTH (4) except on a task read where `GET /user` still works (recorded as `inaccessible`, never a stop), and a refused list read at S0 is E-CLK-LIST (2). The three sentences agree with each other and with the code table of the page; row 866's last clause says the same as the exit-3 sentence.

Acceptance criteria:
- Each clause of the four edited places is true against `clickup_api.py`, `iterclick.py` and `data/error-codes.json` (every code's exit value stated matches the data).
- The edited lines of the page and the copy are identical after the line shift: the diff of the two files shows no difference on these lines.
- No em dash, en dash or size number as a limit is added; `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).

## Task 8: Correct the finding and outcome rules, the failure matrix and the code table of the design

Depends on: Task 1, Task 2, Task 7

Edit `docs/designs/sc-iteration-clickup.md` and its tracked copy in the places list A names for these entries (page line numbers): the finding and stop definitions and the "every stop ... 32 codes" sentence (lines 804 to 810; list A D-5, D-38), the failure matrix (806 to 841: rows 816, 817, 818, 827, 829, 831, 832, 833; list A D-8, D-12, D-13, D-16, D-22, D-24, D-29, D-37), the code table (845 to 881: the Steps and Meaning cells of the codes Task 1 and Task 2 changed, so the page agrees with `data/error-codes.json`; list A D-9 to D-17, D-21, D-23, D-25 to D-28) and the outcome table (about 932 to 937; list A D-6). Where a design sentence states a safety rule that the driver contradicts, stop and write the question into the result file instead of changing the rule (list A D-24 is a case to judge: the driver stops where the page says other iterations go on; stopping is the safe side, so correct the text and record it). The page and the copy get the same edits.

Acceptance criteria:
- For each of the 32 rows of the code table the exit value and the set of steps agree with `data/error-codes.json` (the page's formatting may differ), and each Meaning cell is true against the code; the E-CLK-APPROVAL-STALE and E-CLK-LIST rows carry the corrections of Tasks 1 and 2.
- Each corrected matrix and outcome row is true against the driver lines named in the list A entries; the page no longer says that E-CLK-AMBIGUOUS or E-CLK-UNMAPPED-MATCH make a `--plan-run` start `partial`, no longer says E-CLK-PAGE-CAP is raised at S2, and no longer says other iterations are unaffected by one unreadable iteration.
- The page and the copy differ on the edited lines only by the line shift; no em dash, en dash or size number as a limit is added.

## Task 9: Correct the step table, the verb table and the remaining stop sentences of the design

Depends on: Task 8

Edit `docs/designs/sc-iteration-clickup.md` and its tracked copy: the step table rows for S0, S2, S3, S4 and S9 (about lines 484 to 493: list A D-10, D-31, D-20 and the verification's Note-5, where the S9 stops cell must also name E-CLK-STATE-INVALID), the verb table "Stops and waits it can give" (1067 to 1079: list A D-10, D-11, D-19, D-20, D-32, D-39), line 543 (list A D-14), the "other iterations are not affected" sentences at 334, 528 and 1284 (list A D-24), row 1025 (list A D-27, D-30: a receipt that cannot be read is E-CLK-STATE-INVALID), and row 1245 (list A D-22). Judge the adjacent items of list A (808, the `code=` clause of 1062, the command file's line 36) against the code and fix those that are false in the design; a sentence the page makes on purpose about a later increment stays.

Acceptance criteria:
- Every stop or wait named in the step table and the verb table for a step or verb that this version builds can be raised by that verb under the driver, and every stop the driver can raise for that verb (list A Part 1, A1) is named or covered by the sentence that says every verb with `--run` can also stop with the generic codes.
- A stop or wait named for a step or verb this version does not build (S5 to S8, the `apply` and `ruling` verbs, the C-0 probe write half) stays, and the row says it belongs to a later increment.
- The page and the copy differ on the edited lines only by the line shift; `diff` of the two files shows no new difference other than the known name and id lines.
- No em dash, en dash or size number as a limit is added; the planning worktree copy of the design is not touched.

## Phase 4: The report and the repo checks

## Task 10: Fill the result file, stage the task packages and run the repo checks

Depends on: Task 3, Task 6, Task 9

Fill the sections of `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1e.md` (already a stub: edit its placeholders, do not recreate the file): the plan, its review and the executor; what changed per file; the two lists summarised with their counts (a: the places that say what an exit code means or which code stops which step, from list A; b: every told sentence and `next` pair, from list B), saying for each disagreement of `c1e-list-a.md` (D-1 to D-39) and `c1e-list-b.md` (D-1 to D-23) whether it was fixed, left on purpose with the reason, or is a code defect not fixed (a section "Code defects found, not fixed" listing the `next` and escalation defects named in the source and the planning-driver mismatch); per finding of the verification (B-1, B-2, Med-1, Med-2, Note-1 to Note-5); the Note-2 correction (the C-1d result file said 21 new tests, 20 are new: 12 in `test_inputs_contract.py` and 8 in `test_data_files.py`; 21 came from a baseline that lacked `test_frontmatter_delimiters.py`); the note that the planning worktree's copy of the design is now behind the tracked copy; deviations; not verified. Leave the section for the independent reads' disagreement counts as a placeholder that the supervising session fills. Then run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uvx ruff@0.15.20 check` and `format --check` on every changed Python file, and `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG uv run pytest tests/skills/iteration_clickup tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/commands/test_iteration_clickup_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_frontmatter_delimiters.py -q`, writing each output to a log under `./artifacts/`; name every failure and say whether it also fails on the base commit `817d6a4f1`. Stage the task packages with `git add .dev/tasks` (no push, no commit, no pull request; the supervising session pushes).

Acceptance criteria:
- The result file has no placeholder left except the one for the independent reads' counts, and every disagreement of the two list files has a stated disposition.
- `./artifacts/t10-sync-dev.log`, `./artifacts/t10-verify-sync.log`, `./artifacts/t10-lint-architecture.log`, `./artifacts/t10-ruff.log` and `./artifacts/t10-tests.log` exist; verify-sync and lint-architecture exit 0; the seven pytest targets show no failure that is new against the base commit.
- `git status --short` shows `.dev/tasks` staged and no path under `.claude/` staged or listed, and `git diff HEAD -U0 -- src tests docs` adds no line that matches `at most [0-9]|MAX_LINES|<= [0-9]+ lines`.
