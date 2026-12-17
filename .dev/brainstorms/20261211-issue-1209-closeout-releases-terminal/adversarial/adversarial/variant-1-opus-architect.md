# Spec: closeout releases the finished worker's terminal

Base: branch `ironbelly/issue-1209` at `b0de334c1` (#1088 and #1053 merged). Every `file:line` below was read in this checkout.

## Decisions taken as given (owner decided; do not reopen)

- D1. Closeout owns the release on the `done` path. The owner's standing order (O9, 2026-12-04) is the cited authority (`.dev/issues/1209/issue-summary.md:57`).
- D2. The coordinator releases only a terminal that closeout kept, and only before a hand-back round.
- D3. The verb is Orca's `orca orchestration worker-release --dispatch <id> [--json]`. Never `terminal close`, `worker-stop`, `worker-abandon` or `send`, and never the pipeline's `release-worker` verb (`src/superclaude/cli/issue_pipeline/cli.py:201`).
- D4. A terminal that is already gone is a reported outcome, never a closeout failure.
- D5. The release goes before the task settling only if a throwaway release on a test Run shows that releasing flips the Task.
- D6. The work builds on the two-item base of #1088: `check` reads `ISSUE` and `TASK` (`scripts/settle.sh:138`).
- D7. O9 and Terminal settlement change in the same pull request as the code, together with the tests that pin their wording.

## Functional requirements

All paths are relative to `src/superclaude/skills/sc-closeout-protocol/` unless they start with `src/`, `tests/` or `scripts/`.

**FR-1. New subcommand.** `settle.sh` gets a sixth step, `cmd_terminal`, added to the `main` dispatch next to `task) cmd_task` (`scripts/settle.sh:1263`). It is called as:

```text
settle.sh terminal <PR> [--dispatch ID] [--keep] [--match M]   (reads the ISSUE, TASK and optional AUDIT lines on stdin)
```

The header usage block (`scripts/settle.sh:14-18`) gains this line. The header's contract line "no stdin read except in check" (`:39`) becomes "no stdin read except in check and terminal". The "Writes" line (`:40-41`) adds "and the Orca terminal release". Flags are parsed with the existing `once` and `need_value` helpers (`:72-82`). An unknown flag, a repeated flag, or a missing `<PR>` prints `SETTLE_FAIL usage` and exits 2.

**FR-2. Output line.** The step prints exactly one stdout line:

```text
TERMINAL <status> dispatch=<id or none> how=<token> [state=<terminalState read>]
TERMINAL <status> dispatch=<id or none> why=<token> [state=<terminalState read>]
```

The status words are `released`, `already_gone`, `kept` and `not_applicable`. The closed token sets (`how`/`why`) are:

| status | tokens |
|---|---|
| `released` | how `released` |
| `already_gone` | how `already_released` |
| `kept` | why `not_done`, `handback_pending`, `items_open`, `keep_requested`, `merge_differs`, `not_merged`, `no_orca`, `no_orca_run`, `lookup_failed`, `identity_uncertain`, `still_active`, `retained`, `release_pending`, `release_unknown`, and `not_reached` (set only by the skill, never printed by the script) |
| `not_applicable` | why `no_dispatch`, `not_found` |

`state=` is the `terminalState` value Orca gave, sanitized as `DISPATCH_STATE` is at `scripts/settle.sh:1210`. It is left out when no row was read. The step exits 0 on every status and exits 2 only on `SETTLE_FAIL`, so the step can never escalate or fail a closeout (D4).

**FR-3. Gate order (first match wins; nothing is read or written past the gate that matched).**

1. No `--dispatch`: `not_applicable why=no_dispatch`. The terminal is never found by title, because a title match is the `identity-uncertain` case of `WORKER-CONTRACT.md:461`.
2. `--match differs`: `kept why=merge_differs`.
3. The stdin `ISSUE` line does not show a done close: `kept why=not_done`. A done close is `settled how=closed_now`, or `already_final how=already_closed` with `note=posted` or `note=already_there`. This is the same rule that passes `--issue-done` (`SKILL.md:65`) and is implemented as one helper, `issue_line_is_done`. A missing or unparsable `ISSUE` line also counts as `not_done`.
4. A hand-back is pending in this run: the `ISSUE` line carries `how=left_open`, or an `AUDIT flagged` line is present. Result: `kept why=handback_pending`.
5. The `TASK` line is missing, or its status is `escalated` or `none_found`: `kept why=items_open`. This mirrors the coordinator's keep on `partial` (`WORKER-CONTRACT.md:461`).
6. `--keep`: `kept why=keep_requested`.
7. `gh pr view <PR> --repo <R> --json mergedAt` is re-read, exactly as at `scripts/settle.sh:1192-1194`. An empty `mergedAt` gives `kept why=not_merged`. A failed read gives `kept why=lookup_failed`.
8. Orca is checked as `cmd_task` does (`:1197-1201`). The results are `kept why=no_orca` and `kept why=no_orca_run`.

**FR-4. Orca call sequence (exact, nothing else).**

1. `orca orchestration run-current --json`
2. `orca orchestration worker-list --json`, followed by `orca orchestration worker-list --json --cursor <page.nextCursor>` until no cursor is returned, with at most 10 pages. If the cap is reached or any page fails, the result is `kept why=lookup_failed`. The step selects every object whose `dispatchId` equals `--dispatch`:
   - 0 rows: `not_applicable why=not_found`.
   - More than 1 row: `kept why=identity_uncertain`.
   - 1 row, by its `terminalState`: `released` gives `already_gone how=already_released` with no release call. `retained` gives `kept why=retained` (a context-only Dispatch made by `orchestration dispatch`). `active` gives `kept why=still_active`. `release_pending` and `release_unknown` give `kept` with that state as the `why`. `reclaimable` goes on to step 3.
3. `orca orchestration worker-release --dispatch <id> --json`, run once. Exit 1 gives `kept why=release_unknown`. Exit 0 goes on to step 4. The JSON of the release is not parsed for status, because its field names are not documented in `--help`. The readback decides.
4. The step reads `worker-list` again, paged as in step 2. Row `released` gives `released how=released state=released`. Row `already_released` cannot occur in a list. Any other state gives `kept why=<that state>` if it is in the token set, else `kept why=lookup_failed`. The release is never retried.

No `--run`, `--terminal-state`, `--retry-request`, `--issue` or `--pr` flag is passed. The list is scoped to the bound Run, as `worker-list --help` states.

**FR-5. Shared lookup helper.** The row lookup becomes one function, `worker_rows_for_dispatch <id>`, which prints a JSON array. `cmd_terminal` uses it. `cmd_task` (`:1206-1208`) may move to it only if every existing task test keeps the same output. This is the extension seam for later terminal-accounting steps.

**FR-6. Skill wave order.** `SKILL.md` wave 2 gets step **(e) Terminal**, run after (c) Task and (d) Audit and before wave 3. The skill pipes the `ISSUE`, `TASK` and (when step (d) ran) `AUDIT` lines into `settle.sh terminal <PR> [--dispatch <id>] [--keep] --match <M>`. It passes `--dispatch` exactly when the command received it, and `--keep` exactly when the command received `--keep-terminal`. A STOP in wave 0 or wave 1 never reaches step (e). If V-1 (below) shows that a release flips the Task, step (e) moves before (c), and only the wave text and `refs/result.md` change. The script stays the same because it reads the `TASK` line only when one is given. In that order, gate 5 is skipped.

**FR-7. Command option.** `src/superclaude/commands/closeout.md` gets the optional flag `--keep-terminal` (no value). The coordinator passes it while its run note shows an open hand-back round for the issue: a remaining-sent mark with an unread result, or a `HANDBACK STOPPED` line waiting. This makes closeout's "no hand-back pending" name the same moment as `WORKER-CONTRACT.md:461`. The `--dispatch` row text becomes "The worker's Dispatch id; used to find the worker's task and, after a done closeout, to release its terminal". The `argument-hint` is updated.

## Answers to the seed brief's open questions

1. **Handle.** It is the Dispatch id the caller passes as `--dispatch`, matched on `dispatchId` in the full paged `worker-list`. Several rows give `kept why=identity_uncertain`. Reason: `worker-release` takes only `--dispatch`, and the coordinator already passes that id to closeout (`WORKER-CONTRACT.md:451`).
2. **No hand-back pending, and merged.** Merged is re-read by the script from `mergedAt`. No hand-back pending is read from this run's `ISSUE` and `AUDIT` lines on stdin, plus the caller's `--keep-terminal` for rounds only the coordinator can see. The `TERMINAL` line is not an item line for `check`. Reason: the script owns every status decision, and the coordinator's run note is outside the script's reach.
3. **Does a release flip the Task?** UNVERIFIED. The default order is after `task`. Check V-1 decides, and FR-6 makes a swap a doc-only change. Reason: `worker-list --help` says "Terminal state is process accounting and is reported separately from Task status; a completed Task can still own a live terminal", which points to no flip, but D5 requires the live check.
4. **Where the step lives.** A new `settle.sh terminal` subcommand that the skill calls. Reason: it keeps its own line, gates and exit rule, so `cmd_task`'s tested behaviour is unchanged, and the order relative to `task` lives in one sentence of `SKILL.md`.
5. **Line and values.** `TERMINAL <released|already_gone|kept|not_applicable> dispatch=<id> how=|why=<token> [state=<s>]`, with the closed sets in FR-2. Reason: this is the same shape as every other step line in `refs/settle.md` section 2.
6. **Coordinator versus worker session.** They do not differ, because closeout never runs in a worker's terminal: "`/sc:closeout` is for a person or the orchestrator, never a worker" (`commands/closeout.md:19`), and it is on the never-as-worker list (`WORKER-CONTRACT.md:456`). Orca also closes "only the exact coordinator-owned agent terminal of that worker". Reason: a self-release cannot be reached, so no extra guard code is needed. A test pins the never-a-worker sentence.

## Result block and check contract

- `refs/result.md` field table (`:9-22`) gains one row after `closeout.task`: `closeout.terminal` with the keys `status`, `detail`, `dispatch`, `state`.
- `templates/result.md` gains, after the `task:` block (`:22-26`):

```yaml
  terminal:
    status: <released | already_gone | kept | not_applicable | null>
    detail: <how or why token or null>
    dispatch: <dispatch id or null>
    state: <terminalState read or null>
```

- `detail` holds the `how`/`why` token. `dispatch` holds the `--dispatch` value (`null` for `no_dispatch`). `state` holds the `state=` value, or `null`.
- On `stopped`, all four keys print `null`. If step (e) printed `SETTLE_FAIL`, the block prints `status: kept`, `detail: not_reached`, and `refs/settle.md` gets `not_reached` as a terminal `why` token.
- **Not an item.** Like `closeout.audit` (`refs/result.md:26`), the terminal field adds no `escalations` entry and never turns `complete` into `partial`. `settle.sh check` keeps reading only `ISSUE` and `TASK` (`scripts/settle.sh:138`) and ignores a `TERMINAL` line on its input. The skill does not pass that line to `check`. `refs/result.md` "The check" says this in one sentence.
- `refs/settle.md` section 2 gets a `TERMINAL` row in the line-shape table (`:20-25`) and one paragraph with the status words and the closed tokens. The table rows `check` reads with its pattern (`scripts/settle.sh:136`), which match `issue|task|both|any`, are not extended, so no terminal token becomes an escalation token.

## Contract and rule wording

**SKILL.md:118** and **closeout.md:75**, identical text:

> Stop, abandon or message a worker or its Dispatch, or release a worker's terminal in any way other than `settle.sh terminal`: under the owner's standing order of 2026-12-04 (O9) closeout releases the one Dispatch passed as `--dispatch` with Orca's `worker-release`, only after a done closeout of a merged pull request with no hand-back pending.

**SKILL.md:124** and **closeout.md:81**: "Pass an Orca link flag, or call `orca` anywhere but in `settle.sh task` and `settle.sh terminal`."

**SKILL.md Will Do** and **closeout.md Will** each gain: "Release the finished worker's terminal after a done closeout, or keep it and say why, in the `terminal` field." The two lists must stay equal (`tests/commands/test_closeout_command.py:131`).

**WORKER-CONTRACT.md:326, O9**, replaced with:

> 2026-12-04 (O9): after a closeout that settled the issue as done, with a merged pull request and no hand-back pending, `/sc:closeout` releases the finished worker's terminal by Orca's release operation (`worker-release`) and reports it in the `terminal` field of its result; the coordinator tells the owner in one line per pull request, with no separate yes for each terminal. The coordinator itself releases only a terminal that closeout kept, before a hand-back round; neither uses the terminal close command, stop or abandon, and the coordinator's release is the exception named in the opening sentence of the Post-merge finish duty.

**WORKER-CONTRACT.md:461, Terminal settlement.** The paragraph is narrowed. The marks, the six codes, the keep-order check, the person's release order and the accounting stay. The changes are:

- The first sentence becomes: "Under the owner's standing order of 2026-12-04 `/sc:closeout` releases the finished worker's terminal on a done closeout; the coordinator records the outcome from the result's `terminal` field and itself releases only a terminal that closeout kept, before a hand-back round, or on the person's own order."
- New mapping sentence: `released` and `already_gone` write `terminal-released`. `kept why=handback_pending` or `not_done` writes `terminal-retained` with `handback-open`. `release_unknown` and `release_pending` write `release-failed`. `identity_uncertain` writes `identity-uncertain`. Every other `kept` writes `not-releasable`. `not_applicable` writes no mark and is reported once.
- New sentence: "While a hand-back round is open for an issue, the coordinator passes `--keep-terminal` to every closeout it runs with that issue's Dispatch id."
- "`/sc:closeout` stays on the never-as-worker list for this duty" stays.

`WORKER-CONTRACT.md:456` (Post-merge finish opening) and `:471` (Never) keep their wording. They govern the coordinator's own remaining release, and their pinned strings (`tests/skills/test_worker_contract.py:5881-5885`, `:5930-5933`) still hold.

## Test plan

**tests/skills/test_closeout_protocol.py**. The fake `orca` (`:364-381`) gains a `worker-release` verb:
- It moves the matching worker row's `terminalState` from `reclaimable` to `released`.
- It replies `already_released` on a repeat.
- It honours `rules` for exit 1.
- `worker-list` honours `--cursor` through a `pages` state key.

New tests:
- `test_terminal_released_on_done_merged_no_handback`: the line is `TERMINAL released dispatch=ctx_1 how=released state=released`. The Orca calls are exactly run-current, worker-list, worker-release, worker-list.
- `test_terminal_kept_on_not_done` (`ISSUE settled ... how=left_open`): `kept why=not_done` (gate 3 wins over gate 4), and no `worker-release` call.
- `test_terminal_kept_on_unclear_or_escalated_issue` (parametrized `unclear`, `no_verdict`, `reopened`, `merge_differs`): kept, no release.
- `test_terminal_kept_on_pending_handback` (flagged `AUDIT` line, and `--keep`): `handback_pending` and `keep_requested`.
- `test_terminal_kept_on_escalated_task`: `kept why=items_open`.
- `test_terminal_kept_when_pr_not_merged`: `kept why=not_merged`, with no Orca call after the `gh` read.
- `test_terminal_already_gone`: the row is `released`, so the result is `already_gone how=already_released` with no release call. A second run of the full happy path is also `already_gone`.
- `test_terminal_no_orca` and `test_terminal_no_orca_run`: exit 0, kept.
- `test_terminal_release_unknown`: release exit 1 gives `kept why=release_unknown`, and settle exits 0.
- `test_terminal_identity_uncertain_on_two_rows`, `test_terminal_not_found`, `test_terminal_no_dispatch`, `test_terminal_retained_context_dispatch`.
- `test_terminal_reads_every_worker_list_page`, `test_check_ignores_a_terminal_line`, `test_terminal_tokens_match_settle_md`, `test_result_template_has_the_terminal_keys`, `test_never_a_worker_sentence_is_pinned`.

Changed tests:
- `test_settle_script_source_scan` (`:1433`): drop `worker-release` from the list, and assert it occurs exactly once, inside `cmd_terminal`.
- `NEVER_IN_A_SCRIPT` (`:4137`): split it, so that `worker-release` stays forbidden in `branch-landed.sh` and is allowed only in `settle.sh`.
- `test_the_only_writes_of_a_full_run_...` (`:4177`): keep the task-only assertion at `:4195`, and add a full run with `terminal` whose only Orca writes are one `task-update` and one `worker-release`.

**tests/commands/test_closeout_command.py**: `OPTION_ROWS` (`:14`), `:57` and `:60` change to four arguments; the file stays at most 100 lines (`:107`, 99 today); the plugin mirror (`:151`) is regenerated.

**tests/skills/test_worker_contract.py**:
- The O9 tuple (`:4585-4596`) gets the new key phrase "`/sc:closeout` releases the finished worker's terminal" and the clause "releases only a terminal that closeout kept, before a hand-back round".
- In `_PM_PHRASES` (`:5406`), `settlement_scope` loses "the coordinator releases the terminal of every worker Dispatch" wording and gains the mapping sentence and the `--keep-terminal` sentence.
- The six-code vocabulary test (`:6030`) is unchanged.

**Live checks** (recorded in the pull request, not in pytest):
- V-1: one throwaway release on a test Run, with the Task status read before and after.
- V-2: after a real `TERMINAL released`, `/sc:worktrees archive` and `retire --apply` on that worktree pass rule 5 (`scripts/worktree_cleanup.py:2137-2152`) without `.claude/scheduled_tasks.lock`.

## Risks and edge cases

- **The lock file may outlive the release.** If V-2 shows `.claude/scheduled_tasks.lock` stays after the release, REQ-1209005 is not met by this step. File a follow-up. Never whitelist the lock (#881).
- **D2 against the Not-done result duty.** The Not-done result duty (`WORKER-CONTRACT.md:459`) sends the hand-back instruction to the live agent in the same terminal. A coordinator release "before a hand-back round" removes that agent. The wording follows D2 as decided. The pull request must name the tension for the owner and must not resolve it on its own.
- **A forgotten `--keep-terminal`.** If the coordinator forgets the flag during an open round, closeout of a done rerun could release a terminal in use. Orca's `active` state gives `kept why=still_active`. That guard depends on Orca reporting the running agent as `active`, which is UNVERIFIED.
- **Unknown fields.** `dispatchId`, `terminalState` and `page.nextCursor` come from help text and the #771 contract, not a captured Run. A mismatch fails closed (`lookup_failed` or `not_found`), never to a release. Add a U-item to `refs/settle.md` section 8.
- **Reruns and double calls.** A rerun, or the coordinator's old settlement during rollout, meets `already_released` and reports `already_gone`.

## Out of scope

- `scripts/worktree_cleanup.py` and #881's ignored-path classification.
- Terminal accounting (`WORKER-CONTRACT.md:462`), releasing by title or handle, hand-back round logic.
- #869's paragraphs of `WORKER-CONTRACT.md`; `cmd_task` output and tokens.
