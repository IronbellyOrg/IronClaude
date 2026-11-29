219b420f732a29f8d2069fffa88ab2ff328e12b2
Review one task for spec compliance.

Task brief: Task 4: Remove the assignee clause from the approver policy. Edit `src/superclaude/cli/issue_pipeline/stage_predicates.py` (source section 4). Change `_is_allowed_actor` (`:130-138`) to `_is_allowed_actor(account_id, approvers)` returning `account_id is not None and account_id in approvers`; drop the `login` and `assignees` parameters. Remove `assignees` from `_label_channel` (`:145-153`) and `_comment_channel` (`:192-199`) and update their calls at `:180` and `:208-209` to pass `latest.actor_id` and `comment.author_id`. Update the two calls in `evaluate` (`:272-275`). Keep `assignees` in `evaluate`'s own signature because `assignee_is_host_login` (`:300`, reported at `cli.py:371`) still reads it. Give `_is_allowed_actor` a docstring: allowed means the numeric account id is in the approvers file; an assignee, a login string or a host-login match is not enough. Add no new refusal reason.
Acceptance criteria:
T4.AC1: `_is_allowed_actor` has exactly the two parameters `account_id` and `approvers`, and `_label_channel`/`_comment_channel` take no `assignees`.
T4.AC2: The `stage-status` JSON keys and the reasons `actor-not-allowed` and `author-not-allowed` are unchanged.
T4.AC3: Callers still to be updated: tests in `tests/issue_pipeline/test_stage_predicates.py` that approve through the assignee (Task 6).
Global constraints: The owner answered "Yes to all" on 2026-11-29 (issue 698, comment 7248244633): release check inside `release()` plus seatbelt docs, approvers file only, subtract `approval_excluded_ids`, and "assigned at the time of approval" recorded as a later option only. Do not build the later option, a lock, a binding of session to issue, or the OS-level split. No edit to `launch-level-guard.sh` (either copy), the session record format, approval row keys, or the approvers file format. Nothing under `.claude/` is edited or staged. Run no commit, push or pull request step in this plan. No new refusal word on the `stage-status` side: the closed vocabulary in `tests/issue_pipeline/test_stage_status.py` stays as it is. Run tests with `uv run pytest <path>`.
Start sha: 219b420f732a29f8d2069fffa88ab2ff328e12b2
Diff against the start snapshot: The full diff is in the file /tmp/t4.diff (88 lines, one file: src/superclaude/cli/issue_pipeline/stage_predicates.py). Read it. The current source is in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-698. Codegraph context: index_state: fresh; checked_at: 2026-11-29T12:47:50Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-698; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-698; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: `evaluate` is called by `_stage_status` in src/superclaude/cli/issue_pipeline/cli.py (keyword `assignees` still passed, unchanged) and by tests in tests/issue_pipeline/test_stage_predicates.py and test_stage_status.py. A run of the tests/issue_pipeline/ directory after this change shows 18 failures, all in fixtures that approved through the assignee; they are updated by Tasks 6 and 7. Context only.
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
