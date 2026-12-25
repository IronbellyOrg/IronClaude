083fed9da87f5aac95025c594da2a5375d144769
Review one task for spec compliance.

Task brief: Task 36 "Update the user guide for the new command" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 36:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T36.AC1 (a search of docs/ for `temporary v0` next to handoff finds no hit and every link to the old anchor is updated; recorded in ./artifacts/t36-docs.md), T36.AC2 (tests/commands/test_handoff_command.py still passes), T36.AC3 (observed results of `make lint`, `make test` and `make verify-sync` recorded in ./artifacts/t36-offline-suite.txt). For T36.AC3 the coordinator replaced the local full suite: it runs in CI, so `make test` is recorded as not run locally. The artifacts are under /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/. The command is /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/commands/handoff.md, its skill /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/skills/sc-handoff-protocol/SKILL.md and the verbs /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/handoff_cmd.py with the package /home/coder/workspaces/worktrees/IronClaude/issue-1402/src/superclaude/cli/review/handoff/. Check every statement of the new user-guide text against that live source. The owner approved the docs edit (/home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/owner-od12.md). The parent observed: tests/commands/test_handoff_command.py 8 passed; `make lint` and `make verify-sync` pass.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 083fed9da87f5aac95025c594da2a5375d144769
Diff against the start snapshot: /tmp/review-issue1402/T36-diff-r2-1.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): /tmp/review-issue1402/T36-delta-r2-1.patch
Earlier blocking findings of this start (empty on the first review):
F36.1 sev=blocking trigger=B4 ac=scope at=docs/developer-guide/coordinator-standing-interface.md:155 anchor="change only that wording in any other doc that calls the command temporary or v0 (find them with a search of `docs/` and name each file in the task result)" chk=n,n,n,y family=missed-doc fix=change "the temporary `/sc:handoff` command" to "the `/sc:handoff` command" and add the file to the list in artifacts/t36-docs.md covers="any other doc that calls the command temporary or v0" first=start origin=inherited: this page still calls the command temporary.
F36.2 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:283 anchor=src/superclaude/cli/review/handoff/publish.py:211 chk=n,y,n,n family=exit-code-meaning fix=say the result was not good enough to publish and name the other causes first=A1 origin=new: code 5 also means an open serious finding, a draft that could not be completed or fitted, or a failed final check.
F36.3 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:275 anchor=src/superclaude/cli/review/handoff/publish.py:229 chk=n,y,n,n family=partial-meaning fix=say PARTIAL also means a reviewer failed once first=A1 origin=new: PARTIAL is also returned when a reviewer failed once and was replaced, with no part of the log missing.
Saved-probe re-check hit locations (may be empty): docs/user-guide/commands.md:275, :283; docs/developer-guide/coordinator-standing-interface.md:155

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code or a recipe this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Number new findings from F36.6. Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/`, `tests/` and `.dev/brainstorms/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
