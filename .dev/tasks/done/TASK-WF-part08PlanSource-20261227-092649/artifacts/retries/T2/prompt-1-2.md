eb40df35c3448ac4d14bcfebfd50319598755709
Review one task for spec compliance.

Task brief: T2 of /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-part08PlanSource-20261227-092649/TASK-WF-part08PlanSource-20261227-092649.md (section "## Task 2"; read it there). Criteria: T2.AC1 the guide table row carries the note and no other line of the guide changes; T2.AC2 the changelog entry is at the top of `## [Unreleased]` and no other line of that file changes; T2.AC3 `make lint` and `make verify-sync` end with exit code 0, and tests/cli/test_verify_sync_hooks.py passes; ./artifacts/t2-checks.md is their evidence summary. The coordinator's review note on the approval: the undo text says "unless another settings file sets it to true".
Global constraints: the "## Constraints" section of the same plan file.
Start sha: eb40df35c3448ac4d14bcfebfd50319598755709
Diff against the start snapshot: run is not available to you; the changed product files are docs/getting-started/installation.md (the single `skipDangerousModePermissionPrompt` table row, near line 689; git reports 1 line removed and 1 added) and CHANGELOG.md (4 added lines right under `## [Unreleased]`, lines 7-10; nothing removed). Evidence files are in the plan folder's artifacts/.
Codegraph context: index_state=stale; checked_at=2026-12-27T09:39:30Z; worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1766; projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1766; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree (empty on the first review): CHANGELOG.md line 9 only: "set it to `false` in your settings file." became "set it to `false` in your settings file, unless another settings file sets it to `true`."
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=CHANGELOG.md:9 anchor=src/superclaude/cli/install_user_setup.py:307 chk=n,y,n,y family=undo-caveat fix=In CHANGELOG.md line 9, change "set it to `false` in your settings file." to "set it to `false` in your settings file, unless another settings file sets it to `true`." covers="the undo text says \"unless another settings file sets it to true\"" first=A1 origin=new: the changelog gives the undo step without the condition the coordinator required.
Saved-probe re-check hit locations (may be empty): CHANGELOG.md:9, docs/getting-started/installation.md:689, src/superclaude/cli/install_user_setup.py:306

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
