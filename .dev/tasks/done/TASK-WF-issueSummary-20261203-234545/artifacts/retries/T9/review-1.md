Review 1 of Task 9 (fresh subagent, saved prompt `prompt-9-1.md`, start tree e8e2b167036b05023d732dd0f7e94959bf7c7c3f). No earlier blocking findings. No findings.

- T9.AC1 met @ docs/designs/issue-watcher-live-test.md:136 (the only line starting "Runbook rewrite for issue 823:"; names pull request 1217; 1217 is the only open pull request whose diff lists docs/designs/issue-watcher-setup.md; line 93 untouched).
- T9.AC2 met @ tests/issue_watch/test_auto_retry_gate.py:32 (the matcher accepts only a step id followed by PASS; the new line starts "Runbook"). Tests not re-run by the reviewer; the implementer's run printed "82 passed".
- T9.AC3 met @ docs/designs/issue-watcher-live-test.md:136 (the diff holds no merge, close or comment; only read-only gh calls).
- T9.AC4 met @ .dev/tasks/to-do/TASK-WF-issueSummary-20261203-234545/artifacts/task9-pending.md:1 (the none-qualify, two-or-more and merged-only branches do not apply: exactly one open pull request qualifies; the earlier pending note records the first partial run).
