7600f2deb4e69312e034e27084b4ef0e54ba5389
Review one task for spec compliance.

Task brief: T3. Plan file (read "## Task 3"): /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-applyTheCoordina-20261224-055216/TASK-WF-applyTheCoordina-20261224-055216.md ; its source.md in the same folder holds the coordinator order and the section "Where the issue text goes". T3.AC1: the requirements file gains one section at its end naming the order, its date, the three overridden rules and what replaces each; no existing line changes. T3.AC2: `follow-up-issue.md` is at most 40 lines, its first listed point is that a second `arm` while paused switches the trial on again and rewrites the stored readings, and every point is true of the current `jev_trial.py`. T3.AC3: the text holds no secret value and asks for nothing to be done to another repository. Plan-review notes to honour: the appended section also names requirement 16 and the older pointer wording and size figures that are now stale; the point about the saved score limit must say it is only printed in the report (not that it is never read back); the point about a cut-off reply applies to a reply with no declared length that is not chunked. Added beyond source.md on purpose: point 9, a gap found by the Task 2 review (the shared secret scanner misses some passwords).
Global constraints: Change only `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, `tests/skills/test_issue_jev_trial.py`, `.dev/brainstorms/20261224-jev-duplicate-check-trial/merged-requirements.md` and `.dev/issues/1728/follow-up-issue.md`. `make sync-dev` may also rewrite the ignored copy under `.claude/` (F1). Do not change `comment_scan.py` or `fetch_candidates.py`. Do not edit anything under `.dev/tasks/done/`. / This plan overrides the approved requirements on three points, by coordinator order of 2026-12-24: each issue line once in a request, the 1,000,000 token limit a filing, and a secret check on the index line only. / Keep the question texts, `BATCH = 32`, `LIMIT = 0.23`, ascending issue order, `REQUEST_TOKENS` and `QUESTION_TOKENS`. / No real call to Jev or any outside service, no `superclaude install`, no commit and no push. Tests use a fake server on 127.0.0.1 inside a temporary git repository and hold at most 685 issues. / A key, a reply body or an exception message is never printed, stored or logged.
Start sha: 7600f2deb4e69312e034e27084b4ef0e54ba5389
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-applyTheCoordina-20261224-055216/artifacts/diffs/T3-r1-1.diff (the two text files of this task). The script the points must be true of: /home/coder/workspaces/worktrees/IronClaude/issue-1728/src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py ; size figures come from /home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/issues/1731/research/winning-form.md .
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
