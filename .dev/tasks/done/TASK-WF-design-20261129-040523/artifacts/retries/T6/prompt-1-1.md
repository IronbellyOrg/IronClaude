dd47ed33576d2a769c156447f3f155f94a0e86e9
Review one task for spec compliance.

Task brief: Task 6: Test the approver rule on both channels. Edit `tests/issue_pipeline/test_stage_predicates.py` (source section 7, group 2). Add: an unlisted assignee is refused on the label channel (`actor-not-allowed`) and the comment channel (`author-not-allowed`) with `approved` false; a listed approver passes both; a comment at an earlier time evaluated later with that login in `assignees` and `approvers` empty is not approved, while the same fixture with its id in `approvers` is approved (so the test cannot pass by refusing everything). Then audit the fixtures at `:108-109`, `:203-204`, `:298`, `:353-354`, `:461-473` and `:517-518`; which ones approve through the assignee has not been traced. Any that do pass `approvers=` with the approving id instead. `test_a_commenter_who_is_neither_assignee_nor_approver_is_ignored` (`:298`) stays.
Acceptance criteria:
T6.AC1: `uv run pytest tests/issue_pipeline/test_stage_predicates.py -v` passes, and every previously passing case still passes or is updated to approve through `approvers`.
T6.AC2: With the assignee clause restored in `_is_allowed_actor`, the new unlisted-assignee case fails (the test pins the removal).
Global constraints: The owner answered "Yes to all" on 2026-11-29 (issue 698, comment 7248244633): release check inside `release()` plus seatbelt docs, approvers file only, subtract `approval_excluded_ids`, and "assigned at the time of approval" recorded as a later option only. Do not build the later option, a lock, a binding of session to issue, or the OS-level split. No edit to `launch-level-guard.sh` (either copy), the session record format, approval row keys, or the approvers file format. Nothing under `.claude/` is edited or staged. Run no commit, push or pull request step in this plan. No new refusal word on the `stage-status` side: the closed vocabulary in `tests/issue_pipeline/test_stage_status.py` stays as it is. Run tests with `uv run pytest <path>`.
Start sha: dd47ed33576d2a769c156447f3f155f94a0e86e9
Diff against the start snapshot: The full diff is in the file /tmp/t6.diff (76 lines, one file: tests/issue_pipeline/test_stage_predicates.py). Read it. The current files are in the worktree /home/coder/workspaces/worktrees/IronClaude/issue-698. Evidence log of the test run for this file (pytest -v, 42 passed): /home/coder/workspaces/worktrees/IronClaude/issue-698/.dev/tasks/to-do/TASK-WF-design-20261129-040523/artifacts/t6-test.log (last line 42 passed). Before the change, 14 tests in this file failed because they approved through the assignee. Codegraph context: index_state: fresh; checked_at: 2026-11-29T12:47:50Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-698; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-698; call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: src/superclaude/cli/issue_pipeline/stage_predicates.py (changed by Task 4); tests/issue_pipeline/test_stage_status.py has its own failing cases, handled by Task 7; context only.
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
