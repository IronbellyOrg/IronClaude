725b0461c804efe021bd39f49784ffb1fdad86d9
Review one task for spec compliance.

Task brief: ## Task 8: Make the three test edits the new code forces, extend the fake Orca and add the terminal tests for gates 0 to 9

Depends on: Task 2, Task 3

Covers: REQ-1209002, REQ-1209004

In `tests/skills/test_closeout_protocol.py`, first make the three edits that Tasks 2 and 3 force, as in section 9.1 of `./source.md` corrected by its section 13: `test_settle_script_source_scan` (line 1433) drops `worker-release` from its list (line 1438) and asserts the verb occurs once, inside `cmd_terminal`; `NEVER_IN_A_SCRIPT` (lines 4137 to 4151, applied at 4154 to 4165) is split so `worker-release` stays banned in `branch-landed.sh` and is allowed only in `settle.sh`, while `worker-stop`, `worker-abandon`, `worker-start`, send and terminal close stay banned everywhere; the template test (line 3919) gains the five `terminal` keys. Then extend the fake Orca (lines 331 to 382, `worker-list` at 368 and 369): `worker-list` returns the verified shape (`result.workers[]` rows with `dispatchId`, `taskId`, `dispatchStatus`, `agentTerminalHandle`, `terminalState`, `projection.nextAction.kind`; `result.page{limit,total,hasMore,nextCursor}`; `result.scope.source` default `bound`), honours `--cursor` through a `pages` key and can return a different snapshot on each read; `worker-release --dispatch <id> --json` moves the row from `reclaimable` to `released`, answers `already_released` on a repeat and honours `rules` for exit codes and a no-op. The rows must keep the row object before its nested `projection` so `cmd_task`'s `first` lookup (settle.sh line 1208) still finds the row. Then add tests, in gate order, for gates 0 to 9 of the gate table: usage refusals, `merge_differs` and `no_dispatch` with no `gh` or `orca` call, receipt failures, the done proofs (`closed_now`, `already_closed` with each note, `already_closed` with a matching `AUDIT clear`), `done_unproven` and `NOT_PLANNED`, `not_done` and `unclear`, `handback_pending`, `audit_escalated`, `audit_missing`, `task_open` and `dispatch_not_completed` (for `dispatch=dispatched`, for `dispatch=failed` and for a `TASK` line with no `dispatch=` value), `handback_unknown`, `not_merged`, `issue_changed`, `lookup_failed` from gh, `no_orca` and `no_orca_run`, plus the paired cases (`merge_differs` without a Dispatch, `left_open` with a failed Task is `not_done`).

Acceptance criteria (ids added by the orchestrator in source order):
T8.AC1: The existing `task` tests still pass with the extended fake, and `uv run pytest tests/skills/test_closeout_protocol.py -q` passes.
T8.AC2: Each keep token printed by gates 1 to 9 has at least one test that asserts the exact `TERMINAL kept ... why=<token>` line, and the tests for the not-done, hand-back-pending and unmerged cases assert that no `worker-release` call was recorded.
T8.AC3: A test shows the done-and-merged case reaches the Orca gates only with `--dispatch` and `--handback-clear` given.
T8.AC4: A test shows a `TASK` line with no `dispatch=` value is kept with `why=dispatch_not_completed`.
Global constraints: 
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
Start sha: 725b0461c804efe021bd39f49784ffb1fdad86d9
Diff against the start snapshot: the unified diff is saved at /tmp/impl1209/T8-diff-1-1.patch (Read it in full; untracked files appear as new-file diffs)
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
