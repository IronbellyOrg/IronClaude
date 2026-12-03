---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-planTheFixForIss-20261202-181322
version: "1"
priority: High
created_date: "2026-12-02"
---

# Issue 980: make every worker-terminal ask reach the coordinator or the owner

Source: ./source.md
Goal: A real ask from any open worker terminal, with or without an Orca Dispatch, reaches the coordinator within a stated delivery time and is relayed to the owner once, a grey suggestion is never an ask, and the polling safety net keeps running without one session's memory; a real paid end-to-end suite shows this for three cases.

## Constraints

- The four owner decisions of 2026-12-02 are fixed inputs and are not re-opened by any task: both channels with one id per ask; the marker line `DECISION NEEDED:` in the worker contract and the launch prompt, pinned by a test; asks from `/sc:issue --claim` sessions bound to the Run with a stated delivery time; a safety net that does not depend on one session's memory.
- Edits to `src/superclaude/core/WORKER-CONTRACT.md` need the owner's go, given in chat or by dashboard response and recorded by the agent in that session (Task 1 collects it). No task asks the owner to write a file.
- Edit only the sources under `src/superclaude/` and `tests/`; never stage anything under `.claude/` (run `make sync-dev`, stage only the `src/` side). Installed primitives never name a `src/superclaude/...` path.
- The sweep stays read-only: no new Orca verb joins `ALLOWED_ORCA` in `src/superclaude/cli/sweep/probes.py` and `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` stay green.
- Live model runs that are part of this plan are approved by the owner; the paid suite uses no Opus model, a hard cost cap of 25 USD and at most 600 calls including at most 2 retries. Flipping any default or setting stays out of scope.
- Non-goals: building the issue 950 Stop hook writer beyond what Task 1 selects, fixing `start_unknown` (issue 788), and building the dashboard itself (issues 409 and 716); this plan only makes the sweep output usable by the dashboard.
- Line numbers in this plan were read at HEAD 347d0049d; a task re-reads the file before editing it.

## Phase 1: Choose how to build the four decisions

## Task 1: Run the brainstorm and record the build choice, the delivery limit and the paid-test design

