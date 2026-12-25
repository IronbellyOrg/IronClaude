a174e774831aa3bf7ccff263458c1584cf44b915
Review one task for spec compliance.

Task brief: Task 37 "Draft the scanner follow-up issue text" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 37:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T37.AC1 (./artifacts/scanner-followup-issue.md exists, names each gap with its file and line, states that the handoff wrapper already covers them, and contains no secret literal), T37.AC2 (no file under src/superclaude/cli/audit/ changed), T37.AC3 (observed results of `make lint`, `make test` and `make verify-sync` recorded in ./artifacts/t37-offline-suite.txt). For T37.AC3 the coordinator replaced the local full suite: it runs in CI, so `make test` is recorded as not run locally. The draft follows the Standard issue template ~/.claude/ISSUE-STANDARD.md, chosen by ~/.claude/ISSUE-TIERS.md. The owner gate is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/owner-od11.md; the task files nothing on GitHub. Check every stated fact against live source under /home/coder/workspaces/worktrees/IronClaude/issue-1402. The parent observed: `make lint` and `make verify-sync` pass, tests/audit/test_credential_scanner.py 14 passed, and the handoff redactor finds no secret in the draft.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: a174e774831aa3bf7ccff263458c1584cf44b915
Diff against the start snapshot: /tmp/review-issue1402/T37-diff-r3-1.patch (the two new files under the package's artifacts folder); read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): /tmp/review-issue1402/T37-delta-r3-1.patch
Earlier blocking findings of this start (empty on the first review):
F37.1 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/scanner-followup-issue.md:54 anchor=tests/review/test_review_handoff_safety.py:90 chk=n,y,n,n family=allowed-files-incomplete fix=add tests/review/test_review_handoff_safety.py to the allowed files and to Step 3, saying that its assertion that the old scanner misses the token must change first=A1 origin=new: the draft's allowed files cannot satisfy its own done conditions, because a current test asserts that the old scanner misses a token Step 1 makes it report.
F37.6 sev=blocking trigger=B2 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/scanner-followup-issue.md:54 anchor=tests/commands/test_closeout_command.py:171 chk=n,y,n,n family=allowed-files-incomplete fix=add plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh to the allowed files and to Step 3, saying it must stay a byte-for-byte copy of the src settle.sh first=A1 origin=late: the allowed files still cannot satisfy the draft's own done conditions, because a current test requires the plugin copy of settle.sh to be identical to the one Step 3 changes.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/scanner-followup-issue.md (steps and allowed files)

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
Number new findings from F37.7. Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`. Limit searches to `src/`, `tests/` and `.dev/brainstorms/` so they do not match files in those folders.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
