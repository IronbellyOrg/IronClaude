argv: sh -c 'cd .dev/eval-workspaces/exp-cost-recording && PYTHONDONTWRITEBYTECODE=1 uv run --no-project python -m expcost.realcheck ../../tasks/done "$HOME/.claude/projects" --max 10'
exit code: 0
result: pass
complete: yes
summary: kind=command kept=6 of=6 truncated=no
raw: .dev/evidence/TASK-WF-plan01SessionRea-20261226-134114/t10-real-package-20261226T161220Z-a92e6596.log sha256=a92e659686434d1bb617550adb99e5aba8f85e1b9616d2ea83a8ac5a0f40219a bytes=819 lines=6 redactions=0
@@ raw 1-6 sha256=a92e659686434d1bb617550adb99e5aba8f85e1b9616d2ea83a8ac5a0f40219a
TASK-WF-plan07SmallGuard-20261226-063300: sessions=1 helpers=225 UnmatchedRecord task=1 kind=start side=record
TASK-WF-plan05GatewayHel-20261226-051104: sessions=1 helpers=151 UnmatchedRecord task=1 kind=start side=record
TASK-WF-buildPart03OfThe-20261226-044505: sessions=1 helpers=160 UnmatchedRecord task=1 kind=start side=record
TASK-WF-issue1765Part05S-20261226-042249: sessions=1 helpers=244 UnmatchedRecord task=1 kind=start side=record
TASK-WF-issueSummary-20261226-040902: sessions=1 helpers=17 rows: ok kinds=task:1,round:1,review:2,outside:1,other:1,totals_check:1,client_starts:0 package=58,5747493,191172,29031 other=69895,46129495,2745097,266883 merged=69953,51876988,2936269,295914 match=none incomplete=False
tried=5 ok=1 rejected=UnmatchedRecord:4 no_session_files=0 left_out=53 left_out_read_errors=0
