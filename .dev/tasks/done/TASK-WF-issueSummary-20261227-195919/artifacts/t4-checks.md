argv: cat /tmp/claude-1000/-home-coder-workspaces-worktrees-IronClaude-issue-1776/ba7d7931-6b37-4ed4-b9b3-27f406a21da5/tasks/b41ri2com.output
exit code: 0
result: pass
complete: yes
summary: kind=command kept=18 of=18 truncated=no
raw: .dev/evidence/T4/t4-checks-20261227T202834Z-0662c990.log sha256=0662c990f5bfa1642733da1253a214d0d7b9a7aafabbdc6b1dcffd66f2cf80a6 bytes=855 lines=18 redactions=0
@@ raw 1-18 sha256=0662c990f5bfa1642733da1253a214d0d7b9a7aafabbdc6b1dcffd66f2cf80a6
6.5.0
7:version = "6.5.0"
  /home/coder/workspaces/worktrees/IronClaude/issue-1776/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1776/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1776
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1628 passed, 1 skipped, 1 warning in 683.27s (0:11:23)
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!
=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.

[exited with code 0]
