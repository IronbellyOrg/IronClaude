# Reviewer 1 brief (analyzer)

## T1 card excerpt

You review a PLAN (a phased tasklist) against the DESIGN it was built from (the spec). Find concrete defects in the plan: a requirement or design step the plan leaves out, a place where the plan contradicts the design or itself, an acceptance check no one could pass, a wrong or missing dependency between tasks, or a step that would lose data or break a pinned test. Name the consequence of each defect. Report only defects you can cite on a plan or spec line. A zero-finding result is valid if you say what you checked. Do not run any command, test or git; you are read-only and audit the hunks below (you may also Read the cited files). Severity: MAJOR with blocking true only when correcting it would change a task, an acceptance check or a named decision the plan rests on; a wording or form defect is MINOR.

Your persona lens is `analyzer`. As analyzer, trace each design decision and gate of the spec to the task that implements it, and check that tasks do not contradict each other or the design.

Verbatim excerpt of `.dev/reflect/pre-designSpecRev1-20261211172120/t1-card.md` (short names: PLAN is `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md`, SPEC is `.dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md`):

### Spec against plan deviations

- Grounded. The structure of the first plan is kept: 14 tasks in 6 phases, each task with `Acceptance criteria:`, `Depends on:` naming only lower tasks (PLAN:46-224). The two dependency changes are Task 8 (now Tasks 2 and 3, PLAN:138) and Task 13 (now Tasks 7, 5, 10, 11 and 12, PLAN:207).
- Grounded. Task 8 holds the three edits of existing tests that the new code forces (source scan, `NEVER_IN_A_SCRIPT`, template key set), so the whole-file run that Tasks 8, 9 and 10 require can pass at the point the plan runs it (PLAN:142-148).
- Grounded. The plan no longer names `make build-plugin` as the way to make the plugin copies; it names it only to say it writes `dist/` (PLAN:19, PLAN:100).
- [INFERRED] Tasks 4 to 7 edit `SKILL.md`, the command and the contract before Task 8 runs the whole closeout protocol test file in numeric order, but Task 8 lists only Tasks 2 and 3 as dependencies; a reader who runs by dependency alone could run Task 8 first, which is still safe because Tasks 4 to 7 do not touch anything that file asserts on except the text pinned in Task 10.

### Risks

- The release is irreversible; the protection is the gates and the readback of Tasks 2 and 9, as before.
- The live checks V-1 and V-2 cannot run in this worker session (the last Constraints bullet, PLAN:27), so the first live proof of the release and of REQ-1209005 comes after the pull request.
- A new risk of this plan: Task 12 lists each new `gh pr` or `gh api` line of `settle.sh` by its exact text in a test table, so any later edit of those lines (in the pull request review, for example) breaks `test_every_write_verb_hit_is_classified` until the entry is updated.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-11T17:23:00Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1209 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1209

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md:1-11

```markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpecRev1-20261211-171844
version: "1"
priority: Medium
created_date: "2026-12-11"
---

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md:12-28

```markdown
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

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md:29-60

```markdown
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

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md:61-76

```markdown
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

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md:77-107

```markdown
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

Edit `src/superclaude/commands/closeout.md` with section 6 of `./source.md`: add the option row `--handback-clear` (no value) in the file's own table format with the attestation text of decision DD-9; change the `--dispatch` row (line 37) to "The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal"; add `[--handback-clear]` in place to the argument-hint (line 9) and the Usage line (line 28); replace the Will Not line 75 and the Orca scope line 81 with the same text as Task 4 uses in `SKILL.md`; and add the one Will bullet. The file has 98 lines today and must end at exactly 100.

Then make the plugin copies with `cp -p`, from the repository root, because `make build-plugin` writes only `dist/` and never updates `plugins/`: copy `src/superclaude/commands/closeout.md` over `plugins/superclaude/commands/closeout.md`, and copy every file under `src/superclaude/skills/sc-closeout-protocol/` (including `settle.sh`, `refs/`, `templates/`, `SKILL.md` and `PROVENANCE.md`) over the file of the same relative path under `plugins/superclaude/skills/sc-closeout-protocol/`. `cp` onto an existing file keeps its executable bit. Task 13 repeats this copy after the last edit under `src/superclaude/`.

Acceptance criteria:
- `wc -l src/superclaude/commands/closeout.md` prints 100.
- The Will Not and Orca scope lines are identical to the lines of `SKILL.md` edited in Task 4, so the equality test at `tests/commands/test_closeout_command.py` lines 131 to 140 can pass.
- The option table names `--handback-clear` with the sentence that without it closeout keeps the terminal.
- `cmp` shows every file under `src/superclaude/skills/sc-closeout-protocol/` equal to its copy under `plugins/superclaude/skills/sc-closeout-protocol/` and the command equal to `plugins/superclaude/commands/closeout.md`, `settle.sh` and `branch-landed.sh` are still executable in the plugin tree, and `git status --porcelain` lists no path under `.claude/`.

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md:108-133

```markdown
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

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md:134-202

```markdown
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

In `tests/commands/test_closeout_command.py`, per section 9.2 of `./source.md`: add `--handback-clear` to `OPTION_ROWS` (line 14) and to the argument-hint pin (line 57); rename the options test at lines 60 and 61 (named for three arguments) for four arguments; keep the 100-line cap test (lines 107 and 108) and make it hold at exactly 100 lines; keep the Will-list equality test (lines 131 to 140) passing with the new bullet and the new Will Not text; and keep the plugin byte-copy test (lines 66 to 71, 151) valid.

Acceptance criteria:
- `uv run pytest tests/commands/test_closeout_command.py -q` passes in full, including the plugin byte-copy test, because Task 5 made the plugin copies with `cp` (Task 13 repeats the copy after the last source edit).
- The renamed options test asserts the four arguments `<PR>`, `--issue`, `--dispatch` and `--handback-clear`.
- The cap test asserts at most 100 lines and the file has exactly 100.

## Task 12: Pin the contract wording and classify the new gh lines in the worker contract tests

Depends on: Task 7, Task 2

Covers: REQ-1209003

In `tests/skills/test_worker_contract.py`, per section 9.3 of `./source.md` corrected by its section 13: the O9 row (lines 4585 to 4596) gains two limits and loses none: `` `/sc:closeout` itself ends `` with its backticks, exactly as the new O9 text writes it, and the limit `releases only a terminal that closeout kept, before a hand-back round`; the row keeps its one key phrase string, and the new pin is not called a key phrase. Extend `settlement_scope` (lines 5477 to 5485) with pins for the re-subjected opening clause, the sentence that the coordinator reads the `terminal` field, the never-as-worker clause, and the sentence that a kept terminal is released by the coordinator only before a hand-back round starts or on the person's own order; add a pin for the mapping sentence; add pins for the wording added to the Closeout duty (line 451) and the Merge check (line 458). Add an entry to `WRITE_VERB_CLASSIFICATION` (lines 4296 to 4310 and the table around them; category `never-worker`, reason `_CLOSEOUT_REASON`) for the exact stripped text of every `gh pr` or `gh api` line that Task 2 added to `settle.sh`, and leave no stale entry. Leave `settlement_not_done`, `_NEVER_SETTLEMENT`, `_L446_EXCEPTION` and the vocabulary test as they are.

Acceptance criteria:
- `uv run pytest tests/skills/test_worker_contract.py -q` passes in full, including `test_settlement_vocabulary_is_closed`, `test_every_write_verb_hit_is_classified`, `test_classification_table_has_no_stale_entries` and the three callers of `_check_standing_orders`.
- The weakening mutations at lines 5691 to 5700 still fail the check when applied.
- A deleted new pin makes exactly its own test fail, so each new phrase is pinned once, and the new O9 pin matches the text of Task 6 character for character.

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/TASK-WF-designSpecRev1-20261211-171844.md:203-234

```markdown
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
```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md:44-80

```markdown
## 3. Decisions made by this design

