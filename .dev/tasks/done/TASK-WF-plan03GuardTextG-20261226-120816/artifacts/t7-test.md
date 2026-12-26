# Task 7: the tests that read the documents

- Command: `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/hooks/test_launch_level_guard_registration.py tests/skills/test_confirmation_channels.py -q`
- Result: 4886 passed, 0 failed, exit code 0 (`./artifacts/t7-test-run.md`, last line), run after all document changes of this task.
- Hand probes of old guard against new guard at four levels, for the statements this task writes: `./artifacts/t7-probe.md` (0 results refused before and not refused now). Tool outside the repository history: `.dev/eval-runs/issue-1775/plan03/probe_t7.py`.
