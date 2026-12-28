argv: uv run pytest tests/skills tests/release_prep -q -n 8 --deselect tests/skills/test_api_error_recovery_run.py::test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=180 truncated=no
raw: .dev/evidence/TASK-WF-releaseP3-20261227-200907/t4-test-2-20261227T205819Z-8eaa5bea.log sha256=8eaa5beabff38cf27f5cd880c1f489f5d881b0a2f24e230d21126fb1febbf9c0 bytes=13894 lines=180 redactions=0
@@ raw 180-180 sha256=1f762e96090ac173406a93f35c4b77f7b63ce7a1c0c2d9da207cfbb481b9e636
11585 passed, 15 skipped, 2 xfailed, 9 warnings in 262.76s (0:04:22)
