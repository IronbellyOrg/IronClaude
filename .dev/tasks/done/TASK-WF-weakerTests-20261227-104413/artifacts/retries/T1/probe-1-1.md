0cc70af08b30893b67a796a4884f2e15c46a85da
families import-guard, time-limit-scope, removed-check, param-marks, later-task-tests
search: grep -n -E 'ImportFrom|_config\(|added =|def _marks|def history' .dev/eval-workspaces/exp-proof-checks/weaker_tests/check.py .dev/eval-workspaces/exp-proof-checks/tests/test_weaker_tests.py
before: only ImportFrom walked; _config on every other file; added holds unchanged checks; marks only on decorator call names; Task 2 tests present
after: ast.Import walked; _config only for hooks.json, pyproject.toml and workflows; added holds only checks written by the change; marks read inside decorator arguments; Task 2 tests moved
