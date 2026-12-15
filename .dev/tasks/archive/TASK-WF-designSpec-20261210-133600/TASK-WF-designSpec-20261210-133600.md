---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261210-133600
version: "1"
priority: Medium
created_date: "2026-12-10"
---

# Observer v0.3 real-traffic validation (issue 1172)

Source: ./source.md
Goal: A dated, counts-only record of the observer dashboard run on real Orca traffic is committed under `.dev/issues/1172/evidence/`, with the two criterion verdicts, the burst-loss decision, the V-8 and sweep result on #706, and every high or medium finding filed on `IronbellyOrg/IronClaude`.

## Constraints

- No product code change. The only repository writes are `.dev/issues/1172/evidence/real-traffic-record-<YYYYMMDD>.md`, `.dev/issues/1172/evidence/questions-extract-<YYYYMMDD>.json` and, only for a document gap, `docs/user-guide/observer.md` (source section 1; merged requirements NFR-007 at `.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/merged-requirements.md`). `.dev/tasks/` is always staged.
- No question text, subject, option label or payload body is ever written to a committed file, an issue comment, a log or a kept temp file. Stdout of every `observe --questions` read and every `sweep run` goes to `/dev/null`; payload files (`check --all` replies, sweep `latest.json`) are read only with `jq` on named keys (source sections 6, 10, 12).
- The observer is used read-only. Orca writes are only `run-create`, `send` and, if the owner's go allows it, one `reply`, all from the dedicated `t1172-test` terminal against test Runs named in the go (source section 6). No write ever targets a production Run.
- `uv run --project <checkout> superclaude` is used only with `observe` and `sweep`; `install` and `update` are never run through it (source section 3).
- Three owner checkpoints stop for a chat answer: the go (Task 3), the production reads and screen session (Task 7) and the decision confirmation (Task 9). The agent does not act for the owner at any of them.
- Every GitHub call passes `--repo IronbellyOrg/IronClaude` (or a `repos/IronbellyOrg/IronClaude/...` path). No Orca `--issue` or `--pr` flag.
- Raw files live in one private temp folder `$T` (mode 700, created in Task 1) and are removed in Task 11. All paths in the record are repo-relative or `$T`-relative.
- Nothing from #727 is built; the 1.105 tests stay with #727.

## Phase 1: Preflight and static verdicts

## Task 1: Create the session workspace and the record with its preflight header

Implement source section 3 (C1). Create `$T` with `mktemp -d /tmp/t1172.XXXXXXXX` (mode 700) and set `CK` to the checkout root and `SC="uv run --project $CK superclaude"`. Create `.dev/issues/1172/evidence/real-traffic-record-<YYYYMMDD>.md` (UTC date of the run) with one heading per acceptance area of merged-requirements section 8 (preflight, go, test terminal, steady, fresh, bursts, production, criterion (a), criterion (b), V-8 and sweep, decision, findings, procedure, done). Fill the preflight header with: UTC start, host, `git -C $CK rev-parse HEAD`, `orca --version`, Orca reachability from `orca status --json`, the `crontab -l` lines that name `superclaude`, the `uv run --project $CK python -c 'import superclaude; print(superclaude.__file__)'` path, `command -v superclaude`, `superclaude --version`, the `rev` from `/opt/uv/tools/superclaude/uv-receipt.toml`, the result of `git -C $CK log <rev>..HEAD -- src/superclaude/cli/observe src/superclaude/cli/sweep`, and `git check-ignore -v $CK/.dev/sweeps/latest.json`. If Orca is not reachable, record "SOURCE UNAVAILABLE" and stop the run here with the done status "blocked".

Acceptance criteria:
- The record file exists at `.dev/issues/1172/evidence/real-traffic-record-<YYYYMMDD>.md` with every heading above and a filled preflight header.
- The import path printed by `uv run --project $CK python -c ...` lies under the checkout, and the header states that the version string 6.1.0 alone does not identify the build.
- The header names whether the PATH build differs from the checkout for `src/superclaude/cli/observe` and `src/superclaude/cli/sweep`.
- `$T` exists with mode 700, and its path is not inside the repository.