The owner's decisions D1 to D9 of the requirements are taken as given. This section settles what the requirements left to design.

| ID | Decision | Reason |
|---|---|---|
| DD-1 | One new subcommand `settle.sh terminal`, called as wave 2 step (e). `cmd_task` stays as it is. | An explicit Dispatch completes its Task whatever the verdict (`settle.sh:1183-1189`); a release must not inherit that permission. |
| DD-2 | Interface: `settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]`, with the `ISSUE`, `TASK` and `AUDIT` lines on standard input. | Receipts on stdin cannot be forged by a flag value, and the decision for an irreversible action stays in tested code. |
| DD-3 | The `other_run` token and the `runId` comparison are dropped. Every page must report `scope.source` `bound`. | F8 and F9: a bound list holds only the coordinator's Run, and the Run-id field is not observable. Fewer tokens, one less unverifiable field. |
| DD-4 | Completeness: all pages together must hold exactly `page.total` rows, every page must report the same `total`, a cursor seen twice is a cycle, at most 10 pages. Any breach is `lookup_failed`. | F5 gives the total the contract asks for (WC:461). |
| DD-5 | Gate 6 reads the `dispatch=` value on the `TASK` line, which is `DISPATCH_STATE` taken at `settle.sh:1210` before closeout's own write at `:1244`. Only `completed` passes; any other value gives `dispatch_not_completed` (renamed from the requirements' `worker_not_settled`, because a `failed` Dispatch is settled but not completed). | F3. A worker that has not reported done must not lose its terminal. |
| DD-6 | Release predicate: exactly one row with the given `dispatchId`; `terminalState` is `reclaimable`; `projection.nextAction.kind` is `release`; and no other row has the same non-empty `agentTerminalHandle` with a `terminalState` other than `released`. A `released` row is `already_gone` and makes no call. | F2, F4, F6, F7. |
| DD-7 | The line carries the handle from `agentTerminalHandle`. A row with an empty handle is `identity_uncertain`. | F2, F6. |
| DD-8 | The readback decides: after one `worker-release`, re-read all pages; the row must show `terminalState` `released`. The answer of `worker-release` itself is not parsed. | `worker-release --help` documents no JSON field of its answer; exit 0 alone is never success. |
| DD-9 | The attestation flag is `--handback-clear` (no value, default off). Any caller may pass it, and passing it is that caller's statement that it read the coordinator's run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no person's order to keep this terminal or issue, and no open S14 terminal ask. | Settles OI-11. `issue.handback: none` alone is never clearance (`refs/result.md:46`), so absent means keep. |
| DD-10 | Order: issue, task, audit, terminal, check, result. The split order (Task preflight, release, final Task write) is built only if V-1 shows that a release flips the Task. | D5. This worker cannot run V-1, so the pull request ships the default order and says the flip question is open. |
| DD-11 | The contract edits keep every pinned clause word for word and only add sentences (section 8). | This settles OI-4 for everything except the D2 tension, which stays OI-1 for the owner. |
| DD-12 | The pull request body says `Refs #1209`, not `Fixes #1209`, until V-2 is recorded. | REQ-1209001 and REQ-1209005 are live acceptance checks (FR-10). |
| DD-13 | `check` is untouched. A `TERMINAL` line is not an item and never turns `complete` into `partial`. | D6 and D9; the 16-token pin at `tests/skills/test_closeout_protocol.py:3234-3237` stays valid. |

### 3.1 How each open item of the requirements stands after design

