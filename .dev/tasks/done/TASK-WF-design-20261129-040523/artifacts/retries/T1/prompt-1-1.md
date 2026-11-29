6faf231e82264ed9a7c8a6c3f1fe471bd6635f69
Review one task for spec compliance.

Task brief: Task 1: Add the approval check to `release()`. Edit `src/superclaude/cli/issue_pipeline/release.py` (source section 3). Change the signature to `release(session_id, store=None, *, approvals_dir, issue, plan_hash)`; the three new arguments are required and keyword-only. Import `approval_record` and use `stage_predicates.STAGE` for the stage, not a second literal. After the existing checks (id shape, sessions directory, session record, worktree level) and before the `O_EXCL` open, add a private helper `_require_approval(approvals_dir, issue, plan_hash)`: refuse an approvals directory for which `_real_dir` is false with `approval-invalid`; call `approval_record.record_show(...)`; map `ApprovalError("no-row")` to `no-approval`, `bad-issue`, `bad-stage` and `bad-hash` to `bad-approval-key`, every other `ApprovalError` to `approval-invalid`; refuse a row whose `state` is `revoked` with `approval-revoked`. States `recorded`, `instructed` and `acked` pass. The check runs before `FileExistsError` is handled, so a revoked row refuses even when the `.ok` file exists, and that file is never deleted. Add to the module docstring and the `release()` docstring the sampling contract: authorization is sampled when the row is read, a revoke overlapping the release can lose, a revoke after release does not retract it. Keep the module rule that no file or user text is printed.
Acceptance criteria:
T1.AC1: `release.release(SID, store, approvals_dir=d, issue=12, plan_hash=h)` returns `released` for a `recorded`, `instructed` and `acked` row and `already-released` on a second call with a live row.
T1.AC2: A missing row raises `ReleaseError("no-approval")`, a malformed row or bad directory raises `approval-invalid`, a revoked row raises `approval-revoked` (also when `<id>.ok` already exists, and the file is still there), a malformed issue or hash raises `bad-approval-key`; no refusal creates an `.ok` file.
T1.AC3: Callers still to be updated by later tasks: `release_worker_command` (`src/superclaude/cli/issue_pipeline/cli.py:209-212`), the six tests in `tests/issue_pipeline/test_release.py` and the chain test at `tests/hooks/test_launch_level_guard_worker.py:254`.
Global constraints: The owner answered "Yes to all" on 2026-11-29 (issue 698, comment 7248244633): release check inside `release()` plus seatbelt docs, approvers file only, subtract `approval_excluded_ids`, and "assigned at the time of approval" recorded as a later option only. Do not build the later option, a lock, a binding of session to issue, or the OS-level split. No edit to `launch-level-guard.sh` (either copy), the session record format, approval row keys, or the approvers file format. Nothing under `.claude/` is edited or staged. Run no commit, push or pull request step in this plan. No new refusal word on the `stage-status` side: the closed vocabulary in `tests/issue_pipeline/test_stage_status.py` stays as it is. Run tests with `uv run pytest <path>`.
Start sha: 6faf231e82264ed9a7c8a6c3f1fe471bd6635f69
Diff against the start snapshot: The full diff is in the file /tmp/t1.diff (85 lines, one file: src/superclaude/cli/issue_pipeline/release.py). Read it. The current source is in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-698. Codegraph context: index_state: fresh; checked_at: 2026-11-29T12:47:50Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-698; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-698; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: release_worker_command (src/superclaude/cli/issue_pipeline/cli.py:209-212), six tests in tests/issue_pipeline/test_release.py, tests/hooks/test_launch_level_guard_worker.py:254 (all still use the old signature and are updated by Tasks 2, 3, 8; context only).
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
