25974cfb4107433feff21b9cf2ba7c646148ea02
Review one task for spec compliance.

Task brief: Task 6: Run the final gate. Depends on Task 5. Run lint and the whole sweep test folder once all other tasks are done.
Acceptance criteria:
- T6.AC1: `make lint` passes.
- T6.AC2: `uv run pytest tests/sweep -v` passes.
Global constraints: Change only the files named in the tasks: `src/superclaude/cli/sweep/commands.py`, the sweep tests named in the plan, and `docs/developer-guide/sweep-engine.md`. Add no git argument: `probes.ALLOWED_GIT` and its pinned tests stay unchanged. Leave the four committed reports under `.dev/sweeps/` in place; do not move, delete or untrack them.
Start sha: 25974cfb4107433feff21b9cf2ba7c646148ea02
Diff against the start snapshot: no file change is expected for this task (it is a run-only gate). Evidence logs written by the orchestrator in this package, which you may read: /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233328/artifacts/t6-lint.log (the output of `make lint`) and /home/coder/workspaces/worktrees/IronClaude/issue-1278/.dev/tasks/to-do/TASK-WF-remediationSourc-20261220-233328/artifacts/t6-sweep.log (the output of `uv run pytest tests/sweep -v`). Check the outcome lines of both yourself; also check with `git status --porcelain` that the working tree holds no stray file beyond the sweep files of Tasks 1 to 5 (src/superclaude/cli/sweep/commands.py, tests/sweep/test_quiet_publication.py, tests/sweep/test_trim_tracked.py, tests/sweep/test_trim_tracked_real_git.py, docs/developer-guide/sweep-engine.md) and the untracked .dev/ folders, and that the four tracked reports under .dev/sweeps/ are still present on disk.
Codegraph context: index_state: fresh, checked_at: 2026-12-20T23:40:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1278, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1278. Call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff: none.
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
