e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Review one task for spec compliance.

Task brief: Task 16 "Wire prepare to the roles file, the policy, the briefs and the reuse path" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 16:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T16.AC1 (environment, route-proof, agent-file and brief failures with exit codes), T16.AC2 (brief paths inside the run folder with hashes equal to the package briefs), T16.AC3 (reuse; edited OUT exit 7), T16.AC4 (no option, flag or environment variable names a test fixture), T16.AC5 (Task 12, 13 and 14 tests pass with explicit context fixtures), T16.AC6 (no runtime id read at start). The plan also says tests pass a fixture roles file through the context object, never the committed one.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Diff against the start snapshot: /tmp/review-issue1402/T16-diff-r3-1.patch; read the live files it names. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree: /tmp/review-issue1402/T16-delta-r3-1.patch (a repair: the lines of one test that expected `route_unproven` from the committed roles file were removed).
Earlier blocking findings of this start:
F16.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff_cmd.py:107 anchor=src/superclaude/cli/review/handoff/engine.py:477 chk=n,y,n,n family=policy-schema-ids fix=add the engine return, panel resolution, panel manifest, precheck and tiers schema ids to SCHEMA_IDS, or narrow the comment first=A1 origin=new: the comment on SCHEMA_IDS said "every schema a run writes" but a run writes more schemas
F16.2 sev=blocking trigger=B4 ac=T16.AC4 at=tests/review/test_review_handoff_prepare.py:529 anchor="pass a fixture roles file through the context object, never the committed one" chk=n,n,n,y family=committed-roles-in-test fix=delete the lines that expect route_unproven from the committed roles file first=A1 origin=late: one test reached prepare with a non-HandoffSeam context object and so read the committed roles file, which the route-proof task will change
Saved-probe re-check hit locations: every call of prepare in tests/review/test_review_handoff_*.py (family committed-roles-in-test); each must pass a fixture context object.

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark carries a `path:line` citation. Do not return a verdict; the orchestrator computes it.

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
