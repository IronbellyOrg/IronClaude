c4ad82f846e70655c1d6c0094cae79897d20b47a
Review one task for spec compliance.

Task brief: T1, in .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/TASK-WF-issueSummary-20261227-080434.md: ## Task 1:Declare the optional scanner dependency

Add an optional extra `secret-scan = ["kingfisher-secret-scanner==1.7.5"]` to `[project.optional-dependencies]` in `pyproject.toml`. Do not add it to the required dependencies or to the `dev` or `test` extras. `uv.lock` is ignored by git, so it is refreshed locally and not committed.

Covers: REQ-1854008

Acceptance criteria:
- The owner's approval of this exact package and version is quoted, with date and channel, in `./artifacts/t1-approval.md`, written before the edit.
- `pyproject.toml` changes only by the new extra, and `uv pip install -e ".[dev,secret-scan]"` succeeds in this worktree's own environment.
- No installer file changes, and nothing is installed through `superclaude install`.
AC ids T1.AC1 to T1.AC3 are the acceptance criteria in order.
Global constraints: ## Constraints
- Nothing is added or installed until the owner approves the exact package: `kingfisher-secret-scanner` 1.7.5 (PyPI, Apache-2.0, Python 3.10 or later). Without that approval the run stops before Task 1.
- Never run the Kingfisher program, validate or revoke a found credential, make a scanner network call, or import or run reviewed code. The scan command may launch `git` and nothing else.
- No detected value is printed, logged, saved, or written into a task or evidence file. Values are held in memory only. Fake values in tests are built at run time from parts, as `tests/review/test_review_handoff_safety.py` does.
- `src/superclaude/agents/auggie-reviewer.md` is not changed (its body is locked by `tests/agents/test_agent_frontmatter_policy.py`).
- `.pre-commit-config.yaml` and `.secrets.baseline` are not changed.
- No installer change and no `superclaude install`. Generated `.claude/` copies are never staged.
- Exceptions to the source's allowed files: `src/superclaude/cli/secret_scan.py` and `src/superclaude/cli/main.py` (a skill script would not receive the package's dependencies).
Start sha: c4ad82f846e70655c1d6c0094cae79897d20b47a
Diff against the start snapshot: .dev/tasks/to-do/TASK-WF-issueSummary-20261227-080434/artifacts/final-diff-T1.diff (from the start sha to the current files, new files in full); files: pyproject.toml. Checkout: /home/coder/workspaces/worktrees/IronClaude/issue-1854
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
