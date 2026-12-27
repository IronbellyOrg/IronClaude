dcfdea068d6327ae2a640cf8298e5c12024c5f61
Review one task for spec compliance.

Task brief: T1 of /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part09PlanSource-20261227-093700/TASK-WF-part09PlanSource-20261227-093700.md (section "## Task 1"; read it there). Criteria: T1.AC1 the full rule, with the words for a hand-added entry, is in the docstring, mcp-installation.md, upgrading.md and codegraph-integration.md, and installation.md states it or links to one of these; T1.AC2 none of the named places claims proof of authorship for codebase-memory-mcp, or for Serena once codegraph is ready; T1.AC3 the line counts of the two source files are unchanged and only docstring and comment lines differ; T1.AC4 tests/cli/test_install_retired_mcp.py passes unchanged, with ./artifacts/t1-tests.md as its evidence summary. Coordinator approval notes: do not claim only the description text changed in docs/developer-guide/codegraph-integration.md; a kept codebase-memory-mcp entry gets no removal command, so do not carry that claim or the Coder bundle example into the new wording.
Global constraints: the "## Constraints" section of the same plan file.
Start sha: dcfdea068d6327ae2a640cf8298e5c12024c5f61
Diff against the start snapshot: run is not available to you; the changed files are src/superclaude/cli/install_retired_mcp.py (module docstring, lines 1-10), src/superclaude/cli/main.py (the install help text near lines 61-63 and the comment at line 268), README.md (line 64), docs/user-guide/mcp-installation.md (the paragraph near line 66), docs/getting-started/installation.md (the cleanup-step bullet near line 725), docs/getting-started/upgrading.md (near lines 36-37 and step 3 near line 143) and docs/developer-guide/codegraph-integration.md (line 3, line 99 and the Tier R bullet near line 103). Compare each statement with _classify_cbm and _classify_serena in install_retired_mcp.py. Evidence files are in the plan folder's artifacts/.
Codegraph context: index_state=stale; checked_at=2026-12-27T10:00:13Z; worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1766; projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1766; call codegraph only when index_state: fresh, never to widen scope.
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
