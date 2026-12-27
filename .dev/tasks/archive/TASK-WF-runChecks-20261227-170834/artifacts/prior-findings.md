review: 1 of 4

Pre-execution review of TASK-WF-runChecks-20261227-170400 by one reflect-reviewer (Sonnet). Verdict: FAIL. No calibrator or citation re-read pass was run.
finding_counts: blocking 2, label_high 0, medium 4, note 4

F1 Blocking (Decision): src/superclaude/cli/review/decide/eval/proxy.py:36-38 only launches the real proxy, src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py, which writes the served-model line that decides whether a reply is accepted and imports models.py beside it. Neither is frozen. Fix: list both in frozen_extra of both rule files.
F2 Blocking (Decision): readers.py:140-148 logs a call only when it returns a complete result; the planned caller raises on a missing figure, so a paid call leaves no line and never counts against 40 calls or 10 USD; a failed call's cost is not stated. Fix: the reader step logs every attempted call, including one that raises, and the plan states exactly what a failed call returns and costs.
F3 Medium: readers.py:127-128,157-158: a read that stops partway leaves a reply file, so it cannot run again and score has no locations file. Fix: say in Task 4 what happens then, without deleting the reply file.
F4 Medium: each check is counted only against its own needs. Fix: run both checks' scored cases, count both, and stop before any paid call if the combined minimum does not fit.
F5 Medium: hook_replay/check.py:197-204 holds command and message in one string cut at 600 characters, and the separator occurs inside commands. Fix: store command and message as separate fields before the freeze.
F6 Medium: commit hooks (.pre-commit-config.yaml:9-25) can rewrite a frozen file when code is committed after the freeze. Fix: lint and commit code and controls, then freeze, then commit only the freeze files.
F7 Note: the item fields leave out case and control; control files use control, not answer. Fix: list both fields.
F8 Note: the ceiling sentence adds a call count to dollars. Fix: stop if spent calls plus needed calls exceed 40, or spent dollars have reached 10.
F9 Note: if live.py imports probe_grader.py, that file must be frozen. Fix: say so.
F10 Note: tests/test_proof.py:55,110-111 expect run and read to answer "not written". Fix: update them in Tasks 1 and 3.