| Item | Stand | Where |
|---|---|---|
| OI-1 D2 against the Not-done result duty (WC:459) | owner question, not resolved; the pull request names it | section 11 |
| OI-2 coordinator scope beyond D2 | owner question; recommended answer is to cover what closeout could not reach | section 11 |
| OI-3 the done rule (closeout is stricter than WC:461's sentence) | owner question | section 11 |
| OI-4 pinned wording | settled by DD-11 for pins; the D2 tension stays under OI-1 | section 8 |
| OI-5 live check V-1 | read-only part done here (F1 to F10); throwaway release still open | section 10 |
| OI-6 live check V-2 | open | section 10 |
| OI-7 lock survives | owner question only if V-2 shows it | section 11 |
| OI-8 flip or settle-by-closeout | owner question only if V-1 shows it | section 11 |
| OI-9 page total | settled: the total exists and is required (DD-4) | section 4 |
| OI-10 `cmd_task` unpaged lookup | follow-up issue, out of scope | section 11 |
| OI-11 names and wording | settled: DD-9, DD-12, section 6 | sections 5, 6 |
| OI-12 done marker as proof on reruns | optional follow-up | section 11 |

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md:81-158

```markdown
## 4. The `terminal` step: behaviour

### 4.1 Interface

```text
settle.sh terminal <PR> [--dispatch ID] [--handback-clear] [--match M]
```

- Standard input: the `ISSUE` lines the skill got (in order), the `TASK` line, and the `AUDIT` line when step (d) ran. Nothing is read from stdin before gate 3.
- `--dispatch` must match `^[A-Za-z0-9_][A-Za-z0-9_.-]*$`. An empty value, a leading `-` (so `--run` and `--json` can never become an Orca flag), or any other character is `SETTLE_FAIL usage`, exit 2. Unknown flag, repeated flag (`once`, `settle.sh:72`), flag without value (`need_value`, `settle.sh:79`) and a missing or non-numeric `<PR>` (`parse_pr`, `settle.sh:91`) are the same usage failure.
- Stdout: exactly one line. Stderr: details. Exit 0 for `released`, `already_gone`, `not_applicable` and `kept`; exit 1 for `failed`; exit 2 for usage.

```text
TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> how=<token> [state=<terminalState>]
TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> why=<token> [state=<terminalState>]
```

No value holds a space; the handle and the state are sanitized with the same filter as `DISPATCH_STATE` (`settle.sh:1210`: strip newlines, replace every character outside `A-Za-z0-9_.-` with `_`). The key is `dispatch_id=` because `dispatch=` on the `TASK` line already means the dispatch status (`refs/settle.md:23`).

### 4.2 Closed token sets

| Status | Exit | `how` or `why` tokens |
|---|---|---|
| `released` | 0 | how `released` |
| `already_gone` | 0 | how `already_released` |
| `not_applicable` | 0 | why `no_dispatch` |
| `kept` | 0 | why `merge_differs`, `receipt_invalid`, `not_done`, `unclear`, `done_unproven`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open`, `dispatch_not_completed`, `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed`, `no_orca`, `no_orca_run`, `identity_uncertain`, `shared_handle`, `not_releasable` (19 printed by the script), and `not_reached` (set only by the skill, never printed by the script) |
| `failed` | 1 | why `release_unknown`, `release_failed`, `readback_failed` |

Against the requirements: `other_run` is gone (DD-3) and `worker_not_settled` is renamed `dispatch_not_completed` (DD-5). One token per gate; the person's keep order and an open S14 ask have no token of their own because the attestation covers them (DD-9).

### 4.3 Ordered gates

First match wins. Nothing is read or written past the gate that matched.

| # | Gate | Reads | Result |
|---|---|---|---|
| 0 | usage problems of 4.1 | none | `SETTLE_FAIL usage`, exit 2 |
| 1 | `--match differs` | none | `kept why=merge_differs` |
| 2 | no `--dispatch` | none | `not_applicable why=no_dispatch` |
| 3 | receipts malformed: a line that is not `ISSUE`, `TASK` or `AUDIT`; no `ISSUE` line; more than two `ISSUE` lines or more than one `TASK` or `AUDIT` line; an earlier `ISSUE` line that is not `escalated ... why=no_verdict` with the same `n=` as the final one; an `AUDIT` whose `n=` differs from the final `ISSUE` `n=` | stdin | `kept why=receipt_invalid` |
| 4 | final `ISSUE` line: `settled how=left_open` is `not_done`; any `escalated` line is `unclear`; no done proof (4.4) is `done_unproven` | stdin | `kept why=not_done`, `unclear` or `done_unproven` |
| 5 | audit: `AUDIT flagged` is `handback_pending`; `AUDIT escalated` is `audit_escalated`; a final `ISSUE` with `links=closing` and no `AUDIT` line is `audit_missing` | stdin | `kept why=handback_pending`, `audit_escalated` or `audit_missing` |
| 6 | task: no `TASK` line, `escalated`, `none_found`, or `already_final how=already_failed` is `task_open`; a `dispatch=` value on the `TASK` line other than `completed` (or none) is `dispatch_not_completed` | stdin | `kept why=task_open` or `dispatch_not_completed` |
| 7 | no `--handback-clear` | none | `kept why=handback_unknown` |
| 8 | fresh reads: `gh pr view <PR> --repo <R> --json mergedAt` as at `settle.sh:1192-1194` (empty is `not_merged`; failed or malformed is `lookup_failed`); `gh issue view <N> --repo <R> --json state,stateReason` as at `settle.sh:405` (not `CLOSED`, or `stateReason` `NOT_PLANNED`, is `issue_changed`; failed is `lookup_failed`) | gh | `kept why=not_merged`, `issue_changed` or `lookup_failed` |
| 9 | Orca and Run as at `settle.sh:1197-1201` | `run-current` | `kept why=no_orca` or `no_orca_run` |
| 10 | snapshot (4.5): any page failed, not `ok`, not `bound`, total changed, cursor cycle, over 10 pages, or rows collected not equal to the total is `lookup_failed`; zero rows or more than one row for the Dispatch, or an empty handle is `identity_uncertain` | `worker-list` | `kept why=lookup_failed` or `identity_uncertain` |
| 11 | the row: `terminalState` `released` is `already_gone how=already_released` with no release call; another row with the same handle and a `terminalState` other than `released` is `shared_handle`; `reclaimable` with `nextAction.kind` `release` goes on; anything else is `not_releasable` with `state=` | none | as stated |
| 12 | re-read all pages right before the release and run gates 10 and 11 again; a change is reported by the gate it trips | `worker-list` | as gates 10 and 11 |
| 13 | release once, then read back (4.5) | `worker-release`, `worker-list` | `released` or `failed` |

- Gates 0 to 7 make no `gh` and no `orca` call. Gates 3 to 7 never authorize a release; they only keep.
- The reported reason is the first gate that matches, so paired cases are deterministic: `--match differs` without a Dispatch is `merge_differs`; `left_open` with a failed Task is `not_done`.
- No title, issue number, worktree name or first-row fallback identifies the target. A remote row never authorizes the release of a local terminal (no `--include-remote`).

### 4.4 Done proof

The final `ISSUE` line proves done when it is one of:

- (a) `settled` with `how=closed_now`;
- (b) `already_final` with `how=already_closed` and `note=posted` or `note=already_there`;
- (c) `already_final` with `how=already_closed` and an `AUDIT clear` line with `how=done` and the same `n=`.

In every case the line must not carry `reason=NOT_PLANNED` (the line prints `reason=` at `settle.sh:858`), and gate 8 re-reads the issue. A bare closed issue is `done_unproven`, because an issue closed before closeout prints `ISSUE already_final how=already_closed note=none` at `settle.sh:858` before the marker scan at `:862`. Proof (c) is what lets the common `Fixes #N` merge qualify. This rule is stricter than the sentence pinned at `tests/skills/test_worker_contract.py:5480`, which counts any `already_closed`; that difference is owner question OI-3.

The skill pipes every `ISSUE` line it got. A normal run that went through the done-check prints two (`escalated why=no_verdict`, then the final one; `SKILL.md:63-64`), and the existing `check` reads the first match (`settle.sh:139`) and stays unchanged because it is not a release test.

### 4.5 Orca calls, in order

1. `orca orchestration run-current --json` (gate 9).
2. Snapshot: `orca orchestration worker-list --json`, then `orca orchestration worker-list --json --cursor <page.nextCursor>` while `page.hasMore` is true. Every page must have `ok` true, `scope.source` `bound`, the same `page.total` as page 1, and a cursor not seen before (matching `^[A-Za-z0-9_=-]+$` and not starting with `-`). At most 10 pages. After the last page the rows collected must equal `page.total`. Rows are `.result.workers[]`; the target is the one with `.dispatchId` equal to the argument.
3. The same snapshot again right before the release (gate 12).
4. `orca orchestration worker-release --dispatch <ID> --json`, once. Exit 1 is `failed why=release_unknown`; any other non-zero exit is `failed why=release_failed`; the answer is not parsed.
5. The same snapshot again. A row showing `terminalState` `released` is `released how=released state=released`; an unreadable or incomplete snapshot is `failed why=readback_failed`; any other state is `failed why=release_failed state=<state>`.

No retry and no `--retry-request`. The only flags passed are those above. Never `--run`, `--terminal-state`, `--include-remote`, `--limit`, `--retry-request`, `--pairing-code`, `--environment`, `--issue` or `--pr`. `settle.sh` may call exactly `run-current`, `worker-list`, `task-list`, `task-update` and `worker-release`; `worker-release` appears once in the file, inside `cmd_terminal`.

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md:159-253

```markdown
## 5. Code structure of `cmd_terminal`

Design sketch, not final code: names may change while building, behaviour may not. The style follows `cmd_task` (`settle.sh:1150-1250`): `set -u -o pipefail`, `jq -e` guards, one stdout line, details on stderr, `</dev/null` on every Orca and gh call that reads no stdin.

```bash
# terminal: release the finished worker's terminal after a done closeout, or keep it and say why.
T_ID=none T_HANDLE=none T_STATE=""
term_out() {   # term_out <status> <how=...|why=...>
    local line="TERMINAL $1 dispatch_id=$T_ID terminal=$T_HANDLE $2"
    [ -n "$T_STATE" ] && line="$line state=$T_STATE"
    printf '%s\n' "$line"
    [ "$1" = failed ] && exit 1
    exit 0
}
safe() { tr -d '\n' | tr -c 'A-Za-z0-9_.-' '_'; }          # same filter as settle.sh:1210
kv()   { tr ' ' '\n' <<<"$1" | sed -n "s/^$2=//p" | sed -n 1p; }

terminal_done_proof() {   # $1 final ISSUE line, $2 AUDIT line or empty: 0 when done is proven
    local st how note n
    [ "$(kv "$1" reason)" != NOT_PLANNED ] || return 1
    st=$(awk '{print $2}' <<<"$1") how=$(kv "$1" how) note=$(kv "$1" note) n=$(kv "$1" n)
    case "$st:$how" in
        settled:closed_now) return 0 ;;
        already_final:already_closed)
            case "$note" in posted | already_there) return 0 ;; esac
            [ -n "$2" ] && [ "$(awk '{print $2}' <<<"$2")" = clear ] &&
                [ "$(kv "$2" how)" = done ] && [ "$(kv "$2" n)" = "$n" ] && return 0
            ;;
    esac
    return 1
}

