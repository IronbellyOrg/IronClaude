83d4421aa8678cb2848423df181efdeb104c292d
Review one task for spec compliance.

Task brief: ## Task 2: Add patched-runner regression tests for the blocked exit and the propagation guard. The task text and its acceptance criteria are lines 43-54 of /home/coder/workspaces/worktrees/IronClaude/issue-564/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-020203/TASK-WF-remediationSourc-20261222-020203.md (read them). AC ids in order: T2.AC1 (both parametrized exceptions: exit_code == 2, result.exception not an instance of the raised class, first stderr/output line starts with `reflect: blocked (runner-error)` and contains the variable names or the pool counts), T2.AC2 (sidecar loads with verdict blocked, reason runner-error, non-empty error_detail containing the variable names, and .reflect-exitcode reads 2), T2.AC3 (negative control: the RuntimeError subclass still gives a non-zero exit with isinstance(result.exception, that subclass), and the sidecar still reads blocked / runner-error), T2.AC4 (no new test imports a credential, sets a real proxy variable, or reaches the network; `uv run pytest tests/cli/reflect/test_cli_smoke.py -q` passes, including the existing crash test). Context: the implementer changed the fake error slot spelling to the real `T2Model01..9` and asserts per case strings; the model-pool case asserts the pool counts and `T2Model0N` instead of the variable names; that is deliberate (plan review finding F5, a note).
Global constraints: plan lines 17-23 (read them): exit code from `Verdict.BLOCKED.exit_code`; only the two expected classes are mapped; output and tests name environment variables only, never a credential value; no test makes a model call or needs credentials; the change is limited to commands.py, test_cli_smoke.py and the two test guides; no `run` option added or removed.
Start sha: 83d4421aa8678cb2848423df181efdeb104c292d
Diff against the start snapshot: the unified diff of tests/cli/reflect/test_cli_smoke.py against the start snapshot is saved at /home/coder/workspaces/worktrees/IronClaude/issue-564/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-020203/artifacts/T2.diff (read it). The only file changed by this task is tests/cli/reflect/test_cli_smoke.py; the pre-existing production change of Task 1 is in src/superclaude/cli/reflect/commands.py lines 469-483 (context, not part of this diff). Evidence log for the AC that name a command result: /home/coder/workspaces/worktrees/IronClaude/issue-564/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-020203/artifacts/T2-checks.log (fixed code: 15 passed; pre-change commands.py: the two new parametrized tests fail with exit code 1; lint and format pass).
Codegraph context: index_state: fresh; checked_at: 2026-12-22T02:14:00Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-564; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-564. Call codegraph only when index_state: fresh, never to widen scope. Q2b: the diff adds only test functions and two imports; no production symbol changed, so there are no dependents to list.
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
