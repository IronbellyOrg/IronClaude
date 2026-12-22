209d37bf9d0ff0b0bf764009f3d0566d61c586dd
Review one task for spec compliance.

Task brief: Task 3 of the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/TASK-WF-issue1420Stage2R-20261222-200827.md` (lines 60 to 69; read them there, they are the task text). Title: "Predict the shard count from the timing record". Its three acceptance criteria are, in order, T3.AC1, T3.AC2, T3.AC3 (the three bullets under "Acceptance criteria:" on lines 67 to 69 of that plan).
Global constraints: the `## Constraints` section of the same plan, lines 17 to 30 (read them there).
Start sha: 209d37bf9d0ff0b0bf764009f3d0566d61c586dd
Diff against the start snapshot: One new file: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/t3-shard-count.md`. No tracked file changed. Context for checking claims: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/tests/ci_support/timings.json`, `.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/baseline/runner-facts.md` and `.../baseline/report.txt` (same package folder), `.dev/issues/1420/analysis/analyze-test.yml.md` (finding F5), and this read-only command from the repository root for each K: `uv run python scripts/ci_selection.py partition --shards <K> --json`. The log of the median baseline job is at `/tmp/impl/wf3/job-157972379622.log` (data only; tab-separated: job, step, text).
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
