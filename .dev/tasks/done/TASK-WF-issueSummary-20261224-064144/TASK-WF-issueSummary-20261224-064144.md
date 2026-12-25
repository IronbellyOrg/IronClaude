---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-064144
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Let Decide answer the questions of this coordinator's workers

Source: ./source.md
Goal: A question of a worker started by this coordinator, printed on its screen or sent through Orca, reaches Decide's later checks and, on a live `answer`, has a defined and proven delivery; every other question still goes to a person.

## Constraints

- Owner ruling on questions 1 and 2 (chat, 2026-12-24 06:14Z, relayed by the coordinator): the owner's word was "yes." to "may Decide's answers be typed into a worker's terminal automatically, except when he has typed there recently".
- So nothing is sent automatically when the person typed in that session after the question appeared or in the 15 minutes before it, checked again just before typing.
- And a screen question's answer is one line, labelled as Decide's recommendation and starting with `[coordinator]`, typed only into an idle terminal with an empty prompt; otherwise nothing is typed and the question goes to a person; it counts as delivered only after it is read back from the transcript.
- Settled (Decide, high confidence, relayed by the coordinator): look the assignment up in Orca when routing, for both kinds of question, check it belongs to this coordinator's Run, never rely on the ledger's stored `dispatch` field. Anything unproven (unreadable transcript or Orca list, another Run, a Coordinator checkout) goes to a person.
- Rows of the owner's own sessions, of other projects and of unknown sessions never get an automatic answer. Reserved categories and actions, a missing pick and a low confidence still go to a person. Without `--live`, no route is ever `answer`.
- The coordinator never runs `orca terminal send` for an answer; only the command of Task 4 types, through an argument list with no shell. `tests/skills/test_coordinator_protocol.py` stays unchanged and passing.
- In `src/superclaude/cli/asks/decision_decide.py` change only `_rule`, `ROUTE_TOKENS`, the `route` docstring and one new function for the typed line: issue 1720 edits the pick and depth parts of that file at the same time.
- Never run a paid test with GLM 5.4 or give a large model two seats; never run `superclaude install` or copy files into `~/.claude`.
- Merge `origin/integration` into the branch again right before the pull request.

## Phase 1: Tell machine text from a person, and prove who asked

## Task 1: Read a typed line that Claude Code stored as a paste

Claude Code stores a long typed-in message as `<pasted_content id="...">` around the text, so a long `[coordinator]` line no longer starts with that prefix: it would be recorded as the owner's own reply. In `src/superclaude/cli/sweep/asks.py` add `unwrap_paste(text)`: when the stripped text is exactly one pasted block return the stripped body, else the text unchanged. A real record is `<pasted_content id="9618">`, a line break, the body, a line break, `</pasted_content id="9618">` (the closing tag repeats the id), with line breaks around the whole block; take the test data in this shape. `_is_human_reply` (line 89) returns False when the unwrapped body starts with `[coordinator`. `refuse_machine_record` (`src/superclaude/cli/asks/decision_match.py:109`) refuses the same case. Both functions also treat a record that holds `[coordinator] For your question q-` anywhere as machine text (P1): a line typed after half-typed text makes a record that starts with the person's words. Add this in the two functions, not in `ANYWHERE_MARKERS`, so that Task 2 still counts such a record as person typed (P1). No other prefix and no other message changes class.

Acceptance criteria:
- A pasted block holding a `[coordinator]` line is not a person's reply for `_is_human_reply` and is refused as `machine_record`; a pasted block holding other text, and a `[coordinator]` paste followed by a person's own words, stay a person's reply unless they hold `[coordinator] For your question q-` (P1).
- A person's words followed by the typed opening, plain or pasted, are not a person's reply and are refused as `machine_record`; a person who quotes that opening is not recorded and is asked again (P1).
- `tests/sweep/test_asks.py` and `tests/asks/test_decision_matching.py` cover those cases, and the existing tests of both files pass unchanged.

## Task 2: Add the read-only worker proof

Depends on: Task 1

