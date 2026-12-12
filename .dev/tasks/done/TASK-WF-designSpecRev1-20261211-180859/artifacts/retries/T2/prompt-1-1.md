48d940726f36897a4c13ae5442168837bf3d7895
Review one task for spec compliance.

Task brief: ## Task 2: Add cmd_terminal with the gates, the release and the dispatcher entry

Depends on: Task 1

Covers: REQ-1209001, REQ-1209002

In the same `settle.sh`, add `cmd_terminal` after the helpers of Task 1 and wire it as in sections 4.1, 4.3 and 5 of `./source.md`. It takes `<PR>` (via `parse_pr`), `--dispatch ID`, `--handback-clear` and `--match M` (via `once`, `need_value` and `set_match`); refuses a `--dispatch` value that is empty or does not match `^[A-Za-z0-9_][A-Za-z0-9_.-]*$` with `SETTLE_FAIL usage` and exit 2; sets `T_ID` for the output; and then runs gates 1 to 13 in order: `--match differs` is `kept why=merge_differs`; no `--dispatch` is `not_applicable why=no_dispatch`; read standard input only now, then receipts (`kept why=receipt_invalid`), the final `ISSUE` line (`not_done`, `unclear`, `done_unproven`), the audit gates (`handback_pending`, `audit_escalated`, `audit_missing`), the task gates (`task_open`, and `dispatch_not_completed` for a `dispatch=` value other than `completed` and also for a `TASK` line with no `dispatch=` value, because only `completed` passes), no `--handback-clear` (`handback_unknown`), the fresh reads of gate 8 (`gh pr view ... --json mergedAt` as at lines 1192 to 1194, `gh issue view ... --json state,stateReason` as at line 405; `not_merged`, `issue_changed`, `lookup_failed`), and the `run-current` checks as at lines 1197 to 1201 (`no_orca`, `no_orca_run`), copied with a comment that they mirror `cmd_task`. Then the snapshot, `terminal_decide` and `terminal_gate_out`, a second snapshot and decision right before the release, one `orca orchestration worker-release --dispatch "$DISPATCH" --json` (exit 1 is `failed why=release_unknown`, any other non-zero exit is `failed why=release_failed`), a third snapshot as the readback (`released how=released`, `failed why=readback_failed`, or `failed why=release_failed` with `state=`).

Also edit the script header (usage block lines 14 to 18, the stdin contract at line 39, the Writes line at lines 40 and 41, Output and Exit at lines 30 to 38) without naming `worker-release` in it, change the section comment at line 1133 to say orca is called in `task` and `terminal`, and add `terminal` to the main usage string and the `case` dispatcher. The text of every `gh pr` or `gh api` line in `cmd_terminal` is final at the end of this task, because Task 12 lists each such line in the write-verb classification table by its exact text. Any comment that names a `gh` command carries `--repo`.

Acceptance criteria (ids added by the orchestrator in source order):
T2.AC1: A done closeout (final `ISSUE` `settled how=closed_now`, `TASK settled ... dispatch=completed`, `--dispatch` and `--handback-clear` given, merged pull request, one reclaimable row) prints exactly one line `TERMINAL released dispatch_id=<id> terminal=<handle> how=released state=released` and exits 0, with `worker-release` called once.
T2.AC2: A `not_done` (`ISSUE settled how=left_open`), an escalated issue item, a missing `--handback-clear`, an unmerged pull request and a pending hand-back each print `TERMINAL kept ... why=<token>` and make no `worker-release` call; the terminal is kept and the line says why.
T2.AC3: A row already `released` prints `TERMINAL already_gone ... how=already_released` and makes no `worker-release` call.
T2.AC4: A `TASK` line with no `dispatch=` value prints `TERMINAL kept ... why=dispatch_not_completed` and makes no `worker-release` call.
T2.AC5: `bash -n` passes, `grep -c worker-release` over the script counts the verb once inside `cmd_terminal`, and `settle.sh terminal` with a bad `--dispatch` value (`--run`, empty) prints `SETTLE_FAIL usage` and exits 2.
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
Start sha: 48d940726f36897a4c13ae5442168837bf3d7895
Diff against the start snapshot: the unified diff is saved at /tmp/impl1209/T2-diff-1-1.patch (Read it in full; untracked files appear as new-file diffs)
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