terminal_snapshot() {   # fills $WORK/rows.json with every row of the bound Run; 0 only when complete
    local rows="$WORK/rows.json" cursor="" seen=" " pages=0 total="" page
    printf '[]' >"$rows"
    while :; do
        pages=$((pages + 1)); [ "$pages" -le 10 ] || return 1
        if [ -z "$cursor" ]; then
            page=$(orca orchestration worker-list --json </dev/null 2>/dev/null) || return 1
        else
            page=$(orca orchestration worker-list --json --cursor "$cursor" </dev/null 2>/dev/null) || return 1
        fi
        jq -e '.ok == true and (.result.workers | type == "array") and .result.scope.source == "bound"
               and (.result.page.total | type == "number")' >/dev/null 2>&1 <<<"$page" || return 1
        [ -n "$total" ] || total=$(jq -r '.result.page.total' <<<"$page")
        [ "$(jq -r '.result.page.total' <<<"$page")" = "$total" ] || return 1
        jq -c --slurpfile cur "$rows" '$cur[0] + .result.workers' <<<"$page" >"$rows.new" && mv "$rows.new" "$rows" || return 1
        [ "$(jq -r '.result.page.hasMore' <<<"$page")" = true ] || break
        cursor=$(jq -r '.result.page.nextCursor // ""' <<<"$page")
        [[ "$cursor" =~ ^[A-Za-z0-9_=][A-Za-z0-9_=-]*$ ]] || return 1
        case "$seen" in *" $cursor "*) return 1 ;; esac
        seen="$seen$cursor "
    done
    [ "$(jq 'length' "$rows")" = "$total" ]
}

terminal_decide() {   # after a snapshot: sets T_HANDLE T_STATE and DECISION
    local rows="$WORK/rows.json" n row raw
    n=$(jq --arg d "$DISPATCH" '[.[] | select(.dispatchId == $d)] | length' "$rows")
    [ "$n" -eq 1 ] || { DECISION=identity_uncertain; return; }
    row=$(jq -c --arg d "$DISPATCH" '.[] | select(.dispatchId == $d)' "$rows")
    raw=$(jq -r '.agentTerminalHandle // ""' <<<"$row")
    T_HANDLE=$(safe <<<"$raw") T_STATE=$(jq -r '.terminalState // ""' <<<"$row" | safe)
    [ -n "$raw" ] || { DECISION=identity_uncertain; return; }
    [ "$T_STATE" = released ] && { DECISION=already_gone; return; }
    if [ "$(jq --arg d "$DISPATCH" --arg h "$raw" '[.[] | select(.dispatchId != $d and .agentTerminalHandle == $h
            and .terminalState != "released")] | length' "$rows")" -gt 0 ]; then DECISION=shared_handle; return; fi
    if [ "$T_STATE" = reclaimable ] && [ "$(jq -r '.projection.nextAction.kind // ""' <<<"$row")" = release ]; then
        DECISION=go
    else
        DECISION=not_releasable
    fi
}
```

`cmd_terminal` parses the arguments (4.1), runs gates 1 to 9 in order, then:

```bash
terminal_snapshot || term_out kept why=lookup_failed
terminal_decide;  terminal_gate_out "$DECISION"        # prints and exits for every decision except go
terminal_snapshot || term_out kept why=lookup_failed   # gate 12
terminal_decide;  terminal_gate_out "$DECISION"
orca orchestration worker-release --dispatch "$DISPATCH" --json </dev/null >/dev/null 2>&1; rc=$?
case "$rc" in 0) ;; 1) term_out failed why=release_unknown ;; *) term_out failed why=release_failed ;; esac
terminal_snapshot || term_out failed why=readback_failed
terminal_decide
[ "$DECISION" = already_gone ] && term_out released how=released
[ "$DECISION" = identity_uncertain ] && term_out failed why=readback_failed
term_out failed why=release_failed
```

`terminal_gate_out` maps `already_gone` to `already_gone how=already_released`, the other non-`go` decisions to `kept why=<decision>`, and returns for `go`. Two things to note for the implementer. First, `terminal_decide` already sets `T_STATE`, so every line after the first read carries `state=`. Second, `cmd_task` is not refactored: the merged check and the Orca-run check (`settle.sh:1190-1201`) are copied into `cmd_terminal` with a comment that they mirror `cmd_task`, because `task_out` prints and exits the whole process (`settle.sh:1136-1146`) and cannot be shared.

Header edits in `settle.sh`: the usage block (`:14-18`) gains the `terminal` line; "no stdin read except in check" (`:39`) becomes "no stdin read except in check and terminal"; "Writes" (`:40-41`) adds "and the Orca terminal release"; "Output" and "Exit" (`:30-38`) gain the `TERMINAL` line and "1 for failed"; the section comment "orca is called here and nowhere else" (`:1133`) becomes "orca is called in task and terminal, and nowhere else"; the main usage string (`:1256`) and the dispatcher (`:1259-1266`) gain `terminal`.

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md:304-330

```markdown
## 8. Contract edits (`src/superclaude/core/WORKER-CONTRACT.md`)

