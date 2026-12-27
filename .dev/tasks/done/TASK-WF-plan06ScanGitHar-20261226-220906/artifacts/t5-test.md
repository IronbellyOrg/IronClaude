argv: uv run pytest tests/unit/test_crash_recovery_bootstrap.py tests/skills/test_worker_contract.py -q -p no:cacheprovider --tb=short
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=35 truncated=no
raw: .dev/evidence/TASK-WF-plan06ScanGitHar-20261226-220906/t5-test-20261227T002245Z-8e215bec.log sha256=8e215bec6512626f42b94d6bd368088b006fb7587ba3c599779fc700eb6638d4 bytes=2866 lines=35 redactions=0
@@ raw 35-35 sha256=4bd984fd35d0a839cbd3cda7714f685a67053ac9eeb94af78eef3c3e44ba709f
2003 passed, 1 warning in 122.18s (0:02:02)

## The three new tests alone (same tree)

```
79 passed, 185 deselected, 1 warning in 74.42s (0:01:14)
test_no_entry_of_the_guard_list_starts_a_program: 12 passed, 252 deselected, 1 warning in 11.72s
test_repository_settings_are_not_visible_to_guarded_git: 66 passed, 198 deselected, 1 warning in 70.66s (0:01:10)
test_every_guard_entry_names_an_existing_test: 1 passed, 263 deselected, 1 warning in 0.15s
All checks passed!
1 file already formatted
```
