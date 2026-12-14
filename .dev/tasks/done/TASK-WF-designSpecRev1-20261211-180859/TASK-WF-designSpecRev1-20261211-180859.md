---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpecRev1-20261211-180859
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Release the finished worker's terminal from /sc:closeout after a done closeout

Source: ./source.md
Goal: After a done closeout of a merged pull request with no hand-back pending, `/sc:closeout` itself releases the finished worker's terminal through a new `settle.sh terminal` step and reports it in a `terminal` field of its result; every other case keeps the terminal and says why; the closeout rule, the command and the worker contract carry the narrower rule; and tests pin all of it.

## Constraints

- Edit only under `src/superclaude/`, `tests/` and `docs/`, the package's own `./artifacts/`, and the byte copies of the closeout skill and command into `plugins/superclaude/` that Task 5 and Task 13 make with `cp -p` (`make build-plugin` writes only `dist/` and never updates `plugins/`, so those copies are made with `cp` and checked with `cmp`, and are never edited in place). Never stage or edit anything under `.claude/` or `.dev/issues/`. Run `make sync-dev` after the last edit under `src/superclaude/`.
- The design in `./source.md` is the authority. Its decisions DD-1 to DD-13 and its F1 to F10 facts are taken as given. Its section 13 lists corrections from the plan review and wins wherever it disagrees with sections 1 to 12. Line numbers in it are current at the time of writing; re-read each file before editing, because #869 and #881 edit neighbouring text.
- Orca's `worker-release` is the only release verb. Never use the terminal close command, `worker-stop`, `worker-abandon`, `worker-start` or a message to a worker. The verb `worker-release` appears once in `settle.sh`, inside `cmd_terminal`, and not in its header comments.
- `scripts/worktree_cleanup.py` is not changed, and `.claude/scheduled_tasks.lock` is never whitelisted or deleted (#881).
- `check` keeps reading only the `ISSUE` and `TASK` items; `cmd_task` output does not change.
- Every phrase pinned by `tests/skills/test_worker_contract.py` stays word for word, and the Terminal settlement lines keep exactly the 13 backticked hyphenated tokens of `_SETTLEMENT_TOKENS`.
- A comment in `settle.sh` or a line in a Markdown file of the skill or the command that names a `gh issue` or `gh pr` command carries `--repo "$GH_REPO"` (or the repository name), or does not name the command, because two scans in `tests/skills/test_closeout_protocol.py` fail on it.
- Plain English in all skill, command and contract text, with no em or en dashes.
- This work cannot run the live checks V-1 and V-2 (it is not bound to an Orca Run), so the pull request says `Refs #1209` and carries the live-check procedure.
- Where `./source.md` (section 8, section 9.3 or Correction 4 of section 13) writes the O9 pin as `` `/sc:closeout` itself ends ``, the pin of Task 12, `` `/sc:closeout` itself `` without "ends", wins (finding M-1 of the review), because the longer pin overlaps the retained key phrase; and where `./source.md` is silent, the STOP-rule edit of Task 5 wins (finding M-2).

## Phase 1: The terminal step in settle.sh

## Task 1: Add the helper functions of the terminal step to settle.sh

Covers: REQ-1209001, REQ-1209002

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, after `cmd_task` (which ends near line 1250) and before the `main` section, add a section comment and these helpers, as sketched in section 5 of `./source.md`: the globals `T_ID`, `T_HANDLE`, `T_STATE`; `term_out <status> <how=...|why=...>` (prints `TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> <token> [state=<terminalState>]`, exit 1 only for `failed`, else 0); `safe` (the filter of `DISPATCH_STATE` at line 1210); `kv` (reads a `key=value` word from a line); `terminal_done_proof` (section 4.4: `settled` with `closed_now`, or `already_final` with `already_closed` and `note=posted` or `note=already_there`, or `already_closed` with a matching `AUDIT clear how=done`, never with `reason=NOT_PLANNED`); `terminal_snapshot` (section 4.5 step 2: pages of `orca orchestration worker-list --json`, then `--json --cursor <page.nextCursor>` while `page.hasMore`, at most 10 pages, every page `ok` true and `scope.source` `bound`, the same `page.total` on every page, a cursor matching `^[A-Za-z0-9_=][A-Za-z0-9_=-]*$` and seen once, rows collected equal to `page.total`, rows saved as one JSON array in `$WORK/rows.json`); `terminal_decide` (the row of gates 10 and 11: exactly one row for `$DISPATCH`, non-empty `agentTerminalHandle`, `terminalState` `released` gives `already_gone`, another row on the same handle with a `terminalState` other than `released` gives `shared_handle`, `reclaimable` with `projection.nextAction.kind` `release` gives `go`, anything else `not_releasable`, zero or several rows or an empty handle `identity_uncertain`); and `terminal_gate_out` (prints `already_gone how=already_released` or `kept why=<decision>` and exits for every decision except `go`).

Do not call these helpers yet and do not call `worker-release` here; Task 2 wires them.

Acceptance criteria:
- `bash -n src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` passes and the existing tests in `tests/skills/test_closeout_protocol.py` still pass, because no existing step changes.
- Reading the file shows each helper above with the behaviour named, the snapshot reading only `.result.workers[]`, `.result.page.total`, `.result.page.hasMore`, `.result.page.nextCursor` and `.result.scope.source`, and no `--run`, `--limit`, `--include-remote` or `--retry-request` flag anywhere.
- `grep -c worker-release` over the script still prints 0 after this task, because the release call belongs to Task 2.

## Task 2: Add cmd_terminal with the gates, the release and the dispatcher entry

Depends on: Task 1

Covers: REQ-1209001, REQ-1209002

In the same `settle.sh`, add `cmd_terminal` after the helpers of Task 1 and wire it as in sections 4.1, 4.3 and 5 of `./source.md`. It takes `<PR>` (via `parse_pr`), `--dispatch ID`, `--handback-clear` and `--match M` (via `once`, `need_value` and `set_match`); refuses a `--dispatch` value that is empty or does not match `^[A-Za-z0-9_][A-Za-z0-9_.-]*$` with `SETTLE_FAIL usage` and exit 2; sets `T_ID` for the output; and then runs gates 1 to 13 in order: `--match differs` is `kept why=merge_differs`; no `--dispatch` is `not_applicable why=no_dispatch`; read standard input only now, then receipts (`kept why=receipt_invalid`), the final `ISSUE` line (`not_done`, `unclear`, `done_unproven`), the audit gates (`handback_pending`, `audit_escalated`, `audit_missing`), the task gates (`task_open`, and `dispatch_not_completed` for a `dispatch=` value other than `completed` and also for a `TASK` line with no `dispatch=` value, because only `completed` passes), no `--handback-clear` (`handback_unknown`), the fresh reads of gate 8 (`gh pr view ... --json mergedAt` as at lines 1192 to 1194, `gh issue view ... --json state,stateReason` as at line 405; `not_merged`, `issue_changed`, `lookup_failed`), and the `run-current` checks as at lines 1197 to 1201 (`no_orca`, `no_orca_run`), copied with a comment that they mirror `cmd_task`. Then the snapshot, `terminal_decide` and `terminal_gate_out`, a second snapshot and decision right before the release, one `orca orchestration worker-release --dispatch "$DISPATCH" --json` (exit 1 is `failed why=release_unknown`, any other non-zero exit is `failed why=release_failed`), a third snapshot as the readback (`released how=released`, `failed why=readback_failed`, or `failed why=release_failed` with `state=`).

Also edit the script header (usage block lines 14 to 18, the stdin contract at line 39, the Writes line at lines 40 and 41, Output and Exit at lines 30 to 38) without naming `worker-release` in it, change the section comment at line 1133 to say orca is called in `task` and `terminal`, and add `terminal` to the main usage string and the `case` dispatcher. The text of every `gh pr` or `gh api` line in `cmd_terminal` is final at the end of this task, because Task 12 lists each such line in the write-verb classification table by its exact text. Any comment that names a `gh` command carries `--repo`.

Acceptance criteria:
- A done closeout (final `ISSUE` `settled how=closed_now`, `TASK settled ... dispatch=completed`, `--dispatch` and `--handback-clear` given, merged pull request, one reclaimable row) prints exactly one line `TERMINAL released dispatch_id=<id> terminal=<handle> how=released state=released` and exits 0, with `worker-release` called once.
- A `not_done` (`ISSUE settled how=left_open`), an escalated issue item, a missing `--handback-clear`, an unmerged pull request and a pending hand-back each print `TERMINAL kept ... why=<token>` and make no `worker-release` call; the terminal is kept and the line says why.
- A row already `released` prints `TERMINAL already_gone ... how=already_released` and makes no `worker-release` call.
- A `TASK` line with no `dispatch=` value prints `TERMINAL kept ... why=dispatch_not_completed` and makes no `worker-release` call.
- `bash -n` passes, `grep -c worker-release` over the script counts the verb once inside `cmd_terminal`, and `settle.sh terminal` with a bad `--dispatch` value (`--run`, empty) prints `SETTLE_FAIL usage` and exits 2.

## Phase 2: The result block and the references

## Task 3: Add the terminal field and the TERMINAL line to the result references

Depends on: Task 2

Covers: REQ-1209001, REQ-1209002

Edit three files under `src/superclaude/skills/sc-closeout-protocol/`, following section 7 of `./source.md`. In `refs/result.md`: add the row `closeout.terminal` (keys `status`, `detail`, `dispatch_id`, `handle`, `state`) after the `closeout.task` row of the field table (lines 9 to 22) with the paragraph on its values, STOP behaviour (all five keys `null`; a `SETTLE_FAIL` of the step prints `status: kept` and `detail: not_reached`), the rule that the terminal is not an item and never turns `complete` into `partial`, a sentence in "The check" (lines 36 to 38) that `check` ignores a `TERMINAL` line, the `settle.sh terminal` line in the direct-script block (lines 59 to 67) and one sentence on `--handback-clear` in the paragraph at line 69. In `templates/result.md`: add the `terminal:` group with the five keys after the `task:` group (lines 22 to 26) and before `escalations` (line 27). In `refs/settle.md`: add a `TERMINAL` row to the line-shape table (lines 20 to 25) and a paragraph with the five statuses and the closed tokens of section 4.2 (19 printed `kept` tokens, `not_reached` set by the skill, `no_dispatch`, `released`, `already_released`, and the three `failed` tokens), token rows whose first cell is `terminal` with one plain meaning each (never `issue`, `task`, `both` or `any`), and move facts F1 to F10 to verified in section 8 while keeping the four facts still open. Any `gh issue` or `gh pr` command named in these files carries `--repo`.

Acceptance criteria:
- `terminal` rows use the first cell `terminal`, so the `check` pattern at `settle.sh` line 136 and the 16-token pin (`test_check_knows_every_why_token_of_the_reference`) still find exactly 16 tokens.
- `templates/result.md` still parses as YAML after the new group, and its `terminal` keys are the same five that `refs/result.md` lists.
- The result block says, for a kept terminal, the status `kept` and the why token in `detail`, and for a released one the status `released`, so a reader of the block sees what happened to the terminal.
- No `gh issue` or `gh pr` text in the three files lacks `--repo` (the scan `gh_lines_missing_repo` over every Markdown file of the skill finds none).

## Phase 3: The skill and the command

## Task 4: Add wave 2 step (e) and the narrower rule to SKILL.md

Depends on: Task 3

Covers: REQ-1209001, REQ-1209002, REQ-1209003

Edit `src/superclaude/skills/sc-closeout-protocol/SKILL.md` with the exact text of section 6 of `./source.md`: after wave 2 step (d) (line 66) add step (e) Terminal; after the sentence about `check` in wave 3 (line 67) add the sentence that fills the `terminal` field from the `TERMINAL` line; replace the Will Not line 118 with the narrower rule (stop, abandon and message stay banned; release only through `settle.sh terminal`, only the Dispatch passed as `--dispatch`, only after a done closeout of a merged pull request with no hand-back pending, citing the owner's standing order of 2026-12-04 (O9), never with the terminal close command); replace line 124 with "Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`."; add the Will Do line "Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field of the result."; and update the `settle.sh` files row (line 41) to name the terminal step. Do not add a "never a worker" sentence to `SKILL.md` (only the command and the contract carry it), and write no `why=<token>` in the file other than the 16 existing tokens and `gh_failed`.

Acceptance criteria:
- The Will Not line names the owner's standing order of 2026-12-04 (O9) and still bans stop, abandon and message.
- Wave 2 now lists steps (a) to (e) in that order, and step (e) says the step runs on every run that did not stop and that `check` does not read it.
- The text contains no em or en dash and no `src/superclaude/` path (`grep -n 'src/superclaude' SKILL.md` prints nothing new), and no `why=<token>` outside the 16 tokens and `gh_failed`.

## Task 5: Add the attestation option and the narrower rule to closeout.md, then copy the skill and command into the plugin tree

Depends on: Task 4

Covers: REQ-1209003

Edit `src/superclaude/commands/closeout.md` with section 6 of `./source.md`: add the option row `--handback-clear` (no value) in the file's own table format with the attestation text of decision DD-9; change the `--dispatch` row (line 37) to "The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal"; add `[--handback-clear]` in place to the argument-hint (line 9) and the Usage line (line 28); replace the Will Not line 75 and the Orca scope line 81 with the same text as Task 4 uses in `SKILL.md`; and add the one Will bullet. Also edit line 41 of the file in place, the STOP rule, so it reads "a flag with no value, except `--handback-clear`, which takes none"; it keeps the substring "a flag with no value" (`tests/commands/test_closeout_command.py` line 100 pins it) and adds no line, and this edit lands before the `cp -p` step below. The file has 98 lines today and must end at exactly 100.

Then make the plugin copies with `cp -p`, from the repository root, because `make build-plugin` writes only `dist/` and never updates `plugins/`: copy `src/superclaude/commands/closeout.md` over `plugins/superclaude/commands/closeout.md`, and copy every file under `src/superclaude/skills/sc-closeout-protocol/` (including `settle.sh`, `refs/`, `templates/`, `SKILL.md` and `PROVENANCE.md`) over the file of the same relative path under `plugins/superclaude/skills/sc-closeout-protocol/`. `cp` onto an existing file keeps its executable bit. Task 13 repeats this copy after the last edit under `src/superclaude/`.

Acceptance criteria:
- `wc -l src/superclaude/commands/closeout.md` prints 100.
- The Will Not and Orca scope lines are identical to the lines of `SKILL.md` edited in Task 4, so the equality test at `tests/commands/test_closeout_command.py` lines 131 to 140 can pass.
- The option table names `--handback-clear` with the sentence that without it closeout keeps the terminal.
- The STOP rule line of the command names `--handback-clear` as the one flag that takes no value and still contains the substring `a flag with no value`.
- `cmp` shows every file under `src/superclaude/skills/sc-closeout-protocol/` equal to its copy under `plugins/superclaude/skills/sc-closeout-protocol/` and the command equal to `plugins/superclaude/commands/closeout.md`, `settle.sh` and `branch-landed.sh` are still executable in the plugin tree, and `git status --porcelain` lists no path under `.claude/`.

## Phase 4: The worker contract

## Task 6: Rewrite standing order O9 and the Closeout and Merge check duties

Covers: REQ-1209003

Edit `src/superclaude/core/WORKER-CONTRACT.md` as in section 8 of `./source.md`. Replace the O9 bullet (line 326) with the text given there: closeout itself ends the finished worker's terminal by Orca's release operation (its `settle.sh terminal` step) and reports it in the `terminal` field; the coordinator tells the owner in one line per pull request; for `/sc:closeout` any other closeout result leaves the terminal as it is; the coordinator itself releases only a terminal that closeout kept, before a hand-back round, or on the person's own order; it never uses the terminal close command, and the order is the exception named in the opening sentence of the Post-merge finish duty. Add the `--handback-clear` sentence after the first sentence of the Closeout duty (line 451), and change the Merge check phrase at line 458 to "with the issue number and the Dispatch id (and `--handback-clear`, as the Closeout duty says)". Keep the O9 bullet on one line.

Acceptance criteria:
- The O9 bullet still starts with `- 2026-12-04 (O9):` and still holds every pinned phrase of the O9 tuple (`ends the finished worker's terminal by Orca's release operation`, `with a merged pull request and no hand-back pending`, `no separate yes for each terminal`, `it never uses the terminal close command`, `any other closeout result leaves the terminal as it is`, `the exception named in the opening sentence of the Post-merge finish duty`), so `_check_standing_orders` and its three callers still pass.
- The Closeout and Merge check lines name `--handback-clear`.

## Task 7: Re-subject the Terminal settlement paragraph and add the mapping

Depends on: Task 6

Covers: REQ-1209002, REQ-1209003

In the same file, edit the Terminal settlement sub-bullet (line 461) with the six edits of section 8 of `./source.md`: replace the opening clause so closeout releases on the done path and the coordinator releases a kept terminal only before a hand-back round or on the person's own order; keep the sentences "The release asks the person nothing. It happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending." word for word; after the sentence ending "the three conditions are checked again at that wake." insert the sentence that the coordinator reads the `terminal` field and never releases a Dispatch whose field shows `released` or `already_gone`; replace "`/sc:closeout` stays on the never-as-worker list for this duty." with the form that says a worker never runs it, so closeout never releases a worker's own terminal; after "or `not-releasable` (the rest)." insert "A terminal kept this way is released by the coordinator only before a hand-back round starts, or on the person's own order."; and after that insert the one-sentence mapping from closeout tokens to marks (no full stop inside it). Do not edit lines 456, 457, 459, 462 or 471.

Acceptance criteria:
- `test_settlement_vocabulary_is_closed` passes unchanged: the Terminal settlement and Terminal accounting lines hold exactly the 13 tokens of `_SETTLEMENT_TOKENS`, and the sentence holding `shared-handle` also holds `waiting-on-person`.
- Every pin of `settlement_scope`, `settlement_marks` and `settlement_not_done` in `tests/skills/test_worker_contract.py` (lines 5477 to 5499) and every weakening mutation at lines 5691 to 5700 still matches the paragraph.
- A terminal that closeout kept stays kept: the keep sentence ending "the coordinator keeps the terminal and records `terminal-retained` with `handback-open` ... or `not-releasable` (the rest)" is unchanged.
- Nothing in the edited paragraph tells the coordinator to send an instruction to a terminal it has released, and the Not-done result duty (line 459) is unchanged, which carries the requirement of section 8 of `./source.md` that no send ever targets a released terminal.

## Phase 5: The tests

## Task 8: Make the three test edits the new code forces, extend the fake Orca and add the terminal tests for gates 0 to 9

Depends on: Task 2, Task 3

Covers: REQ-1209002, REQ-1209004

In `tests/skills/test_closeout_protocol.py`, first make the three edits that Tasks 2 and 3 force, as in section 9.1 of `./source.md` corrected by its section 13: `test_settle_script_source_scan` (line 1433) drops `worker-release` from its list (line 1438) and asserts the verb occurs once, inside `cmd_terminal`; `NEVER_IN_A_SCRIPT` (lines 4137 to 4151, applied at 4154 to 4165) is split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`, while `worker-stop`, `worker-abandon`, `worker-start`, send and terminal close stay banned everywhere; the template test (line 3919) gains the five `terminal` keys. Then extend the fake Orca (lines 331 to 382, `worker-list` at 368 and 369): `worker-list` returns the verified shape (`result.workers[]` rows with `dispatchId`, `taskId`, `dispatchStatus`, `agentTerminalHandle`, `terminalState`, `projection.nextAction.kind`; `result.page{limit,total,hasMore,nextCursor}`; `result.scope.source` default `bound`), honours `--cursor` through a `pages` key and can return a different snapshot on each read; `worker-release --dispatch <id> --json` moves the row from `reclaimable` to `released`, answers `already_released` on a repeat and honours `rules` for exit codes and a no-op. The rows must keep the row object before its nested `projection` so `cmd_task`'s `first` lookup (settle.sh line 1208) still finds the row. Then add tests, in gate order, for gates 0 to 9 of the gate table: usage refusals, `merge_differs` and `no_dispatch` with no `gh` or `orca` call, receipt failures, the done proofs (`closed_now`, `already_closed` with each note, `already_closed` with a matching `AUDIT clear`), `done_unproven` and `NOT_PLANNED`, `not_done` and `unclear`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open` and `dispatch_not_completed` (for `dispatch=dispatched`, for `dispatch=failed` and for a `TASK` line with no `dispatch=` value), `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed` from gh, `no_orca` and `no_orca_run`, plus the paired cases (`merge_differs` without a Dispatch, `left_open` with a failed Task is `not_done`).

Acceptance criteria:
- The existing `task` tests still pass with the extended fake, and `uv run pytest tests/skills/test_closeout_protocol.py -q` passes.
- Each keep token printed by gates 1 to 9 has at least one test that asserts the exact `TERMINAL kept ... why=<token>` line, and the tests for the not-done, hand-back-pending and unmerged cases assert that no `worker-release` call was recorded.
- A test shows the done-and-merged case reaches the Orca gates only with `--dispatch` and `--handback-clear` given.
- A test shows a `TASK` line with no `dispatch=` value is kept with `why=dispatch_not_completed`.

## Task 9: Add the tests for gates 10 to 13 and the full run

Depends on: Task 8

Covers: REQ-1209001, REQ-1209004

In `tests/skills/test_closeout_protocol.py`, add the tests for the snapshot, the row decision, the race and the release, per section 9.1 of `./source.md`: the target on page 2 is found; each of eleventh page, failed page, `ok` false, cursor cycle, bad cursor shape, `scope.source` `all` or `flag`, a total that changes between pages and rows collected not equal to the total gives `lookup_failed`; zero rows, two rows and an empty handle give `identity_uncertain`; a `released` row gives `already_gone` with no `worker-release` call and a second full run also gives `already_gone`; `shared_handle`; `retained`, `release_pending`, `release_unknown`, `active` and `reclaimable` with `nextAction.kind` `none` give `not_releasable` with `state=`; a snapshot that changes between the first read and the re-read gives zero releases; the exact call order `run-current`, snapshot, snapshot, `worker-release --dispatch ctx_1 --json`, snapshot on success; exit 1 gives `failed why=release_unknown`, another non-zero exit gives `release_failed`, a no-op release gives `release_failed` with `state=`, a failed readback gives `readback_failed`, and the process exits 1 with the line printed; and a full run with `terminal` that has exactly one `task-update` and one `worker-release`.

Acceptance criteria:
- The test for a terminal that is already gone asserts `TERMINAL already_gone` and no release call, and a second full run asserts the same, so a rerun is safe when the terminal is already gone.
- The release success test asserts the exact Orca call order and that `worker-release` is called once with only `--dispatch ctx_1 --json`.
- `uv run pytest tests/skills/test_closeout_protocol.py -q` passes.

## Task 10: Update the full-run test and add the contract tests of the files

Depends on: Task 9, Task 3, Task 5

Covers: REQ-1209003, REQ-1209004, REQ-1209005

In `tests/skills/test_closeout_protocol.py`, make the remaining changes of section 9.1 of `./source.md`: the full-run test (lines 4177 to 4200) keeps its task-only ban at lines 4195 to 4197 and a new full run with `terminal` has exactly one `task-update` and one `worker-release`. Add the file-level tests: `check` ignores a `TERMINAL` line; the tokens of section 4.2 match `refs/settle.md`; the `terminal` keys of `templates/result.md` match `refs/result.md`; wave 2 lists steps (a) to (e) in order; the never-a-worker sentence of the command (`src/superclaude/commands/closeout.md`, line 19) and the never-as-worker clause of the contract are pinned (the skill carries no such sentence, so it is not pinned there); the skill route and the direct-script route give the same eligibility and the same final field; `--handback-clear` travels from the command option to step (e) to the script and an absent flag keeps the terminal; and `scripts/worktree_cleanup.py` never names `scheduled_tasks`. The three edits that Task 8 made stay as they are.

Acceptance criteria:
- The 16-token test and the four-verb task test (lines 3234 to 3237 and 3346) pass unchanged.
- The static test fails if `scheduled_tasks` appears in `scripts/worktree_cleanup.py`, so the lock file is never whitelisted and the archive and retire refusal on it stays visible until the terminal is released.
- A test fails when the Will Not sentence of the skill or the command loses its ban on stop, abandon and message, or loses the owner's standing order of 2026-12-04.
- `uv run pytest tests/skills/test_closeout_protocol.py -q` passes.

## Task 11: Update the closeout command tests

Depends on: Task 5

Covers: REQ-1209003

In `tests/commands/test_closeout_command.py`, per section 9.2 of `./source.md`: add `--handback-clear` to `OPTION_ROWS` (line 14) and to the argument-hint pin (line 57); rename the options test at lines 60 and 61 (named for three arguments) for four arguments; keep the 100-line cap test (lines 107 and 108) and make it hold at exactly 100 lines; keep the Will-list equality test (lines 131 to 140) passing with the new bullet and the new Will Not text; and keep the plugin byte-copy test (lines 66 to 71, 151) valid. The test of the STOP rules (the one that pins "a flag with no value", lines 91 to 104) also asserts that the STOP-rules text names `--handback-clear`.

Acceptance criteria:
- `uv run pytest tests/commands/test_closeout_command.py -q` passes in full, including the plugin byte-copy test, because Task 5 made the plugin copies with `cp` (Task 13 repeats the copy after the last source edit).
- The renamed options test asserts the four arguments `<PR>`, `--issue`, `--dispatch` and `--handback-clear`.
- The cap test asserts at most 100 lines and the file has exactly 100.
- The test of the STOP rules asserts that the STOP-rules text names `--handback-clear` and still pins "a flag with no value".

## Task 12: Pin the contract wording and classify the new gh lines in the worker contract tests

Depends on: Task 7, Task 2

Covers: REQ-1209003

In `tests/skills/test_worker_contract.py`, per section 9.3 of `./source.md` corrected by its section 13: the O9 row (lines 4585 to 4596) gains two limits and loses none: `` `/sc:closeout` itself `` with its backticks and without the word "ends", which the new O9 text of Task 6 contains because its clause starts with `/sc:closeout` itself, and the limit `releases only a terminal that closeout kept, before a hand-back round`; the row keeps its one key phrase string, and the new pin is not called a key phrase. Extend `settlement_scope` (lines 5477 to 5485) with pins for the re-subjected opening clause, the sentence that the coordinator reads the `terminal` field, the never-as-worker clause, and the sentence that a kept terminal is released by the coordinator only before a hand-back round starts or on the person's own order; add a pin for the mapping sentence; add pins for the wording added to the Closeout duty (line 451) and the Merge check (line 458). Add an entry to `WRITE_VERB_CLASSIFICATION` (lines 4296 to 4310 and the table around them; category `never-worker`, reason `_CLOSEOUT_REASON`) for the exact stripped text of every `gh pr` or `gh api` line that Task 2 added to `settle.sh`, and leave no stale entry. Leave `settlement_not_done`, `_NEVER_SETTLEMENT`, `_L446_EXCEPTION` and the vocabulary test as they are.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes in full, including `test_settlement_vocabulary_is_closed`, `test_every_write_verb_hit_is_classified`, `test_classification_table_has_no_stale_entries` and the three callers of `_check_standing_orders`.
- The weakening mutations at lines 5691 to 5700 still fail the check when applied.
- A deleted new pin makes exactly its own test fail, so each new phrase is pinned once, and the new O9 pin, `` `/sc:closeout` itself `` without "ends", is found character for character in the text of Task 6.

## Phase 6: Documents, synced copies and the hand-off notes

## Task 13: Update the closeout design document, PROVENANCE and the user guide for the new rule, then sync and check

Depends on: Task 7, Task 5, Task 10, Task 11, Task 12

Covers: REQ-1209003

Edit `docs/designs/sc-closeout.md` (lines 70, 366, 492 and 577) and `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` per section 6 of `./source.md`: grep both for "never releases, stops or messages a Dispatch", "release, stop, abandon or message a worker or its Dispatch", `worker-release` in a forbidden list and "`orca` anywhere but in `settle.sh task`"; change only the sentences that now contradict the code; add one sentence to decision D15 naming the `terminal` step; and record at line 366 that `dispatch=` on the `TASK` line still means the dispatch status and that `dispatched` was seen on 2026-11-19. Do not rewrite any other paragraph. Also edit the `/sc:closeout` section of `docs/user-guide/commands.md` (about lines 392 to 432) and its one-line summary of closeout (about line 107), which quote the command: add `[--handback-clear]` to the syntax line, add its row to the options table, change the `--dispatch` row from "used only to find the worker's task" to the new text of Task 5, add the terminal step to "What it does" and "What it writes" (a done closeout of a merged pull request with no hand-back pending releases the finished worker's terminal through Orca's release operation; every other case keeps it and says why), add the `terminal` field to "The result", and make the summary line say the terminal is released; leave `docs/user-guide/orchestrator-mode.md` and `src/superclaude/core/HOW-WE-WORK.md` unchanged because neither states the old rule. This is the last edit under `src/superclaude/`, so finish by running `make sync-dev`, then repeat the `cp -p` copies of Task 5 for every changed file of the closeout skill (`PROVENANCE.md` included) and the command into `plugins/superclaude/`, then run `make verify-sync`, `make lint`, `uvx ruff@0.15.20 format --check src/ tests/` and `uvx --from shellcheck-py==0.9.0.6 shellcheck --severity=warning src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` from the repository root (the two tool versions are the ones that `pyproject.toml` and `.pre-commit-config.yaml` pin and that CI uses; the ruff of the project environment is newer and formats differently, and shellcheck is not installed in the workspace); the synced `.claude/` copies are gitignored output and are never staged.

Acceptance criteria:
- A grep of both files for the old rule text finds no sentence that says closeout never releases a terminal.
- The line about the test table (line 577) says `worker-release` is banned in every script except `settle.sh`.
- No sentence outside the contradicting ones changed (`git diff` of the design document and PROVENANCE shows only those edits).
- `docs/user-guide/commands.md` no longer says the `--dispatch` value is used only to find the task, lists `--handback-clear`, and describes the terminal release and the `terminal` field of the result, with no em or en dash.
- `cmp` shows every file of `src/superclaude/skills/sc-closeout-protocol/` and the command equal to its copy under `plugins/superclaude/`, and the executable bit of the two scripts is kept there.
- `make verify-sync` exits 0, `git status --porcelain` lists no path under `.claude/`, `make lint`, the pinned `ruff@0.15.20` format check and the pinned `shellcheck` run exit 0, and `uv run pytest tests/commands/test_closeout_command.py tests/skills/test_closeout_protocol.py tests/skills/test_worker_contract.py -q` passes with no failure.
- `grep -rn 'src/superclaude' src/superclaude/commands src/superclaude/skills src/superclaude/agents src/superclaude/core src/superclaude/hooks` shows no new hit from the edited primitives.

## Task 14: Write the pull request notes with the live-check procedure and the owner questions

Depends on: Task 2, Task 13

Covers: REQ-1209005, REQ-1209001

Write `./artifacts/pr-notes.md` in this package, from sections 10 and 11 of `./source.md`: the exact procedure of live check V-1 (the four remaining steps) and V-2 (one end-to-end done closeout on a test Run with `--dispatch` and `--handback-clear`, recording the archive refusal on `.claude/scheduled_tasks.lock` before, `TERMINAL released`, whether the agent process and the lock file are gone after, and the archive and retire results with rules 5 and 6 reported separately); the statement that the pull request says `Refs #1209` and that the archive and retire criterion and the live release are not yet shown on a real Run; the three owner questions OI-1, OI-2 and OI-3 with their recommendations and what each answer does; the owner decision OI-8 (what to do if the `dispatch=` value becomes `completed` only through closeout's own write); the follow-up OI-10 (a Run past 100 rows makes the unpaged `cmd_task` lookup keep the terminal); the acceptance requirement that no send ever targets a released terminal, stated as the check for whatever resolves OI-1; and the instruction to the pull request step to re-check the neighbouring work #869 and #881 before the final push. The owner's decided block is copied into the pull request body by the pull request step, not here.

Acceptance criteria:
- The file lists V-1 and V-2 with the commands to run and the values to record, and says that acceptance is never faked by deleting or whitelisting the lock file.
- The file asks each owner question with one line per answer saying what that answer would do.
- The file states that the archive and retire steps of `scripts/worktree_cleanup.py` passing without the lock-file refusal is checked live by V-2 and is not changed by this work.
- The file names OI-8, OI-10, the no-send acceptance requirement and the re-check of #869 and #881 before the final push.
