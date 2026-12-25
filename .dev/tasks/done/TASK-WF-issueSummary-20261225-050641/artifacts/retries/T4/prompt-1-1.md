da012a37b617277a87efbfa273ec15d24ca9f5d3
Review one task for spec compliance.

Task brief: 
## Task 4: Record the asks test run and write the review-thread reply for the coordinator

Depends on: Task 3

Covers: REQ-1641003

Run the asks tests and write the text the coordinator posts on the original review thread, because a worker posts no comment itself. Write `./artifacts/t4-review-thread-reply.md`: the thread address `https://github.com/IronbellyOrg/IronClaude/pull/1624#discussion_r5023481874` taken from `./source.md`, two or three plain sentences that say what `mark_created` now does on a call after a failed folder sync, the names of the new tests (F1), and one line `Fix: pull request <number, filled in by the coordinator>`. Change no delivery file in this task. Posting the reply stays owed after this plan ends: the reply file ends with the line `Owed closeout: the coordinator posts this reply on the thread above`, the worker's final result repeats that line, and the worker does not post it (F3).

Acceptance criteria:
- `uv run pytest tests/asks -q` passes with the changes of Tasks 1 to 3 in the working tree; the full output is saved as `./artifacts/t4-asks.log` and its last line shows no failure and no error.
- `./artifacts/t4-review-thread-reply.md` exists, names the review thread address above and every new test name (F1), and holds the line for the pull request number so the review thread links the fix once the coordinator posts it, and it ends with the `Owed closeout:` line (F3).
- `git status --short` shows changes only in `src/superclaude/cli/asks/decision_store.py`, `tests/asks/test_decision_store.py` and under `.dev/`.

AC ids: T4.AC1 = bullet 1; T4.AC2 = bullet 2; T4.AC3 = bullet 3
Global constraints: 
- Only two delivery files change: `src/superclaude/cli/asks/decision_store.py` and `tests/asks/test_decision_store.py`. No other file under `src/superclaude/cli/asks/` is edited: issue 1685 (pull request 1761, open), issue 1758 and issue 1646 change that folder at the same time. None of the three was merged into `origin/integration` (commit 46dd933c7) when this plan was made on 2026-12-25.
- The shared atomic writer `write_atomic` in `src/superclaude/cli/engine/state.py` is not changed.
- The marker file keeps its path, its three keys (`v`, `ledger`, `created_at`) and its bytes: a call on an existing marker never rewrites it.
- The body of `_append_locked` is not changed: marker errors stay suppressed there, and the sync of the ledger's own file and folder still raises.
- A call of `mark_created` on a marker whose syncs all succeeded does no folder sync and writes nothing (no added cost on every append).
- The fault is confirmed by reading the code only; no crash experiment is part of this plan.
- `.dev/tasks/` is always staged.
Start sha: da012a37b617277a87efbfa273ec15d24ca9f5d3
Diff against the start snapshot: 
New file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-050641/artifacts/t4-asks.log (full contents):
........................................................................ [  4%]
........................................................................ [  8%]
........................................................................ [ 12%]
........................................................................ [ 17%]
........................................................................ [ 21%]
........................................................................ [ 25%]
........................................................................ [ 29%]
........................................................................ [ 34%]
........................................................................ [ 38%]
........................................................................ [ 42%]
........................................................................ [ 47%]
........................................................................ [ 51%]
........................................................................ [ 55%]
........................................................................ [ 59%]
........................................................................ [ 64%]
........................................................................ [ 68%]
........................................................................ [ 72%]
........................................................................ [ 76%]
........................................................................ [ 81%]
........................................................................ [ 85%]
........................................................................ [ 89%]
........................................................................ [ 94%]
........................................................................ [ 98%]
............................                                             [100%]
=============================== warnings summary ===============================
tests/ci_support/lanes.py:134
  /home/coder/workspaces/worktrees/IronClaude/issue-1641/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1641/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1641
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1684 passed, 1 warning in 51.05s
rc=0

New file .dev/tasks/to-do/TASK-WF-issueSummary-20261225-050641/artifacts/t4-review-thread-reply.md (full contents):
# Reply for the review thread

Thread: https://github.com/IronbellyOrg/IronClaude/pull/1624#discussion_r5023481874

`mark_created` now writes a small note beside the creation marker that lists every folder it still has to save to disk (the marker folder and the parent of each folder it had to make), and removes the note only after all of those saves succeeded. A later call that finds the note repeats every listed save, so a folder save that failed on the first call is retried instead of being skipped because the marker file already exists. A ledger append still succeeds while only the marker's folder saves fail, and the next append retries them.

New tests in `tests/asks/test_decision_store.py`:

- `test_a_failed_folder_sync_is_retried_by_the_next_mark`
- `test_an_unreadable_note_is_kept_until_a_later_mark_syncs_every_folder`
- `test_a_junk_note_never_fails_the_append`
- `test_a_marker_folder_sync_failure_never_fails_the_append_and_the_next_append_retries`

Fix: pull request <number, filled in by the coordinator>

Owed closeout: the coordinator posts this reply on the thread above


Codegraph context
index_state: fresh
checked_at: 2026-12-25T05:15:50Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1641
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1641
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff: none (this task changed no delivery file; it adds a test log and a reply text).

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
