# Issue 1332: the smallest fix for the C4 and C5 failures of the second paid run

## Task (coordinator, 2026-12-23)

Diagnose C4 and C5 read-only, then "plan the smallest fix, reviewed, and show me the plan. Say what a third run would have to cover; it needs the owner's go." Plan only: no code change and no paid run in this task.

## Diagnosis (`.dev/troubleshoot/bug-paid-relay-c4-c5-20261223/`, run files `.dev/eval-runs/issue-1332-paid-run-2/`)

- C4, product: `src/superclaude/cli/sweep/asks.py:359-367` takes any result of the `orchestration ask` command, other than a timeout or error, as the answer. Orca's ask now returns at once ("Question msg_X sent.", or JSON with `"pending":true`), and the worker also ran it in the background ("Command running in background with ID"). Either text drops the question, so it is never relayed.
- C4, harness: `tests/paid/timing.py:297` requires a `subject` on every check message; Orca's question message has none.
- C5, harness: a message that arrives while the coordinator is not inside its waiting check makes Orca type a notice that tells it to run the check without `--json`. The result is plain text, which `tests/paid/timing.py:271-275` cannot read. C5's own relay arrived this way (coordinator transcript line 156).
- C5, live behaviour: Claude Code moved the coordinator's foreground wait to the background when a message arrived (line 129).

## Required behaviour

1. An ask's own command result is not its answer when it is a send receipt (`Question msg_… sent.` or `"pending":true`) or, for an ask run without `--wait`, the notice that the command started in or moved to the background.
2. Such an open ask is answered by a later result of an `orchestration check` command (not `--all`, not `--peek`) in the same transcript that holds a reply with the subject `Re: Question` (plain layout or JSON). Orca writes that subject for every reply (`/opt/Orca/resources/app.asar`). Orca's own notice that the coordinator stopped without answering ("Decide it yourself and say what you chose") uses the same subject and does not answer the ask. One reply answers the latest open ask before it.
3. The same rule for a receipt is used by the second copy of the answer rule, `_settled_by` in `src/superclaude/cli/asks/decision_ingest.py:924-945`.
4. A `<task-notification>` record between a worker's ask command and its marker line must not split them into two asks. Change this only in the marker-copy check of `asks.py`; issue 1628 keeps that text out of the sweep's shared list of machine texts.
5. Harness: `check_scan` accepts a `question` message without a `subject`; other types still need one.
6. Harness: `check_scan` reads the plain layout of a check result: a header line `msg_<id> <type> from <sender>`, then lines indented by two spaces, the first being the subject and the rest the body; a `question` message has no subject line. Anything else still counts as unreadable.
7. Harness: only the coordinator session is launched with `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1` (not the shared prefix: workers must behave as real workers do). That this stops the move caused by a message is UNVERIFIED.
8. Free tests for each of the above, using the texts captured in run 2; each new test is shown failing before the change. The pass rule (received message plus ledger record) stays.

## Not in this fix (follow-ups)

- `ask --wait` moved to the background still loses the question.
- Orca's typed notice "You have N orchestration message" counts as a person's reply in the sweep.
- `src/superclaude/core/WORKER-CONTRACT.md` still describes `ask` as blocking.
- C4 launches its worker once with no retry.

## Third paid run (needs the owner's go; the coordinator runs it)

- First, one short model session: does a waiting command stay in the foreground when a message arrives, with `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS=1`? If not, the C5 remedy fails and the full run should not start.
- Then the whole suite once, on integration after the merge: issue 1332 asks for one run showing C1, C2, C4, C5 and C6, and the sweep change touches what C1 to C3 rest on. Never yet run live: C4's relay and ledger part, C5 after the fix, and all of C6.
- Limits as in the second run (60 USD, 1440 calls, admission 57 USD and 1380 calls), a new evidence folder `.dev/eval-runs/issue-1332-paid-run-3`. Run 2 had estimated 26.31 USD after C5; C6 is not measured.

## Constraints

- No paid run and no code change in this task. No merge. A pull request says `Refs`, not `Fixes`.

## Revision 1

- Replaces package: TASK-WF-fixC4C5Brief-20261223-064829 (archived under .dev/tasks/archive/TASK-WF-fixC4C5Brief-20261223-064829/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/archive/TASK-WF-fixC4C5Brief-20261223-064829/artifacts/reflect/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-fixC4C5Brief-20261223-065832 (archived under .dev/tasks/archive/TASK-WF-fixC4C5Brief-20261223-065832/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/issue-1332/.dev/tasks/archive/TASK-WF-fixC4C5Brief-20261223-065832/artifacts/review-2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
