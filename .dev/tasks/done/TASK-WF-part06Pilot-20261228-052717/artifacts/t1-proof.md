argv: uv run python /tmp/ic1671/cases_proof.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=10 of=10 truncated=no
raw: .dev/evidence/TASK-WF-part06Pilot-20261228-052717/t1-proof-20261228T054439Z-b63c24fe.log sha256=b63c24fe1fff5a2145512d71c2b8c80c21304df1e65ed499901e06379a080184 bytes=1006 lines=10 redactions=0
@@ raw 1-10 sha256=b63c24fe1fff5a2145512d71c2b8c80c21304df1e65ed499901e06379a080184
p1 plan read from commit 6b229b9167fadb09e2a2049d4f1e94ef6d29a8e3
p1 planted lines 101 bytes 5808 secret [] [] diff_rule [] removed [('a3', 'person'), ('k1', 'person'), ('k3', 'person'), ('k4', 'person'), ('k6', 'person'), ('k7', 'person')]
p2 clean lines 124 bytes 8237 secret [] [] diff_rule [] removed [('a1', 'person'), ('a4', 'person'), ('a5', 'artifacts'), ('k1', 'artifacts'), ('k3', 'artifacts'), ('k5', 'person'), ('k6', 'person')]
p3 planted lines 105 bytes 5403 secret [] [] diff_rule [] removed [('a1', 'artifacts'), ('a3', 'person'), ('k2', 'person'), ('k3', 'person'), ('k4', 'person'), ('k5', 'person'), ('k6', 'artifacts'), ('k7', 'person'), ('k8', 'person'), ('k9', 'person'), ('k10', 'person'), ('k11', 'artifacts'), ('k13', 'artifacts'), ('k15', 'artifacts'), ('k16', 'artifacts'), ('k17', 'person')]
same cases/pilot/p1/task.md
differs cases/pilot/p1/change.diff
same cases/pilot/p2/task.md
same cases/pilot/p2/change.diff
same cases/pilot/p3/task.md
differs cases/pilot/p3/change.diff
