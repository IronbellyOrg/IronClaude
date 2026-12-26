e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Review one task for spec compliance.

Task brief: Task 16 "Wire prepare to the roles file, the policy, the briefs and the reuse path" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 16:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T16.AC1 (with `T3Model01` unset and no `SUPERCLAUDE_REVIEW_ENV`, `prepare` exits 6 `env_not_gateway`; an explicitly unproven fixture roles file, never the committed one, exits 6 `route_unproven`; a fixture holding the release minimum with `gpt-6.1-terra` unproven succeeds; one failed fallback seat succeeds on the remaining ladder; below the minimum exits 6; a missing agent file exits 6; a missing brief exits 2), T16.AC2 (brief paths inside the run folder, hashes equal to the package briefs), T16.AC3 (reuse with `reused: true`; edited OUT exit 7 `out_edited`), T16.AC4 (no option, flag or environment variable names a test fixture), T16.AC5 (Task 12, 13 and 14 tests pass with explicit context fixtures), T16.AC6 (start state: none, reads no runtime id at start: src/superclaude/cli/review/__init__.py:19). The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (4.1, 5.2, 5.3, 6.1, 7.1). The plan also says tests pass a fixture roles file through the context object, never the committed one. Known and intended: the packaged brief files do not exist until a later task; the parent added writing `chunks/<id>.txt` and page files; this is a rebuilt version of the task.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Diff against the start snapshot: /tmp/review-issue1402/T16-diff-r3-1.patch; read the live files it names (src/superclaude/cli/review/handoff_cmd.py, tests/review/test_review_handoff_prepare.py, _cmd.py, _accept.py, _assemble.py). Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree: /tmp/review-issue1402/T16-delta-r3-1.patch (the test roles helper now sets route_proof for every model and the other test files use it).
Earlier blocking findings of this start:
F16.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff_cmd.py:107 anchor=src/superclaude/cli/review/handoff/engine.py:477 chk=n,y,n,n family=policy-schema-ids fix=add the engine return, panel resolution, panel manifest, precheck and tiers schema ids to SCHEMA_IDS, or narrow the comment first=A1 origin=new: the comment on SCHEMA_IDS said "every schema a run writes" but a run writes more schemas
F16.2 sev=blocking trigger=B4 ac=T16.AC4 at=tests/review/test_review_handoff_prepare.py:529 anchor="pass a fixture roles file through the context object, never the committed one" chk=n,n,n,y family=committed-roles-in-test fix=delete the lines that expect route_unproven from the committed roles file first=A1 origin=late: one test reached prepare with a non-HandoffSeam context object and so read the committed roles file
F16.3 sev=blocking trigger=B1 ac=T16.AC1 at=tests/review/test_review_handoff_prepare.py:80 anchor="with an explicitly unproven fixture roles file (never the committed one) it exits 6 `route_unproven`" chk=y,n,n,n family=committed-roles-in-test fix=in write_roles set route_proof for every model, with passed false for any model not in proven; the same pattern is in the fixtures of test_review_handoff_accept.py and test_review_handoff_assemble.py, and one accept test reads the committed file directly first=A1 origin=late: the fixture only overwrites the proven models, so every other model keeps what the committed roles file says
Saved-probe re-check hit locations: every roles fixture and every prepare or assemble call in tests/review/test_review_handoff_prepare.py, _cmd.py, _accept.py and _assemble.py (family committed-roles-in-test).

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text?
2. false-claim: is a claim in delivered text or code false against live source?
3. harmful-effect: does code this task added write, delete or expose something it must not?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint or task instruction?

Anchor rule: cite exactly one anchor per yes. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text>: <text>
Do not write sev=, trigger=, first= or origin=. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