New module `src/superclaude/cli/asks/decide_worker.py`. One function takes a ledger row (`ask_id`, `worktree`, `asked_at`) and returns the proven Dispatch id, the worker's terminal handle, whether the terminal is released, the transcript path, whether a person typed, and a short reason when nothing is proven. It only reads.

Orca's live `worker-list` reply is the short one (`tests/sweep/fixtures/live-worker-list-concise.json`): a row holds `dispatchId`, `terminal`, `terminalState` and `workspace` (`<id>::<path>`), no `resource` and no `agentTerminalHandle`, and more pages are told by `result.nextCursor` with no `page` object. So the terminal handle is `terminal`, else `agentTerminalHandle`. `read_workers` (`src/superclaude/cli/coord_standing/owned.py:104`) follows `page.hasMore` only and stops after 100 rows: make it use `probes._more_pages` (`src/superclaude/cli/sweep/probes.py:2053`).

Every step is required; any error or missing piece means unproven:
- The session id is the second `:`-separated part of `ask_id` and looks like a UUID; exactly one regular file `~/.claude/projects/*/<session>.jsonl` exists.
- The assignment is the `--dispatch-id ctx_...` of the latest prompt in that transcript that also holds `Your task ID is:`. A prompt is a `user` record or a `queued_command` attachment that is not `isMeta`, not `isCompactSummary`, not a side chain and holds no tool result.
- The coordinator's Run is `probes.bind_run(probes.Budget())` (`src/superclaude/cli/sweep/probes.py:609`), with no fallback when none is bound. The Dispatch id is in exactly one row of that Run's worker list, read with `read_workers` and `owned_runner`. A released row (`terminalState` `released`) still proves who asked; it is reported as released, not as unproven.
- The row's checkout (`probes._list_row_path`) has the folder name the ledger row names, that name is not `Coordinator`, and `relay._project_key` of the path equals the transcript's folder name.
- A tab record (`read_tab_records`, `src/superclaude/cli/coord_standing/evidence.py:49`) holds this session id, that checkout folder and the row's terminal handle. This ties the asking session to the terminal Orca gave the worker; a session with no tab record is unproven.

The Dispatch id stored on the ledger row is never used.

Person typed (owner ruling): true when any person record has a timestamp at or after `asked_at` minus 900 seconds, or has no timestamp, or `asked_at` is missing. Person records are: a prompt as above with non-empty text, a `[Request interrupted` record, and the tool result of an `AskUserQuestion` call. Not a person's: a prompt holding a dispatch preamble, text starting (after `unwrap_paste` for `[coordinator`) with one of the prefixes of `MACHINE_PREFIXES` in `src/superclaude/cli/asks/decision_match.py:32` other than `<command-` and `[Request interrupted`, an Orca message notice (`NOTICE_HEADER`, line 43), a text holding one of `ANYWHERE_MARKERS`, or a peer message starting `Another Claude session sent a message`. A typed slash command and a bare `continue` count as a person's.

Acceptance criteria:
- A new `tests/asks/test_decision_decide_worker.py`, with a transcript and tab records on disk and a fake Orca runner that answers in the shape of the live short reply, proves a worker (one whose row is on the second page, and one whose terminal is released and reported so) and refuses each of: an owner session with no preamble; a session whose only preamble text sits in a tool result; a session with a preamble but no tab record for the worker's terminal; a Dispatch id not in the Run's list; another checkout folder name; a Coordinator checkout; no Run bound; a failing worker list; two transcripts for one session; an ask id without a session.
- The same file shows person typed true for a typed record after the question, inside the 15 minutes before it, as a `queued_command` attachment, as a slash command, as an interrupt and as an `AskUserQuestion` result; false for the preamble, an Orca notice, a `[coordinator]` line plain or pasted, a compaction summary, a peer message, a `<task-notification>` and another tool result.
- The only Orca calls are `orchestration run-current` and `orchestration worker-list`.
- `uv run pytest tests/asks/test_decision_decide_worker.py` passes.

## Phase 2: Rule, commands and delivery

## Task 3: Route proven screen and Orca questions

