# Unattended run (`--unattended`)

Loaded **only** when the invocation carries `--unattended` as a standalone argument token (the switch rules are in `~/.claude/commands/sc/implement.md`, section "Unattended mode"). It replaces the clauses named below for that run only. An attended run never loads it, and every other rule of the protocol, `refs/qa.md`, `refs/ledger.md`, `refs/retry.md` and `refs/managed-workspace.md` applies unchanged. The shared worker rules (WC-2 to WC-11) are in `~/.claude/WORKER-CONTRACT.md`.

In this mode nothing asks a person. Each point where the protocol would ask resolves as a documented default or as a `blocked` contract whose `blocked_question` holds the question as data. The run ends with exactly one `write` call that produces `<report-dir>/return-contract.yaml`, once and last. One stop writes no contract: a launch unmet before a task starts (WC-23 of `~/.claude/WORKER-CONTRACT.md`).

`<helper>` below means `uv run --no-project python "<skill base>/scripts/unattended_report.py"`, where `<skill base>` is the directory the loaded skill announces. `<root>` is the checkout root. Pass `--root "<root>"` to `check-dir` and `write` unless the working directory is `<root>`.

## 1. Intake (Wave 0, before anything else)

At the start of Wave 0 run `<helper> parse -- "<raw arguments>"` and read the one JSON object it prints. Exit 2 is a refusal: the object then carries `refusal` (the exact text), `stop_code` (an `E-*` code, or null) and `reason` (or null). Stop on a refusal. The keys of a finished scan are `unattended`, `report_dir`, `report_dir_count`, `plan_review`, `plan_only`, `waive_plan_review`, `source` (the raw source tokens, not classified) and `rest` (the pass-through options).

**Report directory.** The report directory is usable when `report_dir_count` is 1 and `check-dir` accepts it. Run `<helper> check-dir --report-dir <dir>` before any work. Run it again after Wave 0 step 5 has resolved the ledger directory or the package, adding `--ledger-dir <dir>` or `--package <dir>` and `--source <file>`. The check refuses a directory that holds the ledger, the package or the source, and one that already holds a `return-contract.yaml`. Each refusal is one line (`unusable report directory: <reason>`, exit 2).

**Refusals that come before any plan is read.** When the report directory is usable and `parse` finished the line, each of these ends the run with one `write` call that has no `--plan`, no `--tasks-total`, no `--mode`, no `--final-review` and no `--archive` and no `--ledger` (the helper then writes `plan_sha256: null`, `plan_path: null`, `mode: null`, `tasks_total: 0`, `tasks_complete: 0`, `report_path: null`, `artifacts: []`, `final_review: n/a`, `archive: n/a`):

- `E-NO-SOURCE`, `E-SOURCE-MISSING` and `E-LEGACY`: `--stop <code>`, status `failed`, `reason` the bare code.
- `--force`: `parse` reports `stop_code` `E-NO-RULING`. Pass `--stop E-NO-RULING`. The status is `blocked` and the helper writes its own fixed question; no question file is needed.
- A waiver given together with `--plan-review`: `parse` reports `E-PLAN-NOT-REVIEWED` with `reason` `waiver-conflict`. Pass `--stop E-PLAN-NOT-REVIEWED --reason waiver-conflict`. The status is `failed`.

`parse` itself reports only `E-NO-RULING`, `E-LEGACY` and the waiver conflict. `E-SOURCE-MISSING` and the empty-invocation, two-path and `.claude/` path `E-NO-SOURCE` cases come from Wave 0 step 3 of the skill, unchanged, not from `parse`; so a stale managed path still resolves to its `done/` package, and a re-run of finished work still ends as finished. The `E-NO-SOURCE` of an inline prompt comes from the replacement clause below, not from step 3 and not from `parse`.

Which `--report-dir` counts: the helper counts the option among the tokens the switch rules allow (the option prefix, or after a single existing file path), and it keeps scanning after an early refusal.

**Replacement for the inline-prompt bullet of Wave 0 step 3.** Under `--unattended`, leftover non-flag text with no existing path is not an inline prompt. It stops the run with `E-NO-SOURCE` before anything is persisted and before the gate, so no `.dev/implement/<slug>/source.md` is written (a review panel needs a file to read). Write the pre-plan record above with `--stop E-NO-SOURCE`. The other bullets of step 3 stay as they are: `E-SOURCE-MISSING` for a missing path or a directory, and the two-path and `.claude/` path `E-NO-SOURCE` cases.