Rule for all of them: every phrase a test pins stays word for word, and the closed vocabulary of the Terminal settlement lines stays exactly the 13 backticked hyphenated tokens of `tests/skills/test_worker_contract.py:5995-6034`. This design only adds sentences and re-subjects one clause, so it removes no pin.

**O9 (`:326`)**, replacing the bullet; all six pinned phrases of `:4585-4596` are present:

> - 2026-12-04 (O9): after a closeout that settled the issue as done, with a merged pull request and no hand-back pending, `/sc:closeout` itself ends the finished worker's terminal by Orca's release operation (its `settle.sh terminal` step) and reports it in the `terminal` field of its result, and the coordinator tells the owner in one line per pull request, with no separate yes for each terminal; for `/sc:closeout`, any other closeout result leaves the terminal as it is, and the coordinator itself releases only a terminal that closeout kept, before a hand-back round, or on the person's own order; it never uses the terminal close command, closeout does not either, and the order is the exception named in the opening sentence of the Post-merge finish duty.

The O9 key-phrase tuple gains `/sc:closeout itself ends` and the limit `releases only a terminal that closeout kept, before a hand-back round`; no existing pin is removed.

**Closeout (`:451`):** add one sentence after the first: "It passes `--handback-clear` with it only after it read its run note and found no open hand-back round, no `HANDBACK STOPPED` line waiting for the person, no order of the person to keep that terminal or issue, and no open terminal ask."

**Merge check (`:458`):** "with the issue number and the Dispatch id of the Closeout duty" becomes "with the issue number and the Dispatch id (and `--handback-clear`, as the Closeout duty says)".

**Terminal settlement (`:461`)**, in the order of the paragraph:

1. Replace the opening clause with: "Under the owner's standing order of 2026-12-04 `/sc:closeout` releases, on the done path, the terminal of the Dispatch it is given (its `settle.sh terminal` step, reported in the `terminal` field of its result), and the coordinator releases a terminal that closeout kept only before a hand-back round or on the person's own order, without asking, and tells the owner afterwards in one line per pull request:" and keep the rest of that sentence (the Run id, each Dispatch id, the terminal handle, and the readback result or the kept code). The pins `the owner's standing order of 2026-12-04` and `without asking, and tells the owner afterwards in one line per pull request` (`:5478-5479`) stay contiguous.
2. Keep "The release asks the person nothing. It happens only when all three hold at a wake: the closeout issue item is `closed_now` or `already_closed`, the pull request is merged, and no hand-back is pending." verbatim (`:5480` and the weakening tests at `:5691-5693` and `:5700`). Here "the release" is the one on the done path, which is closeout's.
3. After the sentence that ends "...the three conditions are checked again at that wake.", insert: "The coordinator reads the `terminal` field of the closeout result and records the mark from it with the mapping below; a Dispatch whose field shows `released` or `already_gone` is never released again by the coordinator."
4. Replace "`/sc:closeout` stays on the never-as-worker list for this duty." with "`/sc:closeout` stays on the never-as-worker list: a worker never runs it, so closeout never releases a worker's own terminal." The pin `The coordinator never ends a terminal by stop, abandon or terminal close` (`:5481`) is untouched.
5. After "...or `not-releasable` (the rest).", insert: "A terminal kept this way is released by the coordinator only before a hand-back round starts, or on the person's own order." The keep sentence itself, pinned at `:5498` and in the mutation at `:5694-5699`, is unchanged.
6. After that, insert the mapping as one sentence (no full stop inside it, because the vocabulary test splits sentences at full stops, and `shared-handle` must share a sentence with `waiting-on-person`): "Closeout's `terminal` field maps to marks as follows: `released` and `already_gone` record `terminal-released`; `failed` records `terminal-retained` with `release-failed`; `kept` with `not_done` or `handback_pending` records `terminal-retained` with `handback-open`; `kept` with `shared_handle` records `terminal-pending` in state `waiting-on-person` with the reason `shared-handle`; `kept` with `lookup_failed`, `no_orca`, `no_orca_run` or `dispatch_not_completed` records `terminal-pending` in state `waiting`; `kept` with `identity_uncertain` records `terminal-retained` with `identity-uncertain`; `kept` with `handback_unknown` is decided by the coordinator from its own run note (an open round or a stop line is `handback-open`, the person's order is `person-kept` or `person-declined`, an open terminal ask is `terminal-pending` in state `waiting`, and none of these is `not-releasable` until OI-2 is answered); every other `kept` token records `terminal-retained` with `not-releasable`; `not_applicable` writes no mark and is reported once."

Unchanged: `:456` (Post-merge finish opening), `:457` (the person-run notice, until OI-2 is answered), `:459` (Not-done result, OI-1), `:462` (Terminal accounting) and `:471` (Never). Their pins (`_L446_EXCEPTION` at `test_worker_contract.py:5930-5933`, `_NEVER_SETTLEMENT` at `:5881-5885`) hold.

The contract now says two things at once that only the owner can reconcile (OI-1): D2 has the coordinator release a kept terminal before a hand-back round, while `:459` sends the hand-back instruction to the idle agent in that same terminal and "starts no worker". Releasing first removes the agent the instruction goes to. This design does not resolve it and does not edit `:459`; it adds the acceptance requirement that no send ever targets a released terminal.

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md:331-388

