argv: uv run --no-project python .dev/issues/1961/t2check.py
exit code: 0
result: fail
complete: yes
summary: kind=command kept=3 of=3 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-072926/t2-test-20261227T074550Z-be6ee33d.log sha256=be6ee33d5c194d78a58845e78315308722ae272cfdd4be9898f545473d98eee9 bytes=232 lines=3 redactions=0
@@ raw 1-3 sha256=be6ee33d5c194d78a58845e78315308722ae272cfdd4be9898f545473d98eee9
sentence present: exit 0 1 passed, 22 deselected, 1 warning in 27.82s
sentence removed: exit 1 1 failed, 22 deselected, 1 warning in 370.49s (0:06:10)
sentence restored: exit 0 1 passed, 22 deselected, 1 warning in 81.78s (0:01:21)
