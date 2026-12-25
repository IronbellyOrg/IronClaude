0c69924609822b8f514712b13dba6e43ad2d77f7
Review one task for spec compliance.

Task brief: Task 22 "Add the judge, report and analysis plan" of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/TASK-WF-designSpec-20261223-003354.md (search the plan for `## Task 22:`; read its body and "Acceptance criteria:" in full). Its acceptance-criteria bullets are, in order, T22.AC1 (the pytest file passes: the judge loader raises on any key path; swapped presentation order and two classes are enforced; a disagreement is excluded from both counts; the report holds no raw stream, case text or key; a synthetic result set gives the documented adoptable and within-noise labels), T22.AC2 (the module imports only `stats` from `decide/eval`). The task body (the narrow judge, two judges of two classes that are neither the assembler nor any reviewer of the arm, paired statistics by (case, repeat) with `stats.wilson`, `stats.sign_test` and `stats.bootstrap`, the adoption rule and the within-noise rule, `scores.json` and `report-public.md` with aggregates, hashes and opaque case ids only) is part of the task. The design text is /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/source.md (8.5) and /home/coder/workspaces/worktrees/IronClaude/issue-1402/.dev/brainstorms/20261222-2032-handoff-v2-review-panel/merged-requirements.md (7.3, 7.7). Known and reported by the implementer, judge them yourself: analysis-plan.md is not written by this task (Task 32 writes it into the study folder); judges are barred by model, not by model class; "within noise" compares mean KFR with control C0 over matching (case, repeat) against the range of C0's per-repeat means; adoptability and the noise label are two separate fields; judge ratings are reported separately and do not change KFR; judge calls are not counted in an arm's INVALID rate or p90; the assembler's draft and revision calls share the draft allowance; ranking by median wall seconds is not built; no code picks the statements sent to the judges; the judge prompt, judge.py and report.py are not yet in the freeze (an open question already raised to the coordinator; report on it, do not treat it as required here).
Global constraints: the plan's "## Constraints" section, plan lines 14 to 28.
Start sha: 0c69924609822b8f514712b13dba6e43ad2d77f7
Diff against the start snapshot: /tmp/review-issue1402/T22-diff.patch; read it, and read the live files it names under /home/coder/workspaces/worktrees/IronClaude/issue-1402. Codegraph context: index_state: fresh, checked_at 2026-12-23T00:46:00Z, projectPath /home/coder/workspaces/worktrees/IronClaude/issue-1402; call codegraph only when index_state: fresh, never to widen scope.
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