Depends on: Task 2

In `src/superclaude/cli/asks/decision_decide.py`, `_rule` gives `not_dispatch` unless the kind is `dispatch` or `marker` and `facts["dispatch"]` is set; add the token `person_typed` to `ROUTE_TOKENS` right after `not_dispatch` and give it when `facts["person_typed"]` is true, and add the token `no_terminal` right after `disagrees`, given when `facts["released"]` is true: a released worker's answer passes every check and still cannot be delivered. In `src/superclaude/cli/asks/decide_commands.py`, `route_command` takes `dispatch`, `person_typed` and `released` from the Task 2 proof (called only for open `dispatch` and `marker` rows), no longer from the ledger row. Its output adds `delivery` (`reply` for a dispatch row, `type` for a marker row, null when the route is not `answer`); `reply_text` is printed only for `delivery` `reply`. Update the rule table of the section "Routing a Decide result" in `docs/reference/decision-ledger.md`, which a test keeps equal to the code.

Covers: REQ-1685001, REQ-1685002, REQ-1685004

Acceptance criteria:
- A marker question of a worker started by this coordinator reaches the category check; one from the owner's own session, another project or an unknown session still gives `not_dispatch`, and tests in `tests/asks/test_decision_decide_route.py` and `tests/asks/test_decision_decide_commands.py` cover each.
- Without `--live`, no route is ever `answer`, for marker and dispatch rows alike.
- A dispatch row whose stored `dispatch` is empty is accepted when the proof holds, and a row with a stored id but no proof gives `not_dispatch`.
- The category, quality, reserved-action, pick and confidence checks give the same tokens as before for a proven row; `test_the_checks_run_in_the_documented_order` includes `person_typed` and `no_terminal`, and a released worker never gets the route `answer`.
- `tests/asks/test_decision_decide_docs.py` pins the new token count and passes; in `tests/asks/test_decision_decide_route.py` the seventeen-token list (lines 98-117), the marker case (lines 128-130) and the live marker escalation (lines 335-339) change with the rule (B2); the other `route` tests and `tests/asks/test_decision_shadow.py` pass with the proof stubbed where they call the command, in the commands file also lines 462-489 and 527-544 (B3).
- The seven saved requests under `.dev/decide/20261223T0621*` of the Coordinator checkout are rerun with this code, `route <ask id> --run-dir <folder> --dry-run`, with the seven output lines saved in ./artifacts/t3-rerun.log. Each question whose session holds a dispatch preamble of a Dispatch in the current Run gives a reason later than `not_dispatch`, a released or retired worker included. Run `20261223T062122Z-q-e7cdb9` is expected to give `not_dispatch`: its terminal was re-tasked by a typed message and holds no assignment, so nothing ties it to a worker; the pull request then says `Refs`, not `Fixes`, unless the coordinator says the criterion is met. The rerun needs a session bound to the coordinator's Run; a session that may not read Orca asks the coordinator to run it.
- Start state: coordinator session in the Coordinator checkout, Run bound to its terminal; id: Run id from `orca orchestration run-current` (`src/superclaude/cli/sweep/probes.py:609`); expected: a proven worker row passes `not_dispatch`; evidence: ./artifacts/t3-rerun.log
- Start state: session with no Run bound, for example an owner's plain session; id: none found; expected: `not_dispatch`; evidence: the no-Run case of `tests/asks/test_decision_decide_commands.py`

## Task 4: Type a screen answer and prove it was read

Depends on: Task 3

