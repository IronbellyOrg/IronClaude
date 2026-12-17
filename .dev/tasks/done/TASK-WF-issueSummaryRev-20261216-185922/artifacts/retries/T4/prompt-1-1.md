c5bbec11218d58ea92589919c175f3c63c525e94
Review one task for spec compliance.

Task brief: Task 4 of the plan /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/TASK-WF-issueSummaryRev-20261216-185922.md (the section "## Task 4: Prove the lineage check compares with the remote branch when the local branch is stale"; read that section in the file, it is the task text, including how the test must be built). AC ids: T4.AC1 = "The test passes on the real script. On a private copy where the comparison target in `cmd_lineage` is changed from `refs/remotes/origin/{branch}` to the bare `{branch}`, it fails with the word `FAILED` instead of `PASSED`. Mutation and outputs are in `./artifacts/t4-proof.log`." T4.AC2 = "The test reads only the script, the fixtures file and repositories it builds in its own temporary folder; `uv run pytest tests/skills/test_post_release_resolve.py -q` passes and `uv run ruff check tests/skills/test_post_release_resolve.py` passes." `./artifacts/` means /home/coder/workspaces/worktrees/IronClaude/fix-ledger-gaps/.dev/tasks/to-do/TASK-WF-issueSummaryRev-20261216-185922/artifacts/ (files t4-proof.log and t4-extras.log).
Global constraints: Plan "## Constraints" section of the plan file named above (read it). In short: owner-gated work is not done; `CLAUDE.md` and `tests/core/test_project_claude_md_absolute_rules.py` stay out of the diff; new tests read only tracked files; no line cap or size check is added; the proof method uses a private `mktemp -d` copy, deletes nothing with `rm`, never edits the real tracked source for a proof; the work makes no commit, push or merge. Task 4 also says no production code changes.
Start sha: c5bbec11218d58ea92589919c175f3c63c525e94
Diff against the start snapshot: Output of `git diff c5bbec11218d58ea92589919c175f3c63c525e94 -- tests/skills/test_post_release_resolve.py` (read it yourself with that command; it adds `import subprocess`, the fixture name `env` to the import list and one test). No source or doc file is touched. Untracked package files under .dev/tasks/ are the ledger and artifacts.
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
