a1301aba777df5da629049cae2ef926fc89da917
family: evidence-citation (a test-file line number cited in an evidence table that T2's six added lines moved: the audit-scanner assert is at tests/skills/test_model_alias_policy.py:351 now)
command: grep -n -F -e :348 -e :346-348 .dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md .dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md
before-output:
.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md:9:| `audit-scanner` names `claude-gw-tier1b` | `test_cleanup_audit_docs_match_the_audit_scanner_pin` (`:346-348`, the first assertion) |
.dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t4-statements-vs-test.md:11:| the 12 agents that once said `sonnet` name a tier picker ID | not a test rule: the agent files' `model:` lines (`./t1-tier1b-files.txt`, `
coupled sites: .dev/tasks/to-do/TASK-WF-docsScope2-20261201-104100/artifacts/t1-rules-vs-test.md (same rule, written before T2 shifted the lines); the one assert line is tests/skills/test_model_alias_policy.py:351
after-output (after the fix):
(no lines: no stale citation of this form remains; the assert is cited as :351)