Add `typed_line` to `src/superclaude/cli/asks/decision_decide.py`: one line, `[coordinator] For your question <q- code> ("<first 80 characters of the question>"): ` plus the lines of `_decide_lines` joined by spaces, without the acknowledgement line, with line breaks and control characters collapsed to spaces and the characters ``$ ` \ ; | & < > !`` removed, so the line runs nothing even if the pane is a bare shell. In `src/superclaude/cli/asks/decide_commands.py`:
- New `asks decide type-answer <ask id> --run-dir <folder>`, for marker rows with a recorded route `answer`. Just before typing it refuses `ask_closed` (row no longer open), `not_dispatch` or `person_typed` (Task 2 proof run again), `no_terminal` (released), `session_moved` (the transcript is not the newest `*.jsonl` of its folder), `moved_on` (the transcript holds an assistant record or a prompt after the record that asked, the `rec:<uuid>` of the ask id: the worker is working or has asked something else, so the line could answer the wrong thing or confirm a permission prompt) and `already_typed` (the run folder holds `typed.json`, or a delivery note). Its last check (A1), just before writing `typed.json`, reads the screen with `terminal read --terminal <handle> --screen --json`, allowed by `ASK_TYPE`, and takes `result.terminal.tail` (a list or a string) as `behind_ccsession` does (`src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1927`). It goes on only when Claude Code's input box is recognised (a `❯` row alone is not the box: a shell may use that mark after Claude exits, P2), its `❯` row holds nothing else, and no spinner, `esc to interrupt`, permission prompt or selection prompt shows. Anything else (a failed or timed-out read, bad JSON, an empty tail, any text after `❯`, a grey suggestion included) refuses `not_idle`, types nothing and writes no `typed.json`. A short gap between this read and the send remains. Else it writes `typed.json`, then sends with the argument list `terminal send --terminal <handle> --text <line> --enter` through `checked_runner` and a new policy `ASK_TYPE` in `src/superclaude/cli/asks/policy.py`, beside `ASK_SEND` (line 58). A failed send gives `send_failed` and keeps `typed.json`, so it is never typed twice.
- `delivered` accepts exactly one of `--message-id` and the new flag `--read-back`. `--read-back`, for marker rows, finds in the proven transcript a prompt at or after the `typed.json` time whose unwrapped text, with spaces collapsed, equals the typed line, and stores `readback:<record uuid>` as `message_id`. None found: `not_read_back`, nothing written. `--message-id` on a marker row is refused `bad_message_id`.
- The "Routed but not sent" line of `sent` (`_unsent_line`, line 708) says for a marker row: check the worker's terminal, type nothing again, ask the person.
- `reply-text --kind decide` refuses a marker row (`screen_row`); for a dispatch row it also refuses `ask_closed`, and runs the proof again, refusing `not_dispatch` or `person_typed`.

Acceptance criteria:
- Tests in `tests/asks/test_decision_decide_reply.py` show the typed line is one line, starts with `[coordinator] `, names the question's code, says it is Decide's recommendation and not an owner decision, holds none of the removed characters for a rationale that holds them all, and is not a person's reply to `_is_human_reply`, plain or pasted.
- Tests in `tests/asks/test_decision_decide_commands.py` cover each refusal of `type-answer`, that a second call types nothing, that the send is one argument list, a successful read-back (plain and pasted) that `sent` then lists, `not_read_back`, and both or neither of the two `delivered` flags. Tests of that file that pin old behaviour change: the nine-subcommand list (lines 140-157), the "Send it or relay the question" text on marker rows (lines 710-734) and the `reply-text --kind decide` tests (lines 462-489 and 527-544), which need the proof stubbed (B3).
- The send is visible to the call-site inventory: its runner name is added to `RUNNERS` in `tests/engine/callsites.py`, to `CALLS` and `SEND_SITES` in `tests/engine/test_callsite_inventory.py`, `ASK_TYPE` to `POLICIES` there (B4), and `ASK_TYPE` to `ASK_POLICIES` in `tests/engine/test_callsite_static.py`; the tests under `tests/engine/` pass. The screen read is a second Orca call with its own `CALLS` row there, and the terminal handle pattern of `ASK_TYPE` is strict, so it does not match the paid harness's read (`tests/paid/harness.py:521`) (F1).
- A dispatch row's `delivered --message-id` behaves as before.
- The `type-answer` screen cases use real captures (idle, typed text, grey suggestion, busy, permission prompt); only the idle one types. A session that may not read Orca asks the coordinator for the captures (A1).
- Real captures of a bare shell, one of them with `❯` as its prompt mark and one from a pane right after Claude exits, with any leftover input box above the shell prompt (F2), refuse `not_idle` (P2).
- Start state: coordinator session, a routed `type` answer for a worker whose terminal is idle; id: Run id from `orca orchestration run-current` (`src/superclaude/cli/sweep/probes.py:609`), terminal handle from the worker list; expected: the line is typed once and `delivered --read-back` records only after it is in the transcript; evidence: the type-answer and read-back cases of `tests/asks/test_decision_decide_commands.py`

## Phase 3: Written rules

## Task 5: Bring the coordinator rules in line

Depends on: Task 4

Change the text in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` (lines 5 and 22-33), `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` (the wave 5 command row and the `orca orchestration reply` row), `src/superclaude/core/WORKER-CONTRACT.md` (the S14 bullet at line 160, the Decide paragraph at line 166, the S14 table row at line 191 and the input veto and typed-copy text near lines 202-209) and `docs/reference/decision-ledger.md` (the refusal table near line 157, the `sent` paragraph at line 167 and the closing paragraph of the routing section). Say:
- Live answers are on, so `route` runs with `--live` (owner, chat, 2026-12-24: "Decide trial is also sufficien, we can turn that on officially and have it respond now to workers and start making decisions").
- A screen question of a proven worker may get a Decide answer. For `delivery` `type` the coordinator first probes the terminal and goes on only when it positively shows an idle, empty prompt, then runs `type-answer` at once, then `delivered --read-back`. When the probe or `type-answer` refuses, nothing is typed and the question goes to the person; after a `send_failed` or `not_read_back` the person is told the line may or may not have arrived, and nothing is typed again.
- Every line the coordinator types into a worker starts with `[coordinator]`, so it is never taken for the person's words.
- Every other screen question, a Ruling, a grant row, a plan approval, a permission prompt and every outward action stay with the person. The shadow-trial rules still apply while `shadow-status` prints `on`.

