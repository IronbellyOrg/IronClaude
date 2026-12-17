8a329537de3a2fbb0f6bd56cf9213ee99590d145
Review one task for spec compliance.

Task brief: ## Task 1: Add the helper functions of the terminal step to settle.sh

Covers: REQ-1209001, REQ-1209002

In `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, after `cmd_task` (which ends near line 1250) and before the `main` section, add a section comment and these helpers, as sketched in section 5 of `./source.md`: the globals `T_ID`, `T_HANDLE`, `T_STATE`; `term_out <status> <how=...|why=...>` (prints `TERMINAL <status> dispatch_id=<ID|none> terminal=<HANDLE|none> <token> [state=<terminalState>]`, exit 1 only for `failed`, else 0); `safe` (the filter of `DISPATCH_STATE` at line 1210); `kv` (reads a `key=value` word from a line); `terminal_done_proof` (section 4.4: `settled` with `closed_now`, or `already_final` with `already_closed` and `note=posted` or `note=already_there`, or `already_closed` with a matching `AUDIT clear how=done`, never with `reason=NOT_PLANNED`); `terminal_snapshot` (section 4.5 step 2: pages of `orca orchestration worker-list --json`, then `--json --cursor <page.nextCursor>` while `page.hasMore`, at most 10 pages, every page `ok` true and `scope.source` `bound`, the same `page.total` on every page, a cursor matching `^[A-Za-z0-9_=][A-Za-z0-9_=-]*$` and seen once, rows collected equal to `page.total`, rows saved as one JSON array in `$WORK/rows.json`); `terminal_decide` (the row of gates 10 and 11: exactly one row for `$DISPATCH`, non-empty `agentTerminalHandle`, `terminalState` `released` gives `already_gone`, another row on the same handle with a `terminalState` other than `released` gives `shared_handle`, `reclaimable` with `projection.nextAction.kind` `release` gives `go`, anything else `not_releasable`, zero or several rows or an empty handle `identity_uncertain`); and `terminal_gate_out` (prints `already_gone how=already_released` or `kept why=<decision>` and exits for every decision except `go`).

Do not call these helpers yet and do not call `worker-release` here; Task 2 wires them.

Acceptance criteria (ids added by the orchestrator in source order):
T1.AC1: `bash -n src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` passes and the existing tests in `tests/skills/test_closeout_protocol.py` still pass, because no existing step changes.
T1.AC2: Reading the file shows each helper above with the behaviour named, the snapshot reading only `.result.workers[]`, `.result.page.total`, `.result.page.hasMore`, `.result.page.nextCursor` and `.result.scope.source`, and no `--run`, `--limit`, `--include-remote` or `--retry-request` flag anywhere.
T1.AC3: `grep -c worker-release` over the script still prints 0 after this task, because the release call belongs to Task 2.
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
Start sha: 8a329537de3a2fbb0f6bd56cf9213ee99590d145
Diff against the start snapshot: the unified diff is saved at /tmp/impl1209/T1-diff-1-1.patch (Read it in full; untracked files appear as new-file diffs)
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
