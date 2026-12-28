# Lint and sync on a clean copy of the tracked files

## make lint (worktree): exit 0

```text
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!
```

## make sync-dev (clean copy): exit 0

```text
   Building superclaude @ file:///tmp/sc-1774-gates.tfq_gpn4
      Built superclaude @ file:///tmp/sc-1774-gates.tfq_gpn4
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 25 packages in 1.72s
```

## make verify-sync (clean copy): exit 0

```text

=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
warning: `VIRTUAL_ENV=/home/coder/workspaces/worktrees/IronClaude/issue-1774/.venv` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
```