Covers: REQ-1685003

Acceptance criteria:
- The four files no longer say that live answering waits for the owner's words or that a screen question is never answered without naming the proven-worker exception.
- The skill's reading rule names `origin.worktree`, and a request without it reads only the own checkout: `src/superclaude/skills/sc-decide-protocol/SKILL.md` step 5 is unchanged and `tests/skills/test_decide_dispatch.py` passes.
- `tests/skills/test_coordinator_decide_step.py`, `tests/skills/test_coordinator_decide_depth.py`, `tests/skills/test_worker_contract_decide.py`, `tests/skills/test_worker_contract.py`, `tests/skills/test_coordinator_protocol.py` and `tests/asks/test_decision_decide_docs.py` pass, with pinned sentences updated to the new text where this task changes them.
- `tests/skills/test_coordinator_decide_step.py` pins in `watch.md`: probe first; type only on an idle, empty prompt; when refused, type nothing and ask the person; never retype after `send_failed` or `not_read_back` (A1).
- `make sync-dev` then `make verify-sync` passes, and no file under `.claude/` is staged.
- Start state: none, launch path unchanged: src/superclaude/core/WORKER-CONTRACT.md:166

## Phase 4: Long reasons

## Task 6: Cut a long reason instead of failing the answer

The 150-word limit is already stated to the model (`src/superclaude/skills/sc-decide-protocol/refs/v0-prompt.md:11`), so the remaining choice of the issue is to cut. The estimate in the Source prefers not to cut silently, so the cut is marked. In `finalize_main` (`src/superclaude/cli/review/decide/contract.py:762`), after the reply rows are read, cut a string `rationale` over `MAX_RATIONALE_WORDS` words to one word less than the limit plus `[cut]`. `write_result` and `validate_row` stay as they are, so evaluation scoring does not change.

Acceptance criteria:
- `finalize` with a 151-word rationale exits 0 and writes 149 words followed by `[cut]`; a 150-word rationale is written unchanged.
- A test of the `finalize` command in `tests/review/decide/test_finalize.py` covers both, and the existing tests of that file pass unchanged.
- `uv run pytest tests/review/decide tests/skills/test_decide_debate.py` passes.
