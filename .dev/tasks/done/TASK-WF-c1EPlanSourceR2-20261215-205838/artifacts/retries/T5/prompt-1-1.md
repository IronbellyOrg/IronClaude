efb51099c4dc5372602447afbdf29d1a89a337e6
Review one task for spec compliance.

Task brief: ## Task 5: Correct the Stops sections and exit sentences of the refs

Depends on: Task 2

Edit these refs of `SKILL/refs/`: `read.md` (the Stops list: line 34 E-CLK-AUTH also covers an unset token and a failed `GET /user` re-check; line 35 E-CLK-RATE-LIMITED gets the third way, an earlier answer with `X-RateLimit-Remaining` 0 whose reset is over the maximum wait away so the next call is not sent, clickup_api.py:241-256, which is the verification's Med-1), `intake.md` (line 38: only a 4xx other than 401, 403 and 429 or an answer that is not a JSON object on the list read is E-CLK-LIST, a 5xx or a lost connection is E-CLK-READ; iterclick.py:1309-1337; also the clause on resume at S0 if a sentence there is false), `import.md` (Stops: E-CLK-ITERATION-KEY as a wait, E-CLK-PREVIOUS-MISSING and E-CLK-PLAN-SHAPE for a receipt with bare numbers; list A D-34), `texts.md` (an end check that fails for a cause other than guard-not-run stops at once; list A D-36), `derive.md` and `preview.md` (Stops that the code can give: list A D-20, D-33, D-10), `apply.md` (line 10: E-CLK-APPROVAL-STALE is also raised by `preview`). Read the entries named, then the whole function each sentence names, before editing; leave a sentence that is already true.

Acceptance criteria:
- `refs/read.md` gives all three ways E-CLK-RATE-LIMITED is raised, each with the clickup_api.py behaviour it comes from.
- Each Stops or exit sentence of the six refs is true against the driver; `refs/apply.md` no longer lists E-CLK-APPROVAL-STALE as raised only by unbuilt steps.
- `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/skills/iteration_clickup/test_inputs_contract.py -q` passes; no em dash, no en dash, no size number as a limit; `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).

AC ids, in source order:
T5.AC1: `refs/read.md` gives all three ways E-CLK-RATE-LIMITED is raised, each with the clickup_api.py behaviour it comes from.
T5.AC2: Each Stops or exit sentence of the six refs is true against the driver; `refs/apply.md` no longer lists E-CLK-APPROVAL-STALE as raised only by unbuilt steps.
T5.AC3: `uv run pytest tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/skills/iteration_clickup/test_inputs_contract.py -q` passes; no em dash, no en dash, no size number as a limit; `git diff -- src/superclaude/skills/sc-iteration-clickup-protocol/scripts` is empty (R2-F3).
Global constraints: - Text only. Do not change `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (driver and libraries), the planning skill or its tests, or any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`. Where a true sentence disagrees with the driver's `next` field, make the sentence true and record the driver defect in the result file. The skill folder is called SKILL below: `src/superclaude/skills/sc-iteration-clickup-protocol`. The design page is `docs/designs/sc-iteration-clickup.md`; its tracked copy is `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` (the copy's line numbers are the page's plus 2 after line 17; the two differ on purpose only in names and ids; make the same text edit in both and check with `diff`). The planning worktree's copy of the design is not touched.
- Evidence: the two lists `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-a.md` (exit codes and steps; Part 3 entries "D-n" are called list A D-n here) and `.dev/brainstorms/20261210-iteration-clickup-skill/c1e-list-b.md` (told sentences and `next`; list B D-n), and the verification `../iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-3.md` (a read-only sibling checkout; the two lists carry the content a task needs, R2-F2) section 6 (B-1, B-2, Med-1, Med-2, Note-1 to Note-5). Each entry names the code lines it relies on. Before writing a sentence, read the entry and re-read every cited code line in `scripts/`; the lists are leads and may be wrong, the code decides. A sentence the code cannot back is not written.
- Code facts that every task relies on (all in `scripts/iterclick.py` and `scripts/lib/clickup_api.py`, re-read them): a stop's exit value is `_CODES[code]["exit"] or 2` (iterclick.py:973); an exception no rule names is exit 1 with no code (:973, :1047); usage is exit 2; `finish` ends 0 for `complete`, 5 for `awaiting-approval`, 1 for `partial` (:3658-3663). By exit value in this version: exit 1 is `partial` and the unexpected stop; exit 2 is usage, E-CLK-RUN-NOT-FOUND, E-CLK-CONFIG-MISSING, E-CLK-CONFIG-INVALID, E-CLK-NO-TOKEN, E-CLK-PLAN-SHAPE, E-CLK-NEEDS-PLAN-SKILL, E-CLK-LIST, E-CLK-NO-DUE-DATE, E-CLK-PREVIOUS-MISSING; exit 3 is E-CLK-PAGE-CAP, E-CLK-RATE-LIMITED, E-CLK-READ; exit 4 is E-CLK-RUN-LOCKED, E-CLK-PLAN-NOT-READY, E-CLK-AUTH, E-CLK-WRITER, E-CLK-STATE-INVALID, E-CLK-IMPORT-UNMATCHED, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-APPROVAL-REFUSED, E-CLK-APPROVAL-STALE; exit 5 is the two waits and `awaiting-approval`. A 401 or 403 is E-CLK-AUTH, except that a 401 or 403 on a task read where `GET /user` still works is recorded as `inaccessible` and is never a stop (clickup_api.py:315-322, iterclick.py:1585-1599); a 4xx other than 401, 403, 429 (or an answer that is not a JSON object) on the S0 list read is E-CLK-LIST; a task that is not found or hidden is recorded as `missing` or `inaccessible` and never a stop; a 429 on a GET whose wait is within the maximum wait is waited for and tried once more; every other failed read (a second 429, a wait or a rate-limit pause over the maximum wait, a 5xx, another 4xx, a lost connection, an answer that is not JSON) stops at once as E-CLK-READ or E-CLK-RATE-LIMITED (clickup_api.py:164-166, :172, :186-195, :214-224, :241-256, :315-325).
- Step facts: ClickUp is read at S0 (`intake`, `import`), S1 (`read`), S2 (`derive`, only the read-back of an adopted create), S9 (`finish`, one listing) and by `--status`; `texts`, `preview` and `resume` send no request. E-CLK-PAGE-CAP stops only `read` and `--status` (a note at S9, never raised by `derive`). E-CLK-APPROVAL-STALE is raised in this version by `preview` (S4). E-CLK-IMPORT-UNMATCHED is raised only at S0. E-CLK-PREVIOUS-MISSING is raised at S0 and at S2. In a `--plan-run` start E-CLK-AMBIGUOUS and E-CLK-UNMAPPED-MATCH make the outcome `awaiting-approval` (exit 5), not `partial`. `RESUMABLE` (iterclick.py:652-660) holds exactly E-CLK-RATE-LIMITED, E-CLK-READ, E-CLK-WORKER-STALLED, E-CLK-TEXT-CHECK, E-CLK-AMBIGUOUS. A run is blocked only by `texts --check` with the cause `install-changed` (`_block_run`, :2578-2584, called at :2628-2629): it then refuses every later verb including `resume` (`refuse_if_blocked` :826-834, :3006) and its `next` is the start command. `texts --prepare` raises a plain stop and `lib/texts.py` returns any cause word the planning driver prints.
- The two shared cells of the error data: `data/error-codes.json` holds `code`, `exit`, `kind`, `steps`, `meaning` and `told` for each code; `refs/errors.md` has five columns (Code, Exit, Kind, Steps, Told) and no Meaning column, and the protocol test compares exactly those five (tests/skills/test_iteration_clickup_protocol.py:336-345). So only `told` and `steps` (with `exit` and `kind`) are kept equal between the data and `refs/errors.md`; `meaning` lives in the data only and is checked by reading it against the code. Do not add a Meaning column.
- Bans for every task: no live ClickUp call and no ClickUp token printed anywhere; no GitHub write of any kind (the one allowed write, a normal push of the branch, is made by the supervising session after the executor ends); no pull request; any file that is reported is created as a header stub first and filled section by section (the result file is already such a stub).
- Not done by any task here: after the executor ends, the supervising session stages `.dev/tasks` (`git add .dev/tasks`; never anything under `.claude/`), runs the independent reads and pushes the branch normally. The independent reads: each changed file is given to a separate fresh reviewer that has not seen the edit notes; that reviewer reads every sentence against the whole function it names; edit and review repeat until a reviewer finds none that matter, within three attempts per file; then the supervising session stops and writes down what is left, and records per file what changed and how many disagreements each independent read found.
- Rules of the house for every task: no size number is a limit anywhere (no new "at most N", no count of lines or files as a rule); plain English; no em dash or en dash (in Python tests write them as escapes, as the existing files do); the told and meaning cells of `data/error-codes.json` may not contain the phrases of `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` in `tests/skills/iteration_clickup/test_data_files.py` ("after its retries", "nothing was written", "nothing more was written", "nothing was sent"), so write "wrote nothing to ClickUp" and not "nothing was written"; `uv run` for Python; ruff pinned `0.15.20` (`uvx ruff@0.15.20 check` and `format --check` on every changed Python file); never stage anything under `.claude/`; run `make sync-dev` then `make verify-sync` after a change under `src/superclaude/`.
Start sha: efb51099c4dc5372602447afbdf29d1a89a337e6
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
index 49bae3c46..ac2498f32 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/apply.md
@@ -7,4 +7,4 @@ What the session does now:
 - The driver has no `apply` verb. After `preview` a run goes to `finish` (`refs/return-contract.md`).
 - A message that asks to create, close, comment on or change anything in ClickUp is answered with "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." and no verb is run for it.
 
-Codes of these steps, not built in this version: `E-CLK-APPROVAL-STALE`, `E-CLK-NOT-APPROVED`, `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED` and `E-CLK-DRIFT`. `E-CLK-UNMAPPED-MATCH` is a finding of S2 in this version (`refs/derive.md`); the data file lists S6 for it too.
+Codes of these steps, not built in this version: `E-CLK-NOT-APPROVED`, `E-CLK-WRITE-UNKNOWN`, `E-CLK-WRITE-FAILED` and `E-CLK-DRIFT`. `E-CLK-APPROVAL-STALE` is also a code of these steps, but `preview` already raises it in this version (`refs/preview.md`). `E-CLK-UNMAPPED-MATCH` is a finding of S2 in this version (`refs/derive.md`); the data file lists S6 for it too.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
index 63b89080e..2bb09097b 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/derive.md
@@ -32,6 +32,9 @@ A listed task is an unmapped match when its id is in no journal or mapping, no i
 
 - `E-CLK-STATE-INVALID`: an iteration's journal or mapping cannot be read.
 - `E-CLK-PREVIOUS-MISSING`: the previous iteration has no `mapping.json`.
+- `E-CLK-PLAN-SHAPE`: the plan lists a feature twice, gives one person two tasks in one feature, puts a story on more than one wanted task, or its feature items or issues do not match its stories (iterclick.py `_check_plan`).
+- `E-CLK-CONFIG-INVALID`: a person with a task in the plan has no `people` entry in the run's copy of the team file.
+- `E-CLK-RUN-LOCKED`: a held `writer.lock`.
 - `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a read-back by id fails other than as not found or refused.
 
 ## What derive writes
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
index a310bb3bf..29e972391 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/import.md
@@ -32,4 +32,6 @@ A bare number gets a repository from `default_repo` only when the entry's handof
 
 - `E-CLK-STATE-INVALID`: a receipt that cannot be read as JSON, lists no item, or has an item shape this skill does not know.
 - `E-CLK-RUN-LOCKED`: a held `writer.lock`.
+- `E-CLK-ITERATION-KEY` (a wait): the key or the dates of a receipt entry's iteration belong to another iteration. No ruling is taken for it; correct the entry (`refs/intake.md`).
+- `E-CLK-PREVIOUS-MISSING` or `E-CLK-PLAN-SHAPE`: the handoff folder of an entry whose receipt has bare issue numbers does not exist, or its `stories.json` is missing or has a shape this skill does not know.
 - `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`: a ClickUp read that fails other than as not found or refused. It stops the verb before any event of that receipt is written.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
index 60ec714fc..7ddee013d 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
@@ -35,7 +35,7 @@ Before step 6 there is no run folder, so no run file is written there.
 5. The state root exists, is writable and sits in no git checkout (else `E-CLK-STATE-INVALID`). The iteration key is looked up or assigned (a ruling given with the start applies here; a held `writer.lock` is `E-CLK-RUN-LOCKED`). A key or dates that belong to another iteration are the wait `E-CLK-ITERATION-KEY`, and at this step no run folder is made.
 6. The run folder and its first files are made: `state.json`, the `record.md` stub, `run.lock`, `config.lock.json` (the verbs with `--run` read this copy of the team file) and `facts.json`.
 7. The token's ClickUp user must be the team file's `writer`: else `E-CLK-WRITER` (`E-CLK-AUTH` when ClickUp refuses the token).
-8. The target list reads, sits in `folder_id` and holds the `status_open` and `status_closed` words (`E-CLK-LIST`; a missing word is `E-CLK-CONFIG-INVALID` naming the key). The workspace roster reads; the approver is the plan's approver and each person with a task has a `people` entry on the roster (`E-CLK-CONFIG-INVALID` naming the key path). A due time that the time zone skips or repeats on the end date is `E-CLK-CONFIG-INVALID` naming `due_local_time`. Another failed read is `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`.
+8. The target list reads, sits in `folder_id` and holds the `status_open` and `status_closed` words (`E-CLK-LIST`: an answer of 404 or another 4xx other than 401, 403 and 429, an answer that is not a JSON object, or a list in another folder; a 5xx or a lost connection on that read is `E-CLK-READ`; a missing word is `E-CLK-CONFIG-INVALID` naming the key). The workspace roster reads; the approver is the plan's approver and each person with a task has a `people` entry on the roster (`E-CLK-CONFIG-INVALID` naming the key path). A due time that the time zone skips or repeats on the end date is `E-CLK-CONFIG-INVALID` naming `due_local_time`. Another failed read is `E-CLK-AUTH`, `E-CLK-RATE-LIMITED` or `E-CLK-READ`.
 9. `inputs/plan-projection.json` is written.
 10. Each receipt of `receipt_imports` not yet imported is imported (`refs/import.md`).
 11. The previous iteration is resolved: the `--previous` folder, else the index entry with the latest end date before this start; `--previous none` records none. A named folder no record names, or a previous iteration with no `mapping.json` or no handoff folder on record, is `E-CLK-PREVIOUS-MISSING`. With no flag and no earlier entry the line says `previous=not-named` and part 4 of the preview holds the sentence that gives both commands to start again.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
index cd14a74d0..51ec2d19c 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/preview.md
@@ -4,6 +4,11 @@ Read when `preview` is next. `preview --run <run folder>` makes no request to Cl
 
 It reads `desired.json`, `rollover.json`, `handmade.json`, the read snapshot `desired.json` names and a `texts.md` whose first line is `Status: complete`. A missing or unreadable input, or a `texts.md` that is not complete, is `E-CLK-STATE-INVALID`, and no file below is written.
 
+## Stops
+
+- `E-CLK-STATE-INVALID` for the inputs above: no file is written. It is also raised when a machine file holds a code field or an approval line (the machine files written before the failing one stay).
+- `E-CLK-APPROVAL-STALE` when an owner file holds no single approval-lines block or cannot be read. By then the machine files and the owner files are written and nothing was approved, so start a new run.
+
 ## What it writes
 
 - `preview.md`: the plain-English report, with five parts (below) and one approval-lines block.
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
index 1e1034f9a..858799f3d 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/read.md
@@ -31,8 +31,8 @@ Every story of the new plan and of the previous iteration that has a repository
 
 ## Stops
 
-- `E-CLK-AUTH`: ClickUp refused the token.
-- `E-CLK-RATE-LIMITED`: ClickUp answered 429 and the helper did not get past it: the wait that the answer asked for was over the maximum wait, or the one retry after a shorter wait was answered 429 too. The line carries `retry_after`. Relay the block's `next` to the person.
+- `E-CLK-AUTH`: ClickUp refused the token (HTTP 401 or 403), or no token is set in this shell, or a read of a task was refused and the check of the token with a read of the user failed too.
+- `E-CLK-RATE-LIMITED`: the helper did not get past a rate limit. Three ways: ClickUp answered 429 and the wait that the answer asked for was over the maximum wait; the one retry after a shorter wait was answered 429 too; or an earlier answer said no calls were left (`X-RateLimit-Remaining` 0) and its reset time is over the maximum wait away, so the next call was not sent at all and no 429 came. The line carries `retry_after`. Relay the block's `next` to the person.
 - `E-CLK-READ`: another failed ClickUp read (a network failure, an HTTP error or an answer that is not JSON). Relay the block's `next` to the person.
 - `E-CLK-STATE-INVALID`: a run file or the state root that `read` needs is missing or unreadable.
 
diff --git a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
index 9ea9b3333..2058074d8 100644
--- a/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
+++ b/src/superclaude/skills/sc-iteration-clickup-protocol/refs/texts.md
@@ -21,11 +21,11 @@ Start one worker with `Task` or `Agent`, using exactly the `agent=` name. The sp
 
 ## 3. texts --check
 
-`texts --run <run folder> --check`. It runs the planning driver's end check (`worker --step S3 --end-check --caller-run <run folder>`) and compares the run folder (outside `guard/` and the verbs' own bookkeeping files) and the iteration's records with what `--prepare` saw. A change is `E-CLK-WORKER-STALLED` with cause `foreign-change`, and the files are named in `record.md`. Cause `install-changed` blocks the run: every later verb of that run refuses it, so start a new run. Then each block is judged by six rules: `stub-changed`, `form`, `jargon`, `links`, `counts` and `names`.
+`texts --run <run folder> --check`. It runs the planning driver's end check (`worker --step S3 --end-check --caller-run <run folder>`) and compares the run folder (outside `guard/` and the verbs' own bookkeeping files) and the iteration's records with what `--prepare` saw. A change is `E-CLK-WORKER-STALLED` with cause `foreign-change`, and the files are named in `record.md`. Cause `install-changed` blocks the run: every later verb of that run refuses it, so start a new run. An end check that fails for any other cause than `guard-not-run` (for example `driver-missing`, `driver-failed`, `driver-timeout` or `bad-answer`) stops this first `--check` at once with `E-CLK-WORKER-STALLED` and that cause; only a failed text check, `no-output` and `guard-not-run` are given back once. Then each block is judged by six rules: `stub-changed`, `form`, `jargon`, `links`, `counts` and `names`.
 
 - Pass: `ITERCLICK texts ok result=pass items=<n>`. The first line of `texts.md` becomes `Status: complete` and S3 ends.
 - First failure: `ITERCLICK texts ok result=retry failing=<n>` (with `cause=no-output` or `cause=guard-not-run` when that was the reason). Go to step 4.
-- Failure of the replacement job: `E-CLK-TEXT-CHECK` naming the item and the rule, or `E-CLK-WORKER-STALLED` with the cause. Both relay the block's `next` to the person.
+- Failure of the replacement job: `E-CLK-TEXT-CHECK` naming the rule (and the item, when the failure belongs to one), or `E-CLK-WORKER-STALLED` with the cause. Both relay the block's `next` to the person.
 
 ## 4. One replacement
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