## Task 2: Write the static parts of both criterion verdicts

Depends on: Task 1

Covers: REQ-1172003

Implement source section 4 (C2) in the record. Criterion (a), tokens, elapsed time, cost and subtotals not shown as progress: run `grep -n -i -E 'token|subtotal|total spend|spend'` and `grep -n -i -E 'progress|percent|eta|remaining'` over `src/superclaude/cli/observe/view.py`, `render.py`, `export.py`, `parse.py`, `sweepfile.py`, `src/superclaude/cli/sweep/report.py` and `src/superclaude/cli/sweep/classify.py`, quote each command with its hit count, and class every hit (the `CountsToken` render type, argv tokens, `NO_SOURCE_TOKEN` at `src/superclaude/cli/observe/view.py:127`, or a real figure). Cite cost, settled and policy frozen as unavailable at `view.py:127-129` and `:1421-1423`, ages as ages at `view.py:282,296,1176,1299`, and the guide sentence "Elapsed time is not progress, and a missing cost is not zero cost" by its words with the line `grep -n` finds in `docs/user-guide/observer.md`. Criterion (b), confirmed source contracts and marked unsupported coverage: build a table with one row per entry of `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:29-37` and `:41-67`, giving each row "confirmed by code or docs" (with file:line), "pending run" (message id stability, non-consuming read, `--types question` server filter, the 100-row cap after the filter), "still unconfirmed and marked on screen" (with the on-screen wording from code or the guide), or "unconfirmed and not marked" (a gap). Add the read-path facts: fixed templates at `src/superclaude/cli/observe/adapter.py:29-36` and the refusal list at `:34-50`. A gap that is a document line is fixed in `docs/user-guide/observer.md` in this task; any other gap is listed for Task 10.

Acceptance criteria:
- The record's criterion (a) section has four sub-claim rows (tokens, subtotals and total spend, cost and settled and policy frozen, elapsed time), each with a verdict word and the files it names; the elapsed-time row says the live-screen part waits for Task 7.
- The record's criterion (b) section lists every register row of `:29-37` and `:41-67` with exactly one outcome.
- Each gap is either a shown diff of `docs/user-guide/observer.md` or a line in the record's gap list for Task 10.
- No product code file is changed (`git diff --name-only` shows at most the record and `docs/user-guide/observer.md`).

## Phase 2: Test-Run measurements

## Task 3: Ask the owner for the go (owner checkpoint G1)

Depends on: Task 1

Implement source section 5 (C3). Stop and ask the owner once in chat, with context lines, for a go that names: 4 test Runs (steady plus three burst Runs), burst sizes 60, 100 and 130, the fresh message, a total of 312 synthetic sends with a ceiling of 350, and whether one `reply` is allowed. Give the answer lines: Yes; Yes without `reply`; No. Quote the answer with its date in the record's go section. On No, record the done status "blocked" for the measurement steps, skip Tasks 4 to 6 and continue with Task 8.

Acceptance criteria:
- The record's go section quotes the owner's answer and its date, with the Run count, burst sizes, message total and the `reply` decision.
- No Orca write command has run before the go is recorded (the write log in `$T` is empty or absent at this point).

## Task 4: Open the test terminal and run the smoke and steady phases

Depends on: Task 3

Covers: REQ-1172001

Implement source sections 6, 7 (P0 and P1) and 8 (C4 to C6). Create the terminal with `orca terminal create --worktree path:$CK --title t1172-test --json > $T/term.json`, record its handle beside the agent's own `ORCA_TERMINAL_HANDLE` (they must differ), and run every test-Run command through `orca terminal send --terminal <handle> --text "<cmd> > $T/<step>.out 2> $T/<step>.err; echo \$? > $T/<step>.rc" --enter`, reading results only from those files. Create the steady Run with `orca orchestration run-create --objective "t1172 steady" --json`, take an empty first read with `$SC observe --once --questions --run <id> --snapshot $T/p0-r0.json > /dev/null` (it must not be `consumer_fenced`), send one smoke question with `orca orchestration send --to run:<id> --type question --subject <canary body> --body <canary body> --json`, and read again. Use the smoke result to settle the two open points of source section 6 (whether `--from` is needed, and whether `send --json` returns the message id) and the counting method. Then run P1: 20 sends one every 30 s with a read every 15 s between them, and count S, R, read and lost with the `jq` rules of source section 8. Append every write argv to `$T/write.log` with bodies shown as `<canary body>`.

