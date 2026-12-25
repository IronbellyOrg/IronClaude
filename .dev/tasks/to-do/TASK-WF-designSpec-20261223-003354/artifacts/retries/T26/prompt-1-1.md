4840391ac1871074d1b826282286979d3d660622
Review one task for spec compliance.

Task brief: Task 26 "Rewrite the command file and its pinned test" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 26:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T26.AC1 (`uv run pytest tests/commands/test_handoff_command.py tests/skills/test_worker_contract.py tests/cli/test_coordinator_standing_interface_doc.py tests/recommend/test_routing_refresh.py -v` passes; the other five tests of `test_handoff_command.py` pass unchanged, including `test_no_source_tree_path_is_named`, the six-phrase test and the at-most-three-lines Prompt test), T26.AC2 (`git diff --stat` shows no change to `src/superclaude/core/WORKER-CONTRACT.md` or the three other test files named above), T26.AC3 (`make verify-sync` passes and nothing under `.claude/` is staged), T26.AC4 (start state: none, launch path unchanged: src/superclaude/commands/handoff.md:17). The task body is part of the task: its exact text requirements for the frontmatter, the usage line and sentences, the three Prompt lines, the Activation section and the Boundaries. The gate files are /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/owner-od1-od2.md and owner-od3.md. The parent observed: the four test files 1802 passed, `make sync-dev` and `make verify-sync` exit 0, ruff clean. Also check the command against the repository rule on installed paths in /home/coder/workspaces/worktrees/IronClaude/issue-1402/CLAUDE.md.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 4840391ac1871074d1b826282286979d3d660622
Diff against the start snapshot: /tmp/review-issue1402/T26-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402 (src/superclaude/commands/handoff.md, tests/commands/test_handoff_command.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/` and `tests/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
