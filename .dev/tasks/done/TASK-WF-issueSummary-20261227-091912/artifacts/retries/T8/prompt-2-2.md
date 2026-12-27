1154d41c868c5474b5d703f84ba1c584689b1ebb
Review one task for spec compliance.

Task brief: T8 "Write the pull request record and check the whole change". Write artifacts/t8-pr-notes.md: one outcome for every finding id in the Findings section of .dev/issues/1786/worker-plan/issue-body.md (removed with the copy, not a defect, or a known note), the reference searches, every remaining `git grep -n 'plugins/superclaude'` hit explained, who decided the retire answer, and known notes. T8.AC1: `uv run pytest -q` passes or each failure is shown to happen without this change; `make lint` exits 0. The coordinator ruled that the hosted checks are the full test run (no local full run, decision run 20261227T080304Z-hosted-gate-1789-1854); their results are in artifacts/t8-checks.md. T8.AC2: every hit of `git grep -n 'plugins/superclaude' -- . ':!.dev' ':!docs/testing/v*' ':!CHANGELOG.md'` is explained in the notes. T8.AC3: every finding id in the issue has exactly one outcome, and none is moved to a new issue. T8.AC4: `git diff --name-only` against the base lists no path under `.claude/`, and every file outside the issue's allowed list has a one-line reason. T8.AC5: the notes state that the pull request is opened only through `/sc:pr-submit --monitor 3`, against IronbellyOrg/IronClaude, base branch integration. All artifacts are under /home/coder/workspaces/worktrees/IronClaude/issue-1786/.dev/tasks/to-do/TASK-WF-issueSummary-20261227-091912/.
Global constraints: do not edit the protected CLAUDE.md rule section (line 84); do not touch root `agents/`, `commands/`, `skills/`, `.claude-plugin/plugin.json` or historical records; file no follow-up issue.
Start sha: 1154d41c868c5474b5d703f84ba1c584689b1ebb
Diff against the start snapshot: the files artifacts/t8-pr-notes.md and artifacts/t8-checks.md, plus the code changes in /home/coder/workspaces/worktrees/IronClaude/issue-1786/.dev/evidence/TASK-WF-issueSummary-20261227-091912/t8-diff.md.
Delta diff from the previous reviewed tree (empty on the first review): artifacts/t8-pr-notes.md was edited: PROJECT_INDEX.md dropped from the changed-files list; docs/generated/ and tests/ explanations rewritten; three known-note lines replace the plugin.json line.
Earlier blocking findings of this start (empty on the first review): 
F8.1 sev=blocking trigger=B1 ac=T8.AC5 at=artifacts/t8-pr-notes.md:7 anchor="The notes state that the pull request is opened only through" chk=y,n,n,n family=missing-submit-route fix=add the sentence first=A1 origin=new: the notes never say how the pull request is opened
F8.2 sev=blocking trigger=B2 ac=T8.AC4 at=artifacts/t8-pr-notes.md:33 anchor=CHANGELOG.md:13 chk=n,y,n,n family=stale-after-merge fix=plugin.json and PROJECT_INDEX.md are gone on integration first=A1 origin=new: notes call a removed file unchanged
F8.3 sev=blocking trigger=B2 ac=T8.AC2 at=artifacts/t8-pr-notes.md:27 anchor=docs/generated/contributor-knowledge-base/contributor-workflow.md:63 chk=n,y,n,n family=live-docs-called-history fix=say the generated pages are stale and left unchanged first=A1 origin=new: stale current-state pages called history
F8.4 sev=blocking trigger=B2 ac=T8.AC2 at=artifacts/t8-pr-notes.md:29 anchor=tests/skills/fixtures/issue_create/issue-848.json:7 chk=n,y,n,n family=test-hits-misdescribed fix=name recorded data too first=A1 origin=new: not all test hits are made-up paths
F8.5 sev=blocking trigger=B4 ac=scope at=artifacts/t8-pr-notes.md:31 anchor="Known notes include the root" chk=n,n,n,y family=required-known-notes-dropped fix=add both lines, saying they are out of date first=A1 origin=new: two required known notes missing
F9.1 sev=blocking trigger=B1 ac=T8.AC4 at=artifacts/t8-pr-notes.md:17 anchor="every file outside the issue's allowed list has a one-line reason" chk=y,n,n,n family=outside-list-reason-missing fix=add the .dev/tasks line first=A1 origin=late: no reason for the task records
F9.2 sev=blocking trigger=B1 ac=T8.AC1 at=artifacts/t8-pr-notes.md:15 anchor="`uv run pytest -q` passes or each failure is shown to happen without this change" chk=y,n,n,n family=local-count-unrecorded fix=record the local run in t8-checks.md first=A1 origin=late: local count had no record in the package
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