```markdown
## 9. Test design

Run after every edit group: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q`. The contract file is run in full, because several pins sit in tuples far from the lines edited.

### 9.1 `tests/skills/test_closeout_protocol.py`

**Fake Orca** (`:331-382`, `worker-list` at `:368-369`): extend, keeping the old shape working for the existing `task` tests.

- `worker-list` returns the verified shape of F1 and F2 (only the fields the step reads: `dispatchId`, `taskId`, `dispatchStatus`, `agentTerminalHandle`, `terminalState`, `projection.nextAction.kind`), honours `--cursor` through a `pages` key, reports `page.total`, `page.hasMore`, `page.nextCursor` and `scope.source` (default `bound`), and can return a different snapshot on each read.
- `worker-release --dispatch <id> --json` moves the matching row from `reclaimable` to `released`, answers `already_released` on a repeat, and honours `rules` for exit codes and a no-op.
- `cmd_task`'s lookup (`[.. | objects | select(.dispatchId? == $d)] | first`, `settle.sh:1208`) takes the first object in document order, which is the row and not its nested `projection`; the extended fake must keep that order so the old `task` tests stay green.

**New tests, at least** (one assertion group per gate of 4.3, in gate order):

| Gate | Cases |
|---|---|
| 0 | refusals for `--dispatch` values `--run`, `--json`, empty, whitespace and a slash; acceptance of `ctx_1`; repeated and unknown flags; missing or non-numeric `<PR>` |
| 1, 2 | `--match differs` gives `merge_differs` with no Dispatch (paired); no `--dispatch` gives `not_applicable why=no_dispatch`; neither makes a `gh` or `orca` call |
| 3 | no `ISSUE` line; unknown first word; two `TASK` lines; earlier `ISSUE` line that is not `no_verdict`; `AUDIT` for another `n=`; both normal orders of the two `ISSUE` lines (INV-015) |
| 4 | released on `closed_now`; on `already_closed` with `note=posted` and `already_there`; on `already_closed` with a matching `AUDIT clear how=done`; `done_unproven` on a bare `already_closed` (also the rerun case) and on `reason=NOT_PLANNED`; `not_done` on `left_open`; `unclear` on each escalated token |
| 5 | `handback_pending`, `audit_escalated`, `audit_missing` |
| 6 | `task_open` on escalated, `none_found` and `already_failed` (an old failed Dispatch passed in); `dispatch_not_completed` for `dispatch=dispatched` and `dispatch=failed`; `left_open` with a failed Task is `not_done` (paired) |
| 7 | no `--handback-clear` is `handback_unknown`; the flag lets the run go on |
| 8 | `not_merged`, `issue_changed` (open; `NOT_PLANNED`), `lookup_failed` when `gh` fails, each with no Orca call; a stale closed receipt for an open issue |
| 9 | no `orca` on the path is `no_orca`; `run: null` is `no_orca_run` |
| 10 | target on page 2 is found; each of these is `lookup_failed`: eleventh page, failed page, `ok` false, cursor cycle, bad cursor shape, `scope.source` `all` or `flag`, total changing between pages, rows collected not equal to the total; zero rows, two rows and an empty handle are `identity_uncertain` |
| 11 | `released` row: `already_gone`, no `worker-release` call, a second full run also `already_gone`; `shared_handle` when another row on the handle is not `released`; `retained`, `release_pending`, `release_unknown`, `active`, and `reclaimable` with `nextAction.kind` none are `not_releasable` with `state=` |
| 12 | a snapshot that changes between the first read and the re-read gives zero releases and the tripped gate's token |
| 13 | exact Orca call order on success: `run-current`, snapshot, snapshot, `worker-release --dispatch ctx_1 --json`, snapshot; exit 1 is `failed why=release_unknown`; another non-zero exit is `release_failed`; a no-op release is `release_failed` with `state=`; a failed readback is `readback_failed`; exit code 1 and the block still printed in a full run |

**Contract tests of the files themselves:** `check` ignores a `TERMINAL` line; the tokens of 4.2 match `refs/settle.md`; the `terminal` keys of `templates/result.md` match `refs/result.md`; the order of wave 2 steps (a) to (e) is pinned; the never-a-worker sentence of the skill and the command is pinned; the direct-script route and the skill route give the same eligibility, at most one release and the same field; the attestation travels from the command's option to step (e) to the script, and an absent flag keeps; `scripts/worktree_cleanup.py` never names `scheduled_tasks` (true today, a static test keeps it true).

**Changed tests:**

- `test_settle_script_source_scan` (`:1433`): drops `worker-release` from its list (`:1438`) and asserts it occurs once, inside `cmd_terminal`.
- `NEVER_IN_A_SCRIPT` (`:4137-4151`, applied `:4154-4165`): split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`; `worker-stop`, `worker-abandon`, `worker-start`, send and terminal close stay banned everywhere.
- Full-run test (`:4177-4200`): its ban at `:4195-4197` stays for a task-only run; a new full run with `terminal` has exactly one `task-update` and one `worker-release`.
- Template test (`:3919`): gains the five `terminal` keys.
- Unchanged: the 16-token pin (`:3234-3237`) and the four-verb task test (`:3346`).

### 9.2 `tests/commands/test_closeout_command.py`

`OPTION_ROWS` (`:14`) and the argument-hint pin (`:57`) gain `--handback-clear`; the options test (`:60-61`, named for three arguments) is renamed for four; the 100-line cap (`:107-108`) holds at exactly 100; the Will lists stay equal (`:131-140`); the plugin byte copy (`:66-71`, `:151`) passes after `make build-plugin`.

### 9.3 `tests/skills/test_worker_contract.py`

The O9 tuple (`:4585-4596`) gains two pins and loses none. `settlement_scope` (`:5477-5485`) keeps its seven pins and gains pins for the re-subjected first clause, the reading-of-the-field sentence, the never-as-worker clause and the "released by the coordinator only before a hand-back round" sentence. `settlement_not_done` (`:5496-5499`) is unchanged. The mapping sentence gets its own pin. New pins cover the wording added to `:451` and `:458`. The closed vocabulary test (`:6030`) must pass unchanged. No existing pin or mutation (`:5691-5700`) is removed.

### 9.4 Requirement to check

| Requirement | Design element | Verified by |
|---|---|---|
| REQ-1209001 close on done and report | gates 0 to 13, FR-7 step (e), `closeout.terminal` | the success-path tests in 9.1, then live check V-2 |
| REQ-1209002 keep otherwise and say why | gates 1 to 12, the `kept` tokens | one test per token in 9.1 |
| REQ-1209003 narrower rule in skill, command and contract | sections 6 and 8 | wording pins in 9.2 and 9.3 |
| REQ-1209004 four named cases | 9.1 gates 4, 5, 7, 11 | the named tests (done, not done, hand-back pending, already gone) |
| REQ-1209005 archive and retire pass | no code change; V-2 | live check V-2 only |

```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261211-171844/source.md:428-460

