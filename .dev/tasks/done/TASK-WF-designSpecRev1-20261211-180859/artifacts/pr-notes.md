# Pull request notes for issue 1209: closeout releases the finished worker's terminal

Source: sections 10 and 11 of `./source.md` (the design of issue 1209). Written for the pull request step (`/sc:pr-submit`). The owner's "Decided for this work" block is copied into the pull request body by that step, not here.

## 1. What the pull request can claim

- The pull request body says `Refs #1209`, not `Fixes #1209`.
- REQ-1209001 (closeout closes the terminal and reports it) is shown by tests with a fake Orca. It is not yet shown on a real Run.
- REQ-1209005 (the archive and retire steps of `scripts/worktree_cleanup.py` run on that worktree without the lock-file refusal) is checked live by V-2 below. It is not yet shown on a real Run either. This work does not change `scripts/worktree_cleanup.py`, and `.claude/scheduled_tasks.lock` is never whitelisted or deleted.
- The pull request step puts this statement in the pull request body: the archive and retire criterion and the live release are not yet shown on a real Run.
- The agent that built this was not bound to an Orca Run (the real `run-current` answered `run: null`), so it could not run V-1 or V-2. The pull request ships the default order of the design (issue, task, audit, terminal, check, result) and says the flip question below is open.

## 2. Live checks for the coordinator or the owner

### V-1, before the shape-dependent code is trusted

The read-only part is done: the field names and value sets were read from a real `worker-list` answer (facts F1 to F10 of the design, now in section 8 of `refs/settle.md`). Four steps remain, in a coordinator session that holds a Run:

1. Run `orca orchestration run-current --json`. Record the fields of `.result.run`, above all the field that holds the Run id.
2. Run `orca orchestration worker-list --json`. Confirm `.result.scope.source` is `bound` and that the rows are only that Run's.
3. On one disposable settled test Dispatch (`dispatchStatus` `completed`, `terminalState` `reclaimable`, `projection.nextAction.kind` `release`):
   - Record the Task status and the Dispatch status.
   - Run `orca orchestration worker-release --dispatch <id> --json` and record the exit code.
   - Read the list again and record whether `terminalState` is `released`, whether the row stays in the list, the Task status and the Dispatch status.
4. On one real worker, before its closeout, record the `dispatch=` value of the `TASK` line that closeout prints. If it is `completed` before closeout's own write, gate 6 passes on the first run. If it becomes `completed` only through closeout's own write, every first run keeps the terminal with `dispatch_not_completed`, and the owner decides (OI-8 below).

### V-2, the acceptance check

Run one end-to-end done closeout on a test Run: `/sc:closeout <PR> --dispatch <id> --handback-clear`. Record:

- The archive refusal on `.claude/scheduled_tasks.lock` before the closeout (`/sc:worktrees archive <worktree>`).
- The line `TERMINAL released dispatch_id=<id> terminal=<handle> how=released state=released` from the result block.
- Whether the agent process and the lock file are gone afterwards.
- The results of `/sc:worktrees archive <worktree>` and `/sc:worktrees retire <worktree> --apply`, with archive rule 5 (`scripts/worktree_cleanup.py:2137-2158`) and archive rule 6 (`scripts/worktree_cleanup.py:2161-2172`) reported separately.

Acceptance is never faked: the lock file is not deleted by hand and is not whitelisted to make the archive pass. If the lock survives the release, that is an owner question (OI-7 of the requirements), not something to work around.

## 3. Questions for the owner (none blocks the build; the recommendation comes first)

### OI-1. Which decision changes: D2 or the Not-done result duty?

Context: the owner's decision D2 has the coordinator release a kept terminal before a hand-back round. The Not-done result duty (`WORKER-CONTRACT.md` line 459) sends the hand-back instruction to the agent that is still in that terminal, and starts no worker. Releasing first removes the agent the instruction goes to. This pull request edits neither D2's wording nor line 459 and adds the acceptance requirement of section 4.

- Answer A (recommended): keep the terminal until the hand-back instruction is sent and the round's result is read, then release it. This edits line 459 and D2's wording together, in a separate pull request.
- Answer B: release first, as D2 says. The hand-back instruction then cannot go to the released terminal, so line 459 must change to start a new worker for it; this is a bigger change and a separate pull request.
- Answer C: leave both as they are. The contradiction stays in the contract, and a coordinator that follows D2 loses the agent its own hand-back instruction needs.

### OI-2. Should the coordinator also release terminals that closeout could not reach?

