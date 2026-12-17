51d9ed2021c99d0a600d1ce504452fbd76ec868f
Review one task for spec compliance.

Task brief: Task 1 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-881/.dev/tasks/to-do/TASK-WF-regenerateSource-20261203-133034/TASK-WF-regenerateSource-20261203-133034.md : the section "## Task 1: Save ignored .superclaude files and stop counting the uv cache and .superclaude/.gitignore as local state", its body and its five "Acceptance criteria:" bullets, numbered T1.AC1 to T1.AC5 in source order (T1.AC1 classify_status filing; T1.AC2 _rule5; T1.AC3 archive_worktree saves ignored .superclaude files, skips node_modules and .venv under .superclaude, remove_worktree clears only after the verified save; T1.AC4 existing callers still pass; T1.AC5 each new test fails when its rule is removed). Read that section of the plan file yourself.
Global constraints: the plan's "## Constraints" section in the same file (read it), including: no em dash or en dash in any new or edited file; every new rule gets a test that fails when the rule is removed; tests use fixtures that exist.
Start sha: 51d9ed2021c99d0a600d1ce504452fbd76ec868f
Diff against the start snapshot: the file /tmp/claude-1000/impl881/T1-diff.txt (the output of `git diff 51d9ed2021c99d0a600d1ce504452fbd76ec868f -- scripts/worktree_cleanup.py tests/worktree_cleanup/test_facts.py tests/worktree_cleanup/test_rules.py tests/worktree_cleanup/test_archive.py tests/worktree_cleanup/test_removal.py`; the task touched exactly these five files, no untracked product file). Codegraph context: index_state: stale, checked_at: 2026-12-03T13:42:00Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-881, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-881. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the symbols classify_status, BUILD_OUTPUT_PATHS and LocalState are used only in scripts/worktree_cleanup.py and tests/worktree_cleanup/test_rules.py, test_archive.py and test_facts.py, all in the touched set or its test files; no dependent outside them.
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
