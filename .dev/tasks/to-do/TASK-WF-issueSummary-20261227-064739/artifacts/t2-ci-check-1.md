argv: uv run --extra dev make ci-check
exit code: 0
result: pass
complete: yes
summary: kind=command kept=8 of=8 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-064739/t2-ci-check-1-20261227T070355Z-6e5cc684.log sha256=6e5cc684030bb58154c45882993d3536fd84fc3d2caea2647871d394a197e525 bytes=396 lines=8 redactions=0
@@ raw 1-8 sha256=6e5cc684030bb58154c45882993d3536fd84fc3d2caea2647871d394a197e525
Checking the CI test selection...
uv run python scripts/ci_selection.py inventory > /dev/null
warning: exclusion path tests/sprint/test_property_based.py does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1969
uv run python scripts/ci_selection.py ledger --validate
ledger ok: 242 row(s)
uv run python scripts/ci_selection.py check --phase plan
check plan: ok
elapsed: 0.27 s
