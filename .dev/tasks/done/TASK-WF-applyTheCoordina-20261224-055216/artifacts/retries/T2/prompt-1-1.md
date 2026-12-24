c3a594d7604f8bb27e74b967e04b6c8e3521d41e
Review one task for spec compliance.

Task brief: T2. Plan file (read "## Task 2"): /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-applyTheCoordina-20261224-055216/TASK-WF-applyTheCoordina-20261224-055216.md ; its source.md in the same folder holds the coordinator order. Explicit instruction from the coordinator (2026-12-24): the owner accepted the readings and what counts as one of the 20 as written; keep both exactly as they are in the script. T2.AC1: a filing with an issue whose body holds `password:` followed by a backticked value after character 500 sends no part of that value, lists the issue's number in `withheld`, and sends every other issue. T2.AC2: the same holds for a token that the 500-character cut of the index line leaves too short to be recognised: the test shows the line alone is not flagged, and no part of the token is in any request. T2.AC3: a secret-like title alone also holds the issue back. T2.AC4: the switch-on check and the filing call the same helper; the switch-on tests still pass. T2.AC5: `comment_scan.py` and `fetch_candidates.py` are unchanged. T2.AC6: "Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py:957". T2.AC7: `uv run pytest tests/skills/test_issue_jev_trial.py -v`, `uv run pytest`, `make lint` and, after `make sync-dev` (F1), `make verify-sync` pass.
Global constraints: Change only `src/superclaude/skills/sc-issue-protocol/scripts/jev_trial.py`, `tests/skills/test_issue_jev_trial.py`, `.dev/brainstorms/20261224-jev-duplicate-check-trial/merged-requirements.md` and `.dev/issues/1728/follow-up-issue.md`. `make sync-dev` may also rewrite the ignored copy under `.claude/` (F1). Do not change `comment_scan.py` or `fetch_candidates.py`. Do not edit anything under `.dev/tasks/done/`. / This plan overrides the approved requirements on three points, by coordinator order of 2026-12-24: each issue line once in a request, the 1,000,000 token limit a filing, and a secret check on the index line only. / Keep the question texts, `BATCH = 32`, `LIMIT = 0.23`, ascending issue order, `REQUEST_TOKENS` and `QUESTION_TOKENS`. / No real call to Jev or any outside service, no `superclaude install`, no commit and no push. Tests use a fake server on 127.0.0.1 inside a temporary git repository and hold at most 685 issues. / A key, a reply body or an exception message is never printed, stored or logged.
Start sha: c3a594d7604f8bb27e74b967e04b6c8e3521d41e
Diff against the start snapshot: read the file /home/coder/workspaces/worktrees/IronClaude/issue-1728/.dev/tasks/to-do/TASK-WF-applyTheCoordina-20261224-055216/artifacts/diffs/T2-r1-1.diff (all changes of this task outside .dev/; the trial script and its test are not yet committed, so read the live files for surrounding code). Parent-run checks on this tree: `uv run pytest tests/skills/test_issue_jev_trial.py` gave 117 passed; `make sync-dev` done; `make verify-sync` exit 0 and `make lint` exit 0 (logs verify-sync.log and lint.log in the package's artifacts folder). The whole-suite run `uv run pytest` of AC7 is still running in the background on this tree: treat that one command as pending parent evidence, which the orchestrator records itself before the task is completed; do not raise a finding for it.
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