**Refusals that stay in chat only.** These write no contract, because there is no usable report directory or no finished scan. Print the exact text `parse` or `check-dir` gave, do nothing else, and still send `worker_done --outcome failed` as WC-5 says:

- a missing report directory, `--report-dir` given twice, or an unusable one (the WC-4 text `unattended mode needs exactly one report directory: --report-dir <dir>, or this command's own directory output flag`, or the `check-dir` line);
- `--report-dir`, `--plan-review` or `--plan-only` without `--unattended` (`--report-dir, --plan-review and --plan-only need --unattended`), and `--waive-plan-review` without it (`--waive-plan-review needs --unattended`);
- `--plan-review` given twice (`--plan-review may be given only once`);
- a line the scanner cannot finish (an unbalanced quote: `cannot read the argument line: unbalanced quote`).

This is a stated limit: for these cases the sweep still sees a silent worker, and the contract does not remove that problem.

An empty plan file is a different case: it is `E-NO-TASKS` with a real `--plan` path and its hash. `tasks_total: 0` beside a pre-plan code and `plan_path: null` means that no plan was read.

Then continue Wave 0 through step 4 (read the source and count its tasks: the number passed later as `--tasks-total` is the protocol's own count from step 4, never a count of ledger lines). Managed detection and `E-MANAGED-*` run as the protocol says. A managed plan with `--skip-final-review` is refused here, before any write: `--stop E-ARCHIVE-BLOCKED --reason skip-final-review --final-review skipped --archive blocked`, status `failed`. On a legacy source the flag keeps its meaning.

## 2. The plan-review gate

After source resolution and managed detection, and after the existing `E-MANAGED-REVIEW-FAIL` check, run on every invocation, before any ledger or product write:

`<helper> gate --report <plan-review> --plan <plan path>`

It prints one JSON object (`ok`, `status`, `reason`, `review`, `spec12`, `confirmed`, `check_exit`, `hint`, `waived`) and exits 0 when `ok` is true, else 2. The object holds counts, codes and the report path, never finding text. `<plan path>` is the managed `<slug>.md`, else the source file.

On a refusal, map it to `E-PLAN-NOT-REVIEWED` with `--reason <r>`, where `r` is the gate's `reason`:

| `status` | `reason` | Meaning |
|---|---|---|
| `failed` | `no-report` | the brief gave no `--plan-review` |
| `failed` | `unreadable` | the report is not a readable file |
| `failed` | `not-stoprule` | no stoprule sentinel, or no `verdict:` last line |
| `failed` | `over-cap` | the review number is outside 1 to 4 |
| `failed` | `plan-changed` | the plan changed after the review |
| `failed` | `verifier-missing` | the stoprule verifier is not installed (never a pass) |
| `failed` | `tampered` | the verifier exited non-zero, timed out, or a PASS names a confirmed blocker |
| `failed` | `plan-unreadable` | the plan cannot be read |
| `failed` | `waiver-conflict` | the waiver was given together with a report |
| `blocked` | `fail-review-1`, `fail-review-2`, `fail-review-3`, `fail-review-4` | the panel's last verdict was FAIL at that review |

A `blocked` refusal needs a question file (section 5). For `fail-review-1`, `fail-review-2` and `fail-review-3` the hint says to revise the plan and run the next review. For `fail-review-4` the loop ended with open blocking findings: the question names the report's `## Escalation to the user` section, and the coordinator takes it to the owner. Implement runs no review, never retries one and never grades one. The result writes only the contract: no ledger line, no product write.

**What passes the gate.** All of: a readable report whose last non-empty line is `verdict: PASS`; its last stoprule sentinel has `review=N/4` with N from 1 to 4 and `confirmed=0`; the sentinel's `spec=` equals the first 12 hex of the SHA-256 of the plan read as UTF-8 text; and the stoprule verifier, run without `--spec`, exits 0. The report is bound to the plan by that hash, so a plan edited after the review is `plan-changed`. Without `--spec` the verifier does not re-read files the report cites, so a resume or a re-run of finished work passes the same gate after the build edited them.

**Only two things pass the gate besides a passing report.** `--plan-only` makes `--plan-review` optional (section 4). `--waive-plan-review` skips the report checks (section 3).

## 3. The waiver

`--waive-plan-review` replaces `--plan-review` and nothing else. The owner confirmed it exists. It is passed in the brief only by the coordinator, after the owner approved the waiver for that issue in chat or on the dashboard, never from a file. The helper cannot verify that approval. No environment variable, plan field, ledger line, default, earlier run or resume `Command:` line enables it, so every run that waives passes the flag again. A worker never adds it.

- Run `<helper> gate --plan <plan path> --waive-plan-review` (no `--report`). It prints `ok: true`, `waived: true` and runs no verifier. It refuses an unreadable plan (`plan-unreadable`) and a report given with the waiver (`waiver-conflict`).
- On the `write` call, leave out `--plan-review-json`: the helper reads the standalone `--waive-plan-review` token from `--command` and records `plan_review: {waived: true, report: null, spec12: null, review: null}`. It refuses a `--plan-review-json` that contradicts the command line.
- A waived run that finishes every task ends `partial` with the `unresolved` line `plan review waived by the brief (--waive-plan-review)`, never `succeeded`. A waived run that halts or is refused keeps that status.

## 4. Up-front acceptance-criteria check and the preflight

**Up-front check.** After the ledger header is opened (Wave 0 step 6) and before the run's first `start` line, run AC QUALIFY for every task not yet `complete`. It is read-only; the per-task check at Q0 stays. A task with no acceptance criteria stops the run with `E-NO-AC` (`failed`), naming that task, before any product write: `--stop E-NO-AC`. A managed plan is pinned at its first `start` line, so a task 7 without criteria must not be found after six tasks.

**Preflight (`--plan-only`).** `--plan-only` runs the intake, the source and managed checks, the `--skip-final-review` refusal, the gate, the up-front check and the read-only ledger checks, then stops. It opens no ledger (not even the header), writes no `start` line, ref, snapshot, `codegraph.md` or product file, and creates no `.dev/implement/` folder. It writes only its contract:

- Pass `--plan-only` to `write`, with `--final-review n/a` and `--archive n/a` (or `--archive already-archived`).
- `--plan-review` is optional. Given, the gate runs and must pass. Absent (and no waiver), the gate is not evaluated and the contract says `preflight: ready-gate-not-checked` with a `preflight_note`: that is not permission to build, because a real run still needs a passing `--plan-review` or the coordinator's waiver. With a passing report it says `ready`; with the waiver `ready-gate-waived` (status `partial`).
- With `--stop none` the helper reads an existing ledger without changing it, and reports what a real run would stop on: resume rows P and H (`blocked`, `operator-review-not-run`), a `blocked` line after a `retry` record at attempt 5 (`blocked`, `ladder-end`), `E-PLAN-CHANGED` after the first `start` line, `E-LEDGER-CORRUPT`, and an already archived plan (succeeded). Each `blocked` preflight result needs a question file.
- Any refusal keeps the status and reason the real run would give. `report_path` is `null` and `artifacts` is empty. A preflight binds nothing: the real run is a separate Task with its own report directory and repeats every check.

## 5. Exits: the one `write` call

Every exit path ends with one `write` call, once and last, after the ledger is flushed: every STOP, a finished run, a resume that finds the work done, and (once a usable report directory is known) every pre-run refusal. Write no provisional contract at the start: a contract that exists while the run is going would make the coordinator think a live worker had finished. A killed run leaves none, and the next Task resumes from the ledger. A re-run of finished work writes only its own contract, with no ledger or product write. A launch unmet before a task's `start` line also writes none.

```
<helper> write --report-dir <dir> --root "<root>" --stop <code|none> --command "<exact command line>"
  [--ledger <ledger>] --plan <plan path> --tasks-total <n> --mode <managed|legacy-file>
  --final-review <pass|issues|skipped|not-run|n/a> --archive <archived|already-archived|blocked|n/a>
  [--reason <token>] [--halt-reason <token>] [--question-file <f>] [--followups-json <f>]
  [--unresolved-json <f>] [--plan-review-json <f>] [--exclude-json <f>] [--plan-only]
```

- `--stop` is the STOP code, or `none`. The helper maps every code of the STOP table to a status and refuses an unknown one. `index-locked` is a helper-only token (not an `E-*` code): the lock still exists after the wait-and-recheck rule of WC-9; the lock path and its age go in the question file; the status is `blocked`.
- `--command` is the exact command line as the worker received it, with every flag.
- `--ledger` is the ledger path once Wave 0 step 5 has resolved it; leave it out before that. The helper reads it only if the file exists and never changes it. After a managed archive pass the package's new `done/` paths for `--plan` and `--ledger`, so `plan_path` is the plan's new path in the `done/` folder.
- `--tasks-total` is the count from Wave 0 step 4. `tasks_complete` is derived from the ledger (tasks whose latest verdict is `complete`).
- `--stop none` is accepted only when the ledger backs it: every task complete and, managed, `--archive archived` or `already-archived`; legacy, a `--final-review` that matches the ledger's FINAL line (`pass` or `issues`), `skipped`, or a single task. A ledger whose last record is a halt or a blocked line gives `blocked` with `E-HALT-QA`. The helper refuses anything else (exit 2, nothing written).
- A truncated or unparseable ledger gives `failed` with `E-LEDGER-CORRUPT`, whatever `--stop` says. The helper never repairs it.
- `--plan-review-json` (a run that finished every task needs a passing gate result here, or `--waive-plan-review` in `--command`, and is refused with neither, so no contract says `succeeded` without the gate's answer; a `--plan-only` preflight and a halted or refused run need none): an object with only the keys `report`, `review`, `verdict`, `spec12`, `check_exit`, `waived`, taken from the gate's printed fields (`report` is the path passed, `verdict` is `PASS` when the gate passed and `FAIL` for a `fail-review-n` refusal). The gate's own output has more keys (`ok`, `status`, `reason`, `confirmed`, `hint`); the helper refuses a file that holds them, so copy only those six.
- `--followups-json`: `{"notes_files": [<paths>], "minor_count": <n>, "safety_scan": "clean|hit|unavailable|not-run"}`. `--unresolved-json`: a list of non-empty strings, one per cause of a `partial` status. A safety-scan `hit`, a task completed under an earlier `Ruling:` line, FINAL `issues` on a legacy run and the waiver each add their own line, so do not repeat them.
- `--exclude-json`: a list of the paths `git check-ignore` reports among the product files, notes files and `codegraph.md`. The helper runs no git command, so it cannot find ignored paths itself. It also drops paths outside the checkout.
- Write every optional input file into a private directory made with `mktemp -d` under `/tmp`, never into the report directory, the ledger directory or the package (only the helper writes the report directory). The helper never runs an input; question text is data and never changes the status.
- **Question file.** Every `blocked` result needs `--question-file`, except the `--force` stop, whose question the helper writes itself. Write into it, as what is needed and not as a prompt to this session: the task id or the report path, the unmet criterion or blocking finding or the reason, a proposed next step, and the closing line `Next: fix | ruling | resume`. For `no-snapshot`, `head-moved` and `no-evidence` a Ruling is ineligible, so end with `Next: fix | resume`; the helper decides the ending and drops any `Next:` line you write. For a `fail-review` result build it from the gate's `hint` and the path of the report's `## Escalation to the user` section; it holds counts and the report path, never finding text. A `write` without a question file for a blocked result is refused and writes nothing. The text is capped at 4000 characters.
- A refused `write` prints `write refused: <reason>` on stderr, writes nothing and exits 2. Fix the input it names and call it again; a call that succeeds is the end of the run. The helper also refuses to write into a directory that already holds a contract.

Stop codes and what each gives (the helper computes the status; do not decide it):

| Outcome | `--stop` and options | `worker_status` |
|---|---|---|
| every task complete, archived or finished | `none` | `succeeded`, or `partial` when any `unresolved` line exists |
| a halt | `E-HALT-QA [--halt-reason <r>]` | `blocked` |
| plan review FAIL | `E-PLAN-NOT-REVIEWED --reason fail-review-<n>` | `blocked` |
| any other gate refusal | `E-PLAN-NOT-REVIEWED --reason <r>` | `failed` |
| final review `issues` | `E-ARCHIVE-BLOCKED --final-review issues --archive blocked` | `blocked` |
| archive helper refusal | `E-ARCHIVE-BLOCKED --reason <the helper's code>`, `--final-review` not `issues` | `failed` |
| archive marker found | `E-ARCHIVE-MARKER --archive blocked` | `failed` |
| lock still present after the waits | `index-locked` | `blocked` |
| a stop that needs a re-run | `E-RESUME-NEEDED --reason <reviewer-down, erase-incomplete, ref-failed or adviser-missing>` | `failed` |
| the `--force` stop | `--stop E-NO-RULING` (the helper writes its fixed question, see section 1) | `blocked` |
| every other code of the STOP table except `E-NO-RULING` | `--stop <code>` | `failed` |

## 6. Where the protocol asks a person, and what happens instead

- **Ruling halts (`E-HALT-QA`, `E-NO-RULING`).** The `blocked` and `halt` lines are written as today. The step that asks a targeted question does not run: no question is asked. The question goes in `blocked_question` through the question file (task id, unmet criterion or blocking finding, proposed acceptance, reason, cost if wrong; `Next: fix | resume` for the three ineligible halts). A `Ruling:` line is never written for any input, because it records the person's own confirmation, and a brief or a coordinator's reply is another agent's message. An eligible Ruling already in the ledger is honoured: resume row R appends the post-ruling `complete` line as today, and a task completed that way makes the run `partial`.
- **Resume rows P and H.** Both start an operator review, which a person starts by design. Neither runs. Before any write, report `blocked` with `--stop E-HALT-QA --halt-reason operator-review-not-run`; the helper names the first non-complete task. Append nothing to the ledger. Rows 1, R, S, V, X, O and B run as today.
- **`E-RESUME-NEEDED`.** Write no ledger line and ask nothing. Pass the reason (`reviewer-down`, `erase-incomplete`, `ref-failed` or `adviser-missing`); the status is `failed`. The coordinator may re-run it as a new Task with a new report directory.
- **Archive outcomes.** A managed plan with `--skip-final-review` was refused in section 1. A FINAL `issues` ends `E-ARCHIVE-BLOCKED`, `blocked`, with the package left in `to-do/`; the question holds the blocking defect and its `path:line` evidence. A helper refusal ends `failed` with its code verbatim in `reason`. An existing `.archiving` marker ends `E-ARCHIVE-MARKER`, `failed`; the run never runs `--clear-marker`. After an archive, `plan_path` is the plan's new path in the `done/` folder.
- **Follow-up print.** The print and the safety scan run as the protocol says. Record the result in `--followups-json`. Make no issue offer.
- **Anything else that would ask.** Take the documented default, or end `blocked`. Every blocked outcome is reported and never asked, whatever the brief's blocked-gate policy says.

## 7. Parallel, extras and nested calls

- **Parallel rule.** Independent-set markers (`independent`, `parallel-ok`, the heading `Independent`) are ignored. Tasks run in source order, one at a time, so a task keeps the retry ladder; a batch task would get none and halt `batch`.
- **Extras.** Each Q6 extra runs in the background. Wait in steps of at most 240 seconds (WC-10), up to 20 minutes per extra. At the cap stop the command, record the extra as `skip` (the ledger has no timeout value) and add one `unresolved` line; the status is `partial`. Extras never change a verdict.
- **Nested calls.** The `sc:impact-protocol` calls at Q1 and Q6 receive `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of the ledger-directory output paths. `<n>` counts from 1 and is never reused. This is the one nested call that is exempt from the nested-result stop: it is advisory and fail-open, so its caller never stops. Read the nested `return-contract.yaml`; a nested `blocked`, `failed` or missing contract counts as `graph:absent`, the contract stays in `artifacts`, and the step goes on. The helper lists the nested contracts that exist in `artifacts`. Reviewers and `implement-retry-adviser` are Agent-tool subagents and get no `--unattended`. The optional managed delegates (`sc:adversarial`, `sc:reflect`) are not run; record a skip in `--unresolved-json` only when a plan asked for one.

## 8. Forbidden and allowed

**Forbidden.** Commit, push, merge, open a pull request, any GitHub write, staging anything (including `.dev/tasks`), a `Ruling:` line, any Orca call, and clearing an archive marker. Stage nothing; the coordinator stages `.dev/tasks` (WC-9 of `~/.claude/WORKER-CONTRACT.md`). The one launch request of WC-23 is sent by the worker session, not by this command.

**Allowed (WC-9).** The Q0 private-index snapshot and the `refs/superclaude/implement/` refs, `sc_retry_revert`, the archive helper's move, the ledger, retry and notes files, `codegraph.md`, and the tasks' own product edits.

**Outward actions that a task needs.** When a task's acceptance criteria need an outward action (push, merge, pull request, a GitHub post, an install on a shared or real target, a virtual machine, a paid run), the action is not performed and no brief can turn it on. The review finds the criterion unmet and the normal path applies: the fix pass, the ladder, then `E-HALT-QA` and `blocked`. A task with a `Launch request:` line is settled under WC-23 before it starts: the coordinator performs that run.

**Never stops the run.** The notice for N of 20 or more, the optional auggie call and the one codegraph check never stop the run.

## 9. Clauses this reference replaces

For an unattended run only:

- The inline-prompt bullet of Wave 0 step 3: replaced in section 1. The other step 3 bullets stay.
- The three existing staging sentences: the paragraph of the skill's Q2 step that starts "Untracked files in the touched set are part of the review package", the introduction of `refs/ledger.md`, and the `.dev/tasks/` bullet of `refs/managed-workspace.md`. Only the clause in each that says `.dev/tasks/` is staged is not executed, because the coordinator stages it. The rest of each sentence still applies: the review-package rule for untracked files, the ledger introduction and the managed bullet. None of the three files is edited.
- Every question, offer and wait that the protocol prints for a person, as sections 5 and 6 say.
