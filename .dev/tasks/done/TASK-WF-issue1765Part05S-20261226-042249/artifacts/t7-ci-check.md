argv: make ci-check
exit code: 0
result: pass
complete: yes
summary: kind=command kept=8 of=8 truncated=no
raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t7-ci-check-20261226T053318Z-d60b24b2.log sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75 bytes=396 lines=8 redactions=0
@@ raw 1-8 sha256=d60b24b29b2a106b725fec834e930e5a9a610f2367c1398b88a786d6ef698b75
Checking the CI test selection...
uv run python scripts/ci_selection.py inventory > /dev/null
warning: exclusion path tests/sprint/test_property_based.py does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1765
uv run python scripts/ci_selection.py ledger --validate
ledger ok: 242 row(s)
uv run python scripts/ci_selection.py check --phase plan
check plan: ok
elapsed: 0.22 s