```markdown
## 13. Corrections from the plan review (regeneration brief)

This section comes from the review of the first plan built from sections 1 to 12 (report `.dev/reflect/pre-designSpec-20261211162724/REPORT.md`, findings M-1 to M-10 and notes N-1 to N-7). Where it disagrees with sections 1 to 12, this section wins. The plan built from this design carries every correction below and does not repeat the defects they name.

### Blocking corrections

Correction 1, plugin copies (replaces every mention of `make build-plugin` and of "regenerated, never hand-edited" in sections 1 to 12). `make build-plugin` reads `plugins/superclaude` and writes only `dist/plugins/superclaude` (`Makefile:68-71`, `scripts/build_superclaude_plugin.py:16-17`), so it never updates the tracked copies under `plugins/superclaude/`. The byte-copy test `tests/commands/test_closeout_command.py` (`:151-167`) compares the whole closeout skill tree and the command. The copies are therefore made with `cp -p`, the source over its copy, for every file of `src/superclaude/skills/sc-closeout-protocol/` that exists in the plugin tree and for `src/superclaude/commands/closeout.md`, keeping the executable bit of `settle.sh` and `branch-landed.sh`, and checked with `cmp` over every file. This is done twice: after the edits of `SKILL.md` and `closeout.md`, and again after the last edit under `src/superclaude/`. The plugin copies are never edited in place.

Correction 2, test edits that the first tasks break. Three existing tests fail as soon as the script holds `worker-release` and the result template holds the `terminal:` group: `test_settle_script_source_scan` (drops `worker-release` from its banned list and asserts it occurs once, inside `cmd_terminal`), `test_scripts_hold_none_of_the_forbidden_commands` through `NEVER_IN_A_SCRIPT` (split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`), and `test_result_template_holds_every_field_and_parses` (gains the five `terminal` keys). All three are edited at the start of the first test task, before any acceptance check that runs the whole file `tests/skills/test_closeout_protocol.py`; the list of changed tests in section 9.1 loses them from the later task.

Correction 3, never-a-worker pin. Only `src/superclaude/commands/closeout.md` (line 19) holds the "never a worker" sentence, and the contract holds the never-as-worker clause. `SKILL.md` holds no such sentence and none is added. The pin of section 9.1 covers the command sentence and the contract clause only.

Correction 4, O9 pin text. The new O9 text of section 8 writes `/sc:closeout` in backticks, so the pin is the literal `` `/sc:closeout` itself ends `` with its backticks, and it is added as a limit of the O9 row. The row has one key phrase string, which stays as it is; the words "key phrase" for the new pin in sections 8 and 9.3 become "limit".

Correction 5, write-verb classification. `tests/skills/test_worker_contract.py` lists every `gh pr` or `gh api` line of the skills, commands and agents in `WRITE_VERB_CLASSIFICATION` by its exact stripped text (`:2815-2887`, `:4296-4313`) and fails on an unlisted or stale line. The merged check that `cmd_terminal` copies from `cmd_task` ends in a different failure handler, so its text is new. The contract-test task adds an entry (category `never-worker`, reason `_CLOSEOUT_REASON`) for each new `gh pr` or `gh api` line of `settle.sh`, once the script text is final, and leaves no stale entry.

### Medium corrections

Correction 6, gate 6. Only `completed` passes. A `TASK` line with no `dispatch=` value is `dispatch_not_completed` too; the words "(or none)" of the gate table mean exactly this. The gate 6 tests cover the missing value.

Correction 7, no send to a released terminal. The acceptance requirement of section 8 is carried: nothing in the edited Terminal settlement paragraph tells the coordinator to send an instruction to a terminal it has released, the Not-done result duty (`WORKER-CONTRACT.md:459`) is unchanged, and the pull request notes state the requirement as the acceptance check for whatever resolves the owner question OI-1.

Correction 8, final checks. The final checks of section 12 also run `make lint`, `uvx ruff@0.15.20 format --check src/ tests/` and `uvx --from shellcheck-py==0.9.0.6 shellcheck --severity=warning` on `settle.sh`, which are the checks that CI and the pre-commit hooks run, with the tool versions they pin (the ruff of the project environment is newer and formats differently, and shellcheck is not installed in the workspace).

Correction 9, `gh` text in comments and documents. `tests/skills/test_closeout_protocol.py` (`:1461-1464`) requires `--repo` on every `gh issue` or `gh pr` text in `settle.sh`, comments included, and (`:4124-4132`) on every Markdown file of the skill and the command. New comments and reference text name such commands only with `--repo "$GH_REPO"`, or do not name them.

Correction 10, pre-push recheck. The pull request notes tell the pull request step to re-check the neighbouring work #869 and #881 before the final push.

### Note corrections

Constraints allow the package's own `./artifacts/` and the plugin byte copies of correction 1. The pull request notes also list the follow-up OI-10 (a Run past 100 rows) and the owner decision OI-8. The documentation task depends on the test tasks it runs. `SKILL.md` holds no `why=<token>` other than the 16 tokens and `gh_failed` (test `:3844-3845`). The header Writes line of `settle.sh` does not name `worker-release`, so the verb occurs once. The documentation task also updates the closeout line of `docs/user-guide/commands.md` (line 107) so it no longer describes closeout without a terminal release.

