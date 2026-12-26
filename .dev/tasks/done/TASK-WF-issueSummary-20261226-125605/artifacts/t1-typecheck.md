argv: uv run mypy src/superclaude/cli/issue_pipeline
exit code: 2
result: fail
complete: no
summary: kind=lint kept=2 of=2 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-125605/t1-typecheck-20261226T132145Z-94af4644.log sha256=94af4644b954d216669d75837ca93838e1a565c63509c9f243d0f8cb016eee77 bytes=83 lines=2 redactions=0
@@ raw 1-2 sha256=94af4644b954d216669d75837ca93838e1a565c63509c9f243d0f8cb016eee77
error: Failed to spawn: `mypy`
  Caused by: No such file or directory (os error 2)