Context: a person-run closeout has no `--dispatch`; an issue can have other Dispatches; a rerun cannot always rebuild the done proof; `handback_unknown` can stand with nothing open.

- Answer yes (recommended): the coordinator releases those terminals too, under the same three conditions (done issue, merged pull request, no hand-back pending). Otherwise nobody releases them. This is a later change to the coordinator duty.
- Answer no: those terminals stay until the person releases them by hand, and closeout's `kept` result stays the last word.

### OI-3. Which done rule stands for the coordinator's own release?

Context: closeout needs a done proof (`closed_now`, or `already_closed` with a posted or existing note, or `already_closed` with an `AUDIT clear` line; never a bare closed issue and never `NOT_PLANNED`). The contract's pinned sentence accepts any `already_closed`.

- Answer closeout's rule (recommended): the contract sentence follows closeout, in a later pull request.
- Answer the contract's rule: closeout accepts any `already_closed`, the token `done_unproven` goes away, and a bare closed issue (closed before closeout by anyone, for any reason) can lose its terminal.

### OI-8. What if `dispatch=` becomes `completed` only through closeout's own write? (asked only if V-1 step 4 shows it)

Context: the `TASK` line carries the Dispatch status read before closeout's own write. If that status reads `dispatched` until closeout writes the task, every first run keeps the terminal with `dispatch_not_completed`.

- Answer split the order (recommended): closeout reads the task first, releases, then writes the final task status. This is a second pass in the step order and a new plan.
- Answer accept it: the first closeout always keeps the terminal and a rerun releases it.
- Answer let the coordinator release those terminals: this needs the OI-2 answer yes.

### OI-10. Follow-up issue (out of scope here): a Run past 100 rows

`cmd_task` reads one unpaged page of `worker-list`, so on a Run with more than 100 rows it can miss the worker's row. The terminal step then keeps the terminal with `task_open`, which is safe but silent. A follow-up issue should make `cmd_task` read every page the way the terminal step does. This pull request does not change `cmd_task`.

## 4. The no-send acceptance requirement

Whatever resolves OI-1 must pass this check: no instruction is ever sent to a terminal that was released. In this pull request nothing in the edited Terminal settlement paragraph tells the coordinator to send anything to a released terminal, and the Not-done result duty (line 459) is unchanged. The change that resolves OI-1 must keep that true or change line 459 in the same pull request.

## 5. Before the final push

Re-check the neighbouring work #869 (other paragraphs of `WORKER-CONTRACT.md`) and #881 (what counts as ignored local state; it must not whitelist `.claude/scheduled_tasks.lock`) with `git fetch origin` and `git log HEAD..origin/integration`, rebase onto `origin/integration` when it moved, and re-run the three test files:

```
uv run pytest tests/commands/test_closeout_command.py tests/skills/test_closeout_protocol.py tests/skills/test_worker_contract.py -q
```

#1088 and #1053 are already in the base.

## 6. What a reviewer should know

- Where the build departed from the design text: (1) the contract text writes "its settle.sh terminal step" without code quotes, because a contract test reads a quoted script name with an argument as a repository setup step that needs a gate phrase; (2) the mapping sentence says "until the owner decides whether the coordinator also releases terminals that closeout could not reach" in place of the design's label OI-2, which the installed contract cannot define; (3) four more lines of `docs/designs/sc-closeout.md` (usage, the `--dispatch` row, the flag sentence and the STOP rule) changed, because they describe the command (finding M-6 of the plan review).
- The plan review's Medium findings were met in the build: Task 10 runs after Task 7 (M-3); the one new `gh pr view` line is classified in `WRITE_VERB_CLASSIFICATION` and the Markdown files add no `gh pr` or `gh api` line (M-4); each edit group was followed by a test run (M-5); the design document lines were corrected (M-6).
- Two minor notes are kept in the ledger notes files of the package: the fake Orca cursor mapping (fixed in Task 9) and the route test that compares option names, not the two routes' output end to end.
- The smaller option, not taken: pass two flags the way `task` does (`--issue-done`, `--handback-clear`) and skip the stdin receipts, the audit gates and the done-proof parsing, about eight tokens. It was not taken because the action is irreversible and receipts on standard input cannot be forged by a flag value; the owner can still choose it, at the cost of trusting the caller's flags.
- Test and check results at the end of the build: the three test files pass (1720 tests), `make verify-sync` and `make lint` pass, and the pinned `ruff@0.15.20` format check and the pinned `shellcheck` pass.