<!-- sc:issue:criteria v1 issue=1209 body_sha256=e6d53ceed8d6d79c78c1e35c76ba5265e2285f5edc4007426aea24aeee105c9d items=5 items_sha256=9a74363b096342852a85595f92036ac7892d4f944f98e32db68730b262d1bce6 -->
```

## Coverage slice

Parsed requirements: 5 (all matched). Inferred rows kept: 252; union coverage 0.8093.

| Requirement | Source | Matched tasks | Method |
|---|---|---|---|
| REQ-1209001 | parsed | Task 1, Task 2, Task 3, Task 4, Task 9, Task 14 | exact |
| REQ-1209005 | parsed | Task 10, Task 14 | exact |
| REQ-1209002 | parsed | Task 1, Task 2, Task 3, Task 4, Task 7, Task 8 | exact |
| REQ-1209003 | parsed | Task 4, Task 5, Task 6, Task 7, Task 10, Task 11, Task 12, Task 13 | exact |
| REQ-1209004 | parsed | Task 8, Task 9, Task 10 | exact |

Inferred rows with no task match (word overlap below 0.6):

| id | quote | citation | match result |
|---|---|---|---|
| INF-002 | Words in the form `file:line` are current lines and must be re-read when building | source.md:6 | none (none, 0.556) |
| INF-003 | 1. What this design delivers | source.md:8 | none (none, 0.5) |
| INF-016 | requiring `bound` on every page scopes the read to the coordinator's Run | source.md:38 | none (none, 0.571) |
| INF-017 | the `runId` comparison and the `other_run` token are dropped (DD-3) | source.md:39 | none (none, 0.167) |
| INF-019 | The owner's decisions D1 to D9 of the requirements are taken as given. | source.md:46 | none (none, 0.286) |
| INF-021 | owner question; recommended answer is to cover what closeout could not reach | source.md:69 | none (none, 0.571) |
| INF-022 | follow-up issue, out of scope | source.md:77 | none (none, 0.333) |
| INF-028 | Stdout: exactly one line. Stderr: details. | source.md:91 | none (none, 0.5) |
| INF-035 | One token per gate; the person's keep order and an open S14 ask have no token of their own because the attestation covers them (DD-9). | source.md:110 | none (none, 0.4) |
| INF-036 | 4.3 Ordered gates | source.md:112 | none (none, 0.5) |
| INF-037 | First match wins. Nothing is read or written past the gate that matched. | source.md:114 | none (none, 0.333) |
| INF-043 | no `TASK` line, `escalated`, `none_found`, or `already_final how=already_failed` is `task_open` | source.md:124 | none (none, 0.571) |
| INF-056 | The reported reason is the first gate that matches, so paired cases are deterministic | source.md:134 | none (none, 0.5) |
| INF-057 | No title, issue number, worktree name or first-row fallback identifies the target. A remote row never authorizes the release of a local terminal (no `--include-remote`). | source.md:135 | none (none, 0.412) |
| INF-058 | 4.4 Done proof | source.md:137 | none (none, 0.5) |
| INF-064 | A bare closed issue is `done_unproven` | source.md:145 | none (none, 0.5) |
| INF-066 | the existing `check` reads the first match (`settle.sh:139`) and stays unchanged because it is not a release test. | source.md:147 | none (none, 0.538) |
| INF-079 | Design sketch, not final code: names may change while building, behaviour may not. | source.md:161 | none (none, 0.375) |
| INF-085 | Plain English, no em or en dashes (`SKILL.md:54`). | source.md:256 | none (none, 0.5) |
| INF-091 | The script calls `orca` itself; this skill never runs an Orca verb by hand. | source.md:260 | none (none, 0.556) |
| INF-115 | a complete block can carry `failed` with `release_unknown`, and that is stated, not hidden. | source.md:287 | none (none, 0.429) |
| INF-126 | This design only adds sentences and re-subjects one clause, so it removes no pin. | source.md:306 | none (none, 0.556) |
| INF-127 | all six pinned phrases of `:4585-4596` are present | source.md:308 | none (none, 0.5) |
| INF-135 | The pins `the owner's standing order of 2026-12-04` and `without asking, and tells the owner afterwards in one line per pull request` (`:5478-5479`) stay contiguous. | source.md:320 | none (none, 0.579) |
| INF-136 | verbatim (`:5480` and the weakening tests at `:5691-5693` and `:5700`) | source.md:321 | none (none, 0.571) |
| INF-141 | The keep sentence itself, pinned at `:5498` and in the mutation at `:5694-5699`, is unchanged. | source.md:324 | none (none, 0.444) |
| INF-144 | `not_applicable` writes no mark and is reported once. | source.md:325 | none (none, 0.5) |
| INF-149 | The contract file is run in full, because several pins sit in tuples far from the lines edited. | source.md:333 | none (none, 0.417) |
| INF-155 | refusals for `--dispatch` values `--run`, `--json`, empty, whitespace and a slash | source.md:347 | none (none, 0.5) |
| INF-158 | both normal orders of the two `ISSUE` lines (INV-015) | source.md:349 | none (none, 0.286) |
| INF-159 | `done_unproven` on a bare `already_closed` (also the rerun case) and on `reason=NOT_PLANNED` | source.md:350 | none (none, 0.571) |
| INF-191 | The closed vocabulary test (`:6030`) must pass unchanged. No existing pin or mutation (`:5691-5700`) is removed. | source.md:377 | none (none, 0.417) |
| INF-194 | The pull request therefore ships the default order of DD-10 and carries the procedure for the coordinator or the owner. | source.md:391 | none (none, 0.417) |
| INF-195 | V-1, before shape-dependent code is trusted | source.md:393 | none (none, 0.5) |
| INF-203 | 11. Risks, owner questions, and the smaller option | source.md:404 | none (none, 0.5) |
| INF-204 | no `orca` call in `settle.sh` has a timeout today, and the new calls follow that convention | source.md:406 | none (none, 0.5) |
| INF-207 | OI-2: should the coordinator also release terminals closeout could not reach | source.md:411 | none (none, 0.5) |
| INF-216 | justify every hit (the new text adds none) | source.md:423 | none (none, 0.5) |
| INF-217 | Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. | source.md:424 | none (none, 0.556) |
| INF-218 | Commit on the feature branch, then `/sc:pr-submit --monitor 3`, with the owner's decided block in the body, the three questions above, and `Refs #1209`. | source.md:424 | none (none, 0.562) |
| INF-219 | Neighbouring work to re-check before the final push: #869 (other paragraphs of `WORKER-CONTRACT.md`) and #881 (what counts as ignored local state; it must not whitelist the lock). | source.md:426 | none (none, 0.556) |
| INF-220 | 13. Corrections from the plan review (regeneration brief) | source.md:428 | none (none, 0.167) |
| INF-222 | The plan built from this design carries every correction below and does not repeat the defects they name. | source.md:430 | none (none, 0.2) |
| INF-223 | Blocking corrections | source.md:432 | none (none, 0.0) |
| INF-224 | Correction 1, plugin copies (replaces every mention of `make build-plugin` | source.md:434 | none (none, 0.571) |
| INF-238 | Medium corrections | source.md:444 | none (none, 0.0) |
| INF-244 | New comments and reference text name such commands only with | source.md:452 | none (none, 0.5) |
| INF-246 | Note corrections | source.md:456 | none (none, 0.5) |
| INF-247 | Constraints allow the package's own `./artifacts/` and the plugin byte copies of correction 1. | source.md:458 | none (none, 0.375) |