Acceptance criteria:
- The record's test-terminal section shows the terminal handle differs from the agent's own, and the smoke section names the counting method and the `--from` answer.
- The steady table shows attempted, accepted, failed and unresolved sends, S, R, read and lost, gaps between reads, and a completeness status (complete or partial, with the reason).
- `$T/write.log` holds only `run-create` and `send` lines, all against the steady Run id, with no message body text.
- No canary body text appears in the record (`grep -c Q1172-SYNTHETIC-CANARY` on it returns 0).

## Task 5: Run the fresh-question check and the consuming-read guard

Depends on: Task 4

Covers: REQ-1172001, REQ-1172003

Implement source section 7, P2, in the steady Run while it holds fewer than 100 questions. Read R0; send the fresh question; read R1; pause and ask the owner to open `superclaude observe --questions --run <steady id>` in the `t1172-test` tab and close it when done (no agent command runs while the owner's screen is open); wait at least two 15 s intervals; read R2; pause again for the owner's second look. At R0, R1 and R2 also take the fresh id's `delivered_at` from `orca orchestration check --all --types question --run <steady id> --json > $T/p2-chk<k>.json` with `jq` on that one field. If the go allowed it, answer the test question with one `orca orchestration reply` and read R3. If the fresh id is missing at R2, record that the read consumes and list a high finding for Task 10, then stop before Task 7. Fill the criterion (b) rows "pending run" for message id stability and the non-consuming read.

Acceptance criteria:
- The record's fresh section lists the fresh id, the R0, R1 and R2 times and `inWindow` values, the three `delivered_at` values, and the owner's screen windows with their times and the owner's confirmation lines.
- R3 is recorded as "still listed open (documented limit)" or as SKIPPED with the reason.
- The criterion (b) table rows for message id stability and the non-consuming read now carry "confirmed by this run" or "refuted" with the evidence line.

## Task 6: Run the three burst phases

Depends on: Task 5

Covers: REQ-1172001, REQ-1172002

Implement source section 7, P3 to P5. For each burst (60, 100, 130) create a new Run in the test terminal (all reads of the previous Run finished first), take an empty first read, send the burst as fast as the CLI allows, take one read after the last send, then take `orca orchestration check --all --types question --run <id> --json` and count its rows with `jq length`. Record per burst: Run id, attempted, accepted, failed and unresolved sends, S, R, L, send start and end times, rows returned, `windowFull`, and the difference between the direct row count and the snapshot item count ("rows skipped by the parser"). Label the result "post-burst worst case". After the B3 read, ask the owner to open the screen on the B3 Run and report whether the window-full notice shows. Stop and ask for a new go if a rerun would pass the go's total. Fill the criterion (b) rows for the `--types question` filter and the 100-row cap.

Acceptance criteria:
- The record's burst table has three rows, one per Run, with every field above and a completeness status each.
- The expected values (B1 L 0 with the flag off, B2 L 0 with the flag on, B3 L 30 with the flag on) are shown as expectations beside the measured values, not as pass conditions.
- The total sends in `$T/write.log` are at most the total named in the go.
- The owner's report on the window-full notice after B3 is quoted.

## Phase 3: Production and sweep

## Task 7: Collect the owner's production reads and screen session (owner checkpoint G2)

Depends on: Task 5

Covers: REQ-1172001, REQ-1172004

Implement source section 9 (C7), only after Task 5 has passed. Ask the owner in chat, with copyable commands, to run two production reads at least 60 minutes apart from the terminal that already holds a busy coordinator Run (`superclaude observe --once --questions --run <id> --snapshot /tmp/t1172-prod-<n>.json > /dev/null`), and one screen session of at least 15 minutes without `--questions` (`superclaude observe --sweep-dir <checkout>/.dev/sweeps`), checking the five items of merged-requirements FR-017 and giving each finding a severity. Give the answer lines: Done; Not now (continue with Task 8, Task 9 waits); Cannot (record not done, done status "blocked"). Move the two snapshot files into `$T` and count them: per read the UTC time, state or code, row count, `windowFull`, the peak per 15 s and per hour from `createdAt` buckets, and the count of new ids between reads. Production sent and lost are recorded as "unknown". Production Run ids and message ids stay in `$T`.

Acceptance criteria:
- The record's production section has the two dated reads at least 60 minutes apart, with every count above, the label "observed-sample peak" when no new question arrived, and the 2026-11-17 reference rate beside it.
- Production sent and lost read "unknown", and one line says the sent, read and lost figures that meet the record requirement come from the test-Run phases.
- The owner's screen-session report lists the five checks and each finding with a severity and a one-line reason; the elapsed-time row of criterion (a) is completed from it.
- No production Run id or message id appears in the record or the extract.

## Task 8: Run V-8 and the session sweep, and post the result on #706

Depends on: Task 1

Covers: REQ-1172004

Implement source section 10 (C8) from the agent's own terminal, never from `t1172-test`. Take `$SC observe --once --snapshot $T/v8-before.json --sweep-dir $CK/.dev/sweeps > /dev/null`; derive the production Run set with `jq`; use the scheduled `latest.json` only if the three conditions of source section 10 hold, otherwise run `timeout 600 $SC sweep run --root $CK --run <id> [...] > /dev/null 2> $T/sweep-stderr.txt` with one `--run` per production Run of the set; take `$T/v8-after.json` the same way as the first read. Count over Runs in both sets: matched, observer-only, sweep-only and conflicting dispatch ids, ids not of the form `ctx_` plus 12 hex digits, rows with `sweepLifecycle`, `bound_reached`, and the Run counts of each set and of both. Confirm the `latest.json` key list with `jq 'keys'`, then count per session class (with rule and `NOTE_NO_CONTRACT` counts), worktrees by `removable` and `removable_reason`, and `safe_to_close` values, never projecting `asks`. Read `gh issue view 954 --repo IronbellyOrg/IronClaude --json state,title`, select one outcome row of merged-requirements FR-015, and post one comment on #706 with V-8, the sweep counts and the #954 link. Comment on #954 only on the "no contract read" row; a "reproduced with another cause" row goes to Task 10 as a sweep issue.

Acceptance criteria:
- The record's V-8 and sweep section holds every count above, the selected outcome row and the three field meanings kept apart (session class, `removable`, `safe_to_close`).
- At least one shared dispatch id joined; a "matched 0 of 0" result is recorded as "not a V-8 result" and the comment says so.
- The #706 comment URL starts with `https://github.com/IronbellyOrg/IronClaude/issues/706#issuecomment-` and the comment links #954 in every outcome.
- `$T/sweep-stderr.txt` was shown only after `grep -c question` on it returned 0, and no sweep stdout, raw JSON or report text is in the record or a comment.

## Phase 4: Decision, filing and record

## Task 9: Record the burst-loss decision, confirm it with the owner (checkpoint G3) and tell #726 and #727

Depends on: Task 6, Task 7

Covers: REQ-1172002

Implement source section 11 (C9). Apply the rule to the B3 result: lost greater than 0 gives "file a fix issue"; lost 0 gives "no loss observed at the measured rates"; B3 not completed gives "not decided: burst check incomplete" and the done status "blocked". On "file a fix issue", re-read `orca orchestration check --help` and file one issue on `IronbellyOrg/IronClaude` whose body gives the measured loss, the production peak, the 60 s worst gap, the one-call no-paging read, and the rules that the fix stores no question text (ids and counts only) and keeps the observer read-only. A loss in B1 or B2 is listed as a separate high finding for Task 10. Ask the owner in chat to confirm the recorded decision (answer lines: Yes; No, with the owner's own decision recorded and the mismatch noted), then post one comment on #726 and one on #727 with the decision, the burst counts, the fix-issue link and the no-question-text rule.

Acceptance criteria:
- The record's decision section states the decision word that matches the B3 result, the owner's confirmation line with its date, and the fix-issue link when one was filed.
- The fix issue body contains the no-question-text rule and the read-only rule and no question text.
- One comment exists on #726 and one on #727, each on `IronbellyOrg/IronClaude`.

## Task 10: File each high or medium finding and each code gap

Depends on: Task 2, Task 7, Task 8, Task 9

Covers: REQ-1172003, REQ-1172004

Implement source section 12 (C10, issues). Collect the findings of Tasks 2, 5, 6, 7, 8 and 9. For each high or medium finding and each code gap from Task 2, search `gh issue list --repo IronbellyOrg/IronClaude --search "<key words>"` and link an existing issue for the same defect, or file a new one holding the revision, UTC time, safe reproduction commands, expected and observed result, the affected requirement, text-free evidence (counts and ids), a regression expectation and whether it was seen once or repeated. Low findings stay in the record only. A "reproduced with another cause" sweep row from Task 8 is filed here, linking #954, #766 and #939.

Acceptance criteria:
- The record's findings section lists every finding with its severity, and every high or medium one has an issue link on `https://github.com/IronbellyOrg/IronClaude/issues/`.
- Every code gap of the criterion verdicts has an issue link in the verdict section.
- No filed issue body holds question text (`grep -c Q1172-SYNTHETIC-CANARY` on each body draft in `$T/drafts/` returns 0 before posting).

## Task 11: Write the extract file, finish the record, run the leak gate and prepare the #1172 summary

Depends on: Task 10

Covers: REQ-1172001

Implement source sections 8 and 12. Build `.dev/issues/1172/evidence/questions-extract-<YYYYMMDD>.json` with `jq` from the test-Run snapshots only: per phase (smoke, steady, fresh, B1, B2, B3, any rerun) the Run id, phase name, accepted sent id set, unresolved count and the snapshot `questions` group. Finish the record: the procedure as numbered steps written as `Step N` headings or table rows with command, pass condition and actor, and with the Run ids, read gap, burst sizes and message total as named parameters; the done section with the done status ("completed", "completed with filed defects" or "blocked"), the met acceptance lines, the #1171 tick list, the list of steps a #727 release 1.105 test could replace, and "nothing from #727 was built". Run the leak gate: `grep -rc Q1172-SYNTHETIC-CANARY .dev/issues/1172/evidence/ $T/drafts/` returns 0 for every file and `jq '[.. | objects | keys[]] | unique'` on the extract shows only `runId`, `phase`, `sent`, `unresolved`, `questions` and the snapshot group keys (`state`, `observedOpen`, `windowFull`, `retained`, `evicted`, `closureEvidence`, `items`, `id`, `createdAt`, `ageSeconds`, `inWindow`, `code`). Write the #1172 summary draft to `$T/drafts/1172.md` (summary counts, the two verdict lines, the decision and every link; the record permalink is added after the story's push). Close the `t1172-test` terminal. Leave `$T` in place until the #1172 comment is posted after the push, then remove it and state the removal in the record.

Acceptance criteria:
- `ls .dev/issues/1172/evidence/` shows exactly the record and the extract.
- The leak gate passes and its two commands and results are quoted in the record.
- The done section names the status, the met acceptance lines with their record locations, the #1171 tick list and the 1.105 step list.
- `git diff --name-only origin/integration...HEAD` plus the working-tree changes list only `.dev/issues/1172/evidence/`, `.dev/tasks/`, the brainstorm folder and, if changed, `docs/user-guide/observer.md`.
- `$T/drafts/1172.md` exists and is ready to post after the push.
