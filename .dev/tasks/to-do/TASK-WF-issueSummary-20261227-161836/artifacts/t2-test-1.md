argv: uv run pytest tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_protocol.py tests/skills/test_release_testing_baselines.py -q -n auto
exit code: 4
result: fail
complete: no
summary: kind=pytest kept=4 of=5 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-161836/t2-test-1-20261227T163534Z-1cdafafc.log sha256=1cdafafc5b6cb3b09ad9df0d9d80df070f71d63aeb8648bbd7707c7d46ee0bf4 bytes=255 lines=5 redactions=0
@@ raw 1-4 sha256=7a7119400096890e14852ed46c36468ef99771de2b26bdb0dee47e3561f05c2b
ERROR: usage: pytest [options] [file_or_dir] [file_or_dir] [...]
pytest: error: unrecognized arguments: -n
  inifile: /home/coder/workspaces/worktrees/IronClaude/issue-1782/pyproject.toml
  rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1782
