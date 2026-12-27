argv: uv run pytest tests/skills/test_task_workspace_lifecycle.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=9 of=17 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-041733/t2-red-20261227T042452Z-51dfd095.log sha256=51dfd095d7e44255a514132bbe5f6123fc5e9378dbdbddf1ad89927ee93b8443 bytes=1683 lines=17 redactions=0
@@ raw 3-8 sha256=1c1a083010ae009bcce45934f10c218663bb21a75ad3d001d80b4deef75b1b46
=================================== FAILURES ===================================
__________________________ test_retry_ref_rules_text ___________________________
tests/skills/test_task_workspace_lifecycle.py:611: in test_retry_ref_rules_text
    assert row in r, row
E   AssertionError: | `haiku` | 1× `sonnet` | 1× `sonnet` (GPT T1 not launchable, family-fallback) | 2× `sonnet` |
E   assert '| `haiku` | 1× `sonnet` | 1× `sonnet` (GPT T1 not launchable, family-fallback) | 2× `sonnet` |' in '# Escalating QA retry ladder\n\nLoaded when A2 (the one fix pass) still fails review, or when resume finds a `retry` ...lows it unless this run carries `--commit-tasks`; then the accepted task is committed at the next boundary, FR-073).\n'
@@ raw 15-17 sha256=942f5908fe73953efb2b8444f718b38cd01eacfc1a196833d4f7dd1455250717
=========================== short test summary info ============================
FAILED tests/skills/test_task_workspace_lifecycle.py::test_retry_ref_rules_text
1 failed, 72 passed, 1 warning in 0.41s
