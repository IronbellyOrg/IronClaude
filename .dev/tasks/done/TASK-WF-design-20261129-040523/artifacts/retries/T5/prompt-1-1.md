d22356c2f8ee723041170ce8d852c8e1365eddf3
Review one task for spec compliance.

Task brief: Task 5: Subtract the excluded ids in `_load_stage_inputs`. Edit `_load_stage_inputs` in `src/superclaude/cli/issue_pipeline/cli.py` (lines 266-276; source section 5). Return `cycle.validate_approvers(config.approvers_file) - config.approval_excluded_ids` as the approvers set, so the pipeline and the watcher (`src/superclaude/cli/issue_watch/cycle.py:950`, `:1083`) use the same approver set. An empty result approves no one and `stage-status` reports `actor-not-allowed`; do not add a refusal. Update the docstring to say the excluded ids are removed.
Acceptance criteria:
T5.AC1: With an approvers file holding ids 111 and 222 and `approval_excluded_ids` holding 222, `_load_stage_inputs` returns an approver set equal to `frozenset({111})`.
T5.AC2: The caller `stage_status_command` (`cli.py:450`) needs no change, and the returned tuple keeps its shape `(label, approvers, repo)`.
Global constraints: The owner answered "Yes to all" on 2026-11-29 (issue 698, comment 7248244633): release check inside `release()` plus seatbelt docs, approvers file only, subtract `approval_excluded_ids`, and "assigned at the time of approval" recorded as a later option only. Do not build the later option, a lock, a binding of session to issue, or the OS-level split. No edit to `launch-level-guard.sh` (either copy), the session record format, approval row keys, or the approvers file format. Nothing under `.claude/` is edited or staged. Run no commit, push or pull request step in this plan. No new refusal word on the `stage-status` side: the closed vocabulary in `tests/issue_pipeline/test_stage_status.py` stays as it is. Run tests with `uv run pytest <path>`.
Start sha: d22356c2f8ee723041170ce8d852c8e1365eddf3
Diff against the start snapshot: The full diff is in the file /tmp/t5.diff (one file: src/superclaude/cli/issue_pipeline/cli.py, one hunk in `_load_stage_inputs`). Read it. The current source is in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-698. Codegraph context: index_state: fresh; checked_at: 2026-11-29T12:47:50Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-698; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-698; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: `stage_status_command` in src/superclaude/cli/issue_pipeline/cli.py is the only caller of `_load_stage_inputs`; the tests in tests/issue_pipeline/test_stage_status.py replace it with a lambda (the real function is tested by Task 7); context only.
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