Run `/sc:brainstorm` through the Skill tool on the issue summary in `.dev/issues/980/issue-summary.md` and the "Fix approach" and "Owner decision" sections of the issue (snapshot in `./source.md`). The four decisions are fixed; the brainstorm compares only how to build them: transcript-marker polling of every open session, a worker-side relay file read by the sweep, a hook writer built on the issue 950 `cap_reached` row (S13 in `src/superclaude/core/WORKER-CONTRACT.md`), a coordinator-loop screen watcher, and starting every worker as a Dispatch. It must settle five things in one decision record `./artifacts/brainstorm-decision.md`: the chosen mechanism and its message shape (the ask id format, one id per ask across both channels); the delivery time limit for each channel (the prior proposal is 10 minutes after the worker's turn ends, 15 when the coordinator is mid-turn, given a sweep at most every 5 minutes); how a pending interactive selection (AskUserQuestion) is detected, since it carries no marker line; which recurring scheduled job re-arms the safety net, and the file or command that creates it (M2); and the paid suite design (cases, budget, stop rule). Post the brainstorm result to issue 980 only when the owner asks; the coordinator owns issue writes. Ask the owner, in chat, for the go on editing `src/superclaude/core/WORKER-CONTRACT.md` and on the delivery limit, and record the quoted answer and date in the decision record.

Acceptance criteria:
- `./artifacts/brainstorm-decision.md` exists and names the chosen mechanism, the ask id format, the delivery limit per channel, the selection-detection method, the safety-net route and the paid suite cases, each tied to one of the four fixed decisions.
- The record states which of the prior brainstorm's UNVERIFIED items (the transcript record shape for a pending AskUserQuestion, whether grey suggestions land in the `draft` field of `orca terminal read`, whether transcripts carry cost fields) are settled by reading a real transcript, with the evidence path.
- The owner's go for the contract edits and the delivery limit is recorded with the owner's quoted words and the date; without it the plan's later tasks do not start.
- No file under `src/` or `tests/` changed in this task.

## Phase 2: Marker, contract rule and launch prompt

## Task 2: Add the ask rule and the marker to the worker contract

Depends on: Task 1

Edit `src/superclaude/core/WORKER-CONTRACT.md`. Add one worker rule beside WC-3 and WC-14 (near lines 55 to 69): any worker that needs the owner or the coordinator ends its message with one line that starts exactly `DECISION NEEDED:` followed by the question, and the line carries the ask id from the decision record. Add one coordinator rule to "The sweep" and the state table (near lines 129 to 150): a terminal whose last turn ends in a `DECISION NEEDED:` line, or that stops at a pending interactive selection, with no matching answered ask, is a new state that goes to the owner word for word within the delivery limit from Task 1 (L5 report), is never answered by assumption or treated as covered by an earlier grant, and is deduplicated by ask id against a message received on the Dispatch channel. State in the S3 idle row that "no pending ask" includes this case, so a terminal-only ask is never handled as a stall. Add that a grey suggestion, the startup placeholder and typed input are not asks.

Acceptance criteria:
- `src/superclaude/core/WORKER-CONTRACT.md` contains the literal `DECISION NEEDED:` in one worker rule and one coordinator rule, the stated delivery limit from `./artifacts/brainstorm-decision.md`, the one-id-per-ask rule, and the three non-ask cases.
- The existing S13 placement and read-only tests in `tests/skills/test_worker_contract.py` still pass.
- The edited rule keeps WC-13 and the "Messages carry no `--to`" rule unchanged.

## Task 3: Add the marker rule to the issue launch prompt

Depends on: Task 2

Edit `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: add the marker rule to the `common` block (after the "Only the coordinator writes to an issue" paragraph near line 22) so every level, stage and round carries it: when the agent needs the owner or the coordinator it ends the message with a line that starts `DECISION NEEDED:` and the ask id. Change the `worktree` block's "print its path and the words `Waiting for approval`" sentence (near line 31) so the approval wait is also a `DECISION NEEDED:` line. Check `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` `prompt` still keeps the `common` block in every assembled prompt and adjust its docstring (near lines 35 to 40) only if the block list changed.

Acceptance criteria:
- A prompt assembled by `orca_worktree.py prompt` for every level (`worktree`, `full`), with and without `--submit`, and for each stage block contains exactly one copy of the marker rule.
- `tests/skills/test_launch_prompt_handoff.py` (including `test_c9_block_order_is_pinned`) and `tests/skills/test_issue_orca_worktree.py` pass; the assertion at `tests/skills/test_issue_orca_worktree.py` line 1179 about `Waiting for approval` is updated to the new text.

## Task 4: Pin the marker in tests

Depends on: Task 3

Add pin tests. In `tests/skills/test_worker_contract.py` add a phrase entry for the marker rule to `RULE_PHRASES` (so `test_contract_states_rule` covers it) and a removal test in the style of `test_rule_check_fails_when_rule_removed` that fails when the literal `DECISION NEEDED:` line is dropped from either contract rule. In `tests/skills/test_launch_prompt_handoff.py` add a test that every rendered prompt contains the marker rule, that the rule in the template equals the rule in the contract (the same equality approach as `test_c9_secrets_line_in_every_prompt_equals_the_contract`), and that it fails when the marker is paraphrased.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py tests/skills/test_issue_orca_worktree.py -v` passes.
- Removing `DECISION NEEDED:` from `src/superclaude/core/WORKER-CONTRACT.md` or from `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` makes a named new test fail (shown by a temporary edit reverted before the task ends).

## Phase 3: Polling detector in the sweep

## Task 5: Read ask evidence from the transcript tail

Depends on: Task 1

Edit `src/superclaude/cli/sweep/models.py` and `src/superclaude/cli/sweep/probes.py`. Add to `TranscriptTail` (near line 167 of `models.py`) a defaulted field for the ask found in the tail (the ask id, the question text, the assistant record id, the record time and the kind: marker or pending selection), default none, so existing constructors in `tests/sweep/` keep working. In `probes._tail_from_bytes` (near line 873) read the last assistant record: an ask exists only when its last text line starts exactly `DECISION NEEDED:`, or when a tool use of an interactive selection has no tool result after it, and no later record answers that ask id (a matching answer, or the selection's own tool result); an unrelated user record does not settle it (M1). Typed input, the startup placeholder and grey suggestions are screen state and are never in the transcript, so they cannot match. Record the options of a pending selection as they appear in the record. Add no Orca verb and no screen read as a trigger.

Acceptance criteria:
- `uv run pytest tests/sweep -q` passes, including `tests/sweep/test_probes_allowlist.py` and `tests/sweep/test_readonly.py` unchanged.
- A tail whose last assistant text ends with a `DECISION NEEDED:` line yields an ask with that text and a stable id; a tail whose line merely contains the words yields none; a tail with a pending selection yields a selection ask with its options in the order shown.
- A tail where an unrelated user record (a tool result of another tool use, or a typed nudge) follows an open ask still yields that ask, and only a matching answer or the selection's own tool result settles it (M1).
- A tail over 256 KiB with the ask cut off by the first-line drop yields no ask and keeps `tail_complete` false.

## Task 6: Classify an ask as waiting on a person and deduplicate by id

Depends on: Task 5

Edit `src/superclaude/cli/sweep/classify.py`: add `_rule_terminal_ask` and register it in `RULES` (near line 346) after `fenced` and before `working`, so a worker with an open ask is never shown only as working or idle. It classifies the row as waiting with its own rule name `terminal_ask`, evidence naming the ask id, session and record time, and one entry per ask id (a session that also has an open Dispatch `question` with the same id yields one row). The row applies to every Orca terminal row and every session row, whether or not it has a Dispatch, and an ask settled only by evidence that answers its id (a matching answer, or the selection's own tool result) yields none, and an unrelated later user record does not settle it (M1). Edit `src/superclaude/cli/sweep/models.py` only if the row needs a field the tail field of Task 5 does not carry.

Acceptance criteria:
- `uv run pytest tests/sweep/test_classify.py -q` passes with new cases: a no-Dispatch row with a marker ask is waiting by rule `terminal_ask`; the same ask seen on a Dispatch row and by polling is one row; a row with only a grey-suggestion-like text last line and no marker is not an ask.
- The rule order test in `tests/sweep/test_classify.py` (the one that pins `RULES`) is updated for the new rule and passes.

## Task 7: Show asks in the report and JSON with age against the delivery limit

Depends on: Task 6

Edit `src/superclaude/cli/sweep/report.py`: add an "Asks waiting for the owner" group to `render` (near line 630, after `_waiting_a` at line 240 and before `_waiting_b` at line 291) with ask id, session or terminal handle, the question word for word (through `sanitize` alone, never `cell`, which cuts text at 200 characters; only the ask id, the handle and the option labels go through `cell`), the options of a selection, the age and a flag when the age exceeds the delivery limit from Task 1; add the same rows to `to_json` under a new key so the dashboard of issues 409 and 716 reads them. Keep all existing group headings unchanged.

Acceptance criteria:
- `uv run pytest tests/sweep/test_report.py tests/sweep/test_cli_contract.py -q` passes with new cases for a marker ask, a selection ask and no ask (the group says none).
- A case with a question of 500 characters shows the full sanitized question in `render` and in the JSON, with no `...` cut.
- The JSON key is documented in the module docstring of `src/superclaude/cli/sweep/report.py` or `src/superclaude/cli/sweep/commands.py` next to the existing keys, and an existing JSON consumer test still passes without change.

## Task 8: Add transcript fixtures for the three free regression cases

Depends on: Task 7

Add fixtures under `tests/sweep/fixtures/` and cases in `tests/sweep/test_classify.py` (or a new `tests/sweep/test_terminal_ask.py` when the file would pass 400 lines) for: C1 a no-Dispatch worker ending on a `DECISION NEEDED:` line, C2 a pending interactive selection (Push merge? with Yes, No, chat), C3 a worker ending on a plain statement with a grey-suggestion-like phrase in the last text ("merge the pull request") and no marker. Add a source note for each fixture in `tests/sweep/fixtures/SOURCES.md` stating whether it was captured from a real transcript (Task 1 settles the record shape) or hand-built.

Acceptance criteria:
- C1 and C2 each produce one `terminal_ask` row and C3 produces none, asserted end to end through `classify_all` and `render`.
- `tests/sweep/fixtures/SOURCES.md` lists each new fixture with its origin.

## Phase 4: Push channel and claimed sessions bound to the Run

## Task 9: Bind asks from claimed sessions to the Run and state the delivery time

Depends on: Task 2

Edit `src/superclaude/core/WORKER-CONTRACT.md` (adoption and handoff rows H1 to H9, near lines 332 to 347, and the Run rule near lines 87 to 99) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: a session started by `/sc:issue --claim` has its asks bound to the project's one Run, so an ask sent with the preamble's `ask` carries the ask id and arrives in the coordinator's inbox, and a session without a live Dispatch ends its message with the marker line as the fallback. State the delivery time for each channel from Task 1 in both files. Edit `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` only if the launch or hand-over step must pass the Run binding; read its `launch` function and the handoff rows first and keep PR 968's coordinator-owned start unchanged.

Acceptance criteria:
- The contract and the launch prompt state the channel for a claimed session, the ask id rule and the delivery time, in words that match each other (a test in Task 10 compares them).
- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/skills/test_worker_contract.py -q` passes.

## Task 10: Pin the claimed-session rule in tests

Depends on: Task 9

Add to `tests/skills/test_worker_contract.py` a phrase pin for the claimed-session binding rule and the stated delivery time, and to `tests/skills/test_launch_prompt_handoff.py` a test that the delivery time in the rendered prompt equals the contract's, and that the prompt for a claim without `--submit` and with `--submit` both carry it.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py tests/skills/test_launch_prompt_handoff.py -q` passes.
- Changing the delivery time in only one of the two files makes a named new test fail.

## Phase 5: Safety net that does not depend on one session's memory

## Task 11: Make the sweep re-arm itself and make a lapsed sweep visible

Depends on: Task 7

Edit `src/superclaude/core/WORKER-CONTRACT.md` ("The sweep", near line 129, and the never-stop-polling rule near line 324): the coordinator's polling of every open worker session is a recurring scheduled job of the coordinator, defined in the contract and created by the file or command that Task 1 settles (M2), that runs the sweep and re-creates itself after every expiry (not a Monitor held in one session's memory), runs at least as often as the delivery limit needs, and its last-run time is written into the sweep report footer. Edit `src/superclaude/cli/sweep/report.py` `_footer` (near line 562) and `_header` (near line 189) to print the time of the previous sweep when known and a line "last sweep older than the delivery limit" when it is, so a lapsed monitor shows in the report and on the dashboard. Reuse the existing `src/superclaude/cli/sweep/ledger.py` for the previous-sweep time; read it first and add no new file.

Acceptance criteria:
- The contract states the re-arm rule and the report shows the lapse line in a test where the previous sweep is older than the limit and omits it where it is not (new cases in `tests/sweep/test_report.py`).
- A test simulates an expiry of the scheduled job and shows that its re-create step defines a new job for the next run; removing the re-create step makes the test fail (M2).
- `uv run pytest tests/sweep tests/skills/test_worker_contract.py -q` passes.

## Phase 6: Real paid end-to-end suite

## Task 12: Add the paid-run gate

Depends on: Task 8

Add the gate named in the design: the `paid_real` marker to the `markers` list in `pyproject.toml` (the list sits under `[tool.pytest.ini_options]`, which uses `--strict-markers`), a `--paid-run` option and the skip logic in `tests/conftest.py` (module skipped unless both the environment variable `IRONCLAUDE_PAID_RUN=1` and the option are set), and a small cost and call counter helper in `tests/paid/__init__.py` and `tests/paid/budget.py` that stops the run at the cap of 25 USD or 600 calls and aborts when any transcript model id contains "opus". Read `tests/skills/test_api_error_recovery_run.py` (gate at line 388 is only `shutil.which("claude")`) and `src/superclaude/cli/eval/suites/real.yaml` first and reuse their harness approach where it fits; do not copy them.

Acceptance criteria:
- `uv run pytest tests/paid -q` collects and skips every `paid_real` test with a message naming the two switches (the budget unit test still runs); with only one switch set the `paid_real` tests still skip.
- A unit test in `tests/paid/test_budget.py` shows the counter stops at the cap and rejects an opus model id.
- `uv run pytest` over the whole suite still passes with `--strict-markers`.

## Task 13: Write the real paid suite for the three issue cases and the controls

Depends on: Task 12

Create `tests/paid/test_terminal_asks_real.py` with one throwaway Orca Run, one scratch worktree at Orca's default location, one real coordinator Claude session (sonnet) whose brief prints a line starting `[ASK-RELAY]` followed by the ask text for each relayed ask, and real workers (haiku; sonnet for the selection case). Cases from `./artifacts/brainstorm-decision.md`: C1 no-Dispatch plain ask with the marker, C2 pending interactive selection with all options relayed in order, C3 grey suggestion only (no relay for 15 minutes, zero ask rows for that session), C4 control with a Dispatch (one relay, no duplicate), C5 coordinator mid-turn, C6 two asks at once. Each test records the time from the worker's turn ending to the `[ASK-RELAY]` line on the coordinator terminal and in its transcript, keeps screen reads and transcripts under the run folder, and fails past the delivery limit from Task 1. Stop rules: first harness error, the cap, an opus model id, or two failed cases; a failed case is retried at most once. Right after the suite creates the scratch worktree and before any session starts, it copies the changed `src/` files and the synced `.claude/` files into it and records their hashes (F2). The set to copy is every file under `src/` and `tests/` that `git diff --name-only <merge-base with the base branch>` lists, plus every untracked file under `src/` and `tests/` that `git ls-files --others --exclude-standard` lists (new fixtures and paid-test modules), plus every file under `.claude/` that `make sync-dev` writes; the suite takes the listings itself and does not rely on a hand-kept list. `make sync-dev` does not copy the core files, so the suite also installs the edited `src/superclaude/core/` files (the worker contract) into an isolated configuration directory that the paid sessions use as their `~/.claude`, and reads each installed copy back by hash before any session starts (PR review).

Acceptance criteria:
- The overlay copy and hash record run after worktree creation and before any session starts (F2).
- The recorded file set equals a fresh listing of `git diff --name-only <merge-base with the base branch>` plus `git ls-files --others --exclude-standard` over `src/` and `tests/`, plus the files `make sync-dev` writes under `.claude/`; the run stops before any session starts if the sets differ or if any overlay hash differs from the checkout (PR review).
- The edited worker contract is installed into the isolated configuration directory the paid sessions use, and its installed hash equals the hash of `src/superclaude/core/WORKER-CONTRACT.md` in the checkout before any session starts (PR review).
- `tests/paid/test_terminal_asks_real.py` defines the six cases and each carries the `paid_real` marker; without the two switches `uv run pytest tests/paid -q` skips them.
- Each case's pass and fail evidence in the file matches the table in `./artifacts/brainstorm-decision.md`, and C3 asserts that the suggestion text never appears in any `[ASK-RELAY]` line.
- A dry collection (`uv run pytest tests/paid/test_terminal_asks_real.py --collect-only -q`) lists six tests, whatever the two paid-run switches are set to.

## Task 14: Run the paid suite once and keep the evidence

Depends on: Task 2, Task 3, Task 4, Task 9, Task 10, Task 11, Task 13

Before every paid run and before every rerun after a repair, run `make sync-dev` and `make verify-sync`; the Task 13 overlay then loads the edited files each time, and `summary.md` records the hashes of each run (F2). Run `IRONCLAUDE_PAID_RUN=1 uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -m paid_real` once with real sessions (approved as part of this plan), at most one retry per failed case, within the 25 USD and 600 call caps. Copy the timing table, the cost and call counts, the per-case screen reads and the `[ASK-RELAY]` lines into `./artifacts/paid-run-1/` with a `summary.md` listing each case as pass or fail with its delivery time against the limit. If a case fails, fix the mechanism in the file the failure names (`src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/classify.py` or `src/superclaude/core/WORKER-CONTRACT.md`) and rerun only within the budget; if the budget is spent, report the open failure in `summary.md` and stop.

Acceptance criteria:
- `./artifacts/paid-run-1/summary.md` exists with all six cases, their delivery times, the total cost and calls, and every transcript's model id (none contains "opus").
- C1, C2, C4 and C6 pass within the delivery limit and C3 shows no relay; any case that did not pass is listed as an open blocker, not as passed.
- `summary.md` lists the overlay hashes of each run, and they equal the hashes of the edited files in the checkout (F2).

## Phase 7: Sync and regression gate

## Task 15: Sync the dev copies and run the repository regression gate

Depends on: Task 11, Task 14

Run `make sync-dev` so `.claude/` carries the edited contract and launch prompt, then `make verify-sync`, `make lint` and `uv run pytest`. Fix any failure in the file it names. Stage `.dev/tasks` and the changed files under `src/` and `tests/` plus `pyproject.toml`; stage nothing under `.claude/` and nothing under `.dev/issues/`.

Acceptance criteria:
- `make verify-sync`, `make lint` and `uv run pytest` exit 0, with the output saved to `./artifacts/regression-gate.log`.
- `git status --short` shows no path under `.claude/` staged and no path under `.dev/issues/` staged.
- `git grep -n 'src/superclaude' -- src/superclaude/core src/superclaude/skills/sc-issue-protocol/templates` shows no new installed-primitive reference to a `src/superclaude/...` path added by this plan.
