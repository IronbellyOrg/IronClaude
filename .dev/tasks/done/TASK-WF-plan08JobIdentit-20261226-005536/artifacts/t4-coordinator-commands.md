# Commands the coordinator runs for part 08 (the worker's launch guard refuses them)

Run both in the worktree `/home/coder/workspaces/worktrees/IronClaude/issue-1775`, once before any script change (Task 1) and once after the plugin copy (Task 4).

The plugin equality test alone:

```
PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/cli/test_install_hooks.py -k test_launch_identity_script_is_packaged_listed_executable_and_mirrored -v -p no:cacheprovider
```

The whole hook installer test file:

```
PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/cli/test_install_hooks.py -v -p no:cacheprovider
```

Wanted back for each: the last summary line (counts of passed and failed) and the names of any failing tests.
