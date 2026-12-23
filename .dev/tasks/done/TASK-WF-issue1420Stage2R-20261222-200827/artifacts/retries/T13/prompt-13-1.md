39a18f89cac2b249e1a9f181e40f458155deb2ec
Review one task for spec compliance.

Task brief: Task 13 of the plan `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/TASK-WF-issue1420Stage2R-20261222-200827.md` (lines 220 to 232; read them there, they are the task text). Title: "Write the hand-over file for the hosted runs and the evidence". Its acceptance criteria are, in order, T13.AC1, T13.AC2, T13.AC3, T13.AC4 (the four bullets under "Acceptance criteria:" on lines 229 to 232 of that plan). The model the task names is `.dev/tasks/done/TASK-WF-designSpecRegen1-20261222-104108/artifacts/hosted-run-runbook.md`; the design is `.dev/brainstorms/20261222-060229-ci-py310-speedup/design-spec.md` (section 5 holds the strategy table). The baseline facts come from `./artifacts/baseline/README.md` and `./artifacts/t3-shard-count.md` of the same package folder.
Global constraints: the `## Constraints` section of the same plan, lines 17 to 30 (read them there).
Start sha: 39a18f89cac2b249e1a9f181e40f458155deb2ec
Diff against the start snapshot: One new file: `/home/coder/workspaces/worktrees/IronClaude/issue-1420/.dev/tasks/to-do/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/hosted-measurement-handoff.md` (read it in full). No tracked file changed for this task. Check the commands it gives against the tools of this checkout: `scripts/ci_selection.py` (`check --help`, `report --help`, `partition --help`, `trials --help`), `.github/workflows/test.yml`, `.github/workflows/ci-trial.yml`, `tests/ci_support/lanes.yaml`. Read-only commands you may run from the repository root: `uv run python scripts/ci_selection.py <subcommand> --help`, `git show`, `git log`, `git rev-parse`, and Grep. Do not start any hosted run.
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
