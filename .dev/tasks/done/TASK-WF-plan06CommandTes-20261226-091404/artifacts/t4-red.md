argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_retention_policy.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=19 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t4-red-20261226T094257Z-7a46d94b.log sha256=7a46d94b63e120bb635bdbb7e8340e0c55d3a767c75307a0702b14975f6c6667 bytes=1765 lines=19 redactions=0
@@ raw 2-10 sha256=ecfe1b78880d15ca7b48fc6019b427232c8eb2b153dee66cc367b8c79751fc61
=================================== FAILURES ===================================
____________ test_cli_emits_retention_advice_on_disk_budget_breach _____________
tests/cli/eval/test_retention_policy.py:355: in test_cli_emits_retention_advice_on_disk_budget_breach
    assert result.exit_code == DISK_BUDGET_EXCEEDED_EXIT_CODE == 2, (
E   AssertionError: disk-budget breach must exit 2, got 0
E     disk-budget exceeded: the run was aborted to protect the host filesystem. The run directory, summary.{md,json}, junit.xml, per-eval artifacts for finished evals, and disk_budget_exceeded.json side-car are retained for forensic inspection. Raise --max-disk-mb (or set to 0 to disable the budget) and/or run without --keep-home on the next invocation; see docs/eval/retention.md for the full OPS-003 retention policy.
E     
E   assert 0 == 2
E    +  where 0 = <Result okay>.exit_code
@@ raw 17-19 sha256=ad81a44f9b24db5ba214c92e52f8907799ccae3495d6fa31e22b27db78c1c9e3
=========================== short test summary info ============================
FAILED tests/cli/eval/test_retention_policy.py::test_cli_emits_retention_advice_on_disk_budget_breach
1 failed, 5 passed, 1 warning in 1.32s
