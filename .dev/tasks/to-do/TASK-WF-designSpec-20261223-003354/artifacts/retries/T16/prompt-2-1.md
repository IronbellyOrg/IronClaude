e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Review one task for spec compliance.

Task brief: Task 16 "Wire prepare to the roles file, the policy, the briefs and the reuse path" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 16:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T16.AC1 (the environment, route-proof, agent-file and brief failures with their exit codes), T16.AC2 (brief paths inside the run folder with hashes equal to the package briefs), T16.AC3 (reuse with `reused: true`; edited OUT exit 7 `out_edited`), T16.AC4 (no option, flag or environment variable names a test fixture), T16.AC5 (Task 12, 13 and 14 tests pass with explicit context fixtures), T16.AC6 (no runtime id read at start). Known and intended: the four packaged brief files do not exist until Task 28; the parent added writing `chunks/<id>.txt` and page files.
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: e0d6124cc31eb464b1be3bc7b1f7cae6a876337c
Diff against the start snapshot: /tmp/review-issue1402/T16-diff-r2-1.patch; read the live file src/superclaude/cli/review/handoff_cmd.py. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
Delta diff from the previous reviewed tree: /tmp/review-issue1402/T16-delta-r2-1.patch (a fix pass: the engine return, tiers, panel resolution, panel manifest and precheck schema ids were added to `SCHEMA_IDS`, and its comment was narrowed).
Earlier blocking findings of this start:
F16.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/handoff_cmd.py:107 anchor=src/superclaude/cli/review/handoff/engine.py:477 chk=n,y,n,n family=policy-schema-ids fix=add the engine return, panel resolution, panel manifest, precheck and tiers schema ids to SCHEMA_IDS, or narrow the comment covers="It computes `policy_sha256` (Task 7) over the roles file, the template, the briefs, the schema ids and the assembly rules" first=A1 origin=new: the comment on SCHEMA_IDS said "every schema a run writes" but a run also writes handoff-round-return/1, review-panel-resolution/1 and review-panel-manifest/1, so a version change there would not change the policy hash
Saved-probe re-check hit locations: every comment or docstring in handoff_cmd.py that claims a list is complete (family policy-schema-ids).

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` citation. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text>: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
