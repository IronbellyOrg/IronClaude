f3b547a1f1833f8f520e703796f91a2c63ad8ad5 dd745dde8b6c4729a53cac2e6378910142dba286
T3.AC1 unmet (F1.1): shadow-runs-fates.md:9-21 (13 rows, allowed fates); row 8 line 16 has no named evidence commit or path list
T3.AC2 met: shadow-runs-fates.md:77-114 (34 missing paths by name), :27-72 (differing notes)
T3.AC3 unmet (F3.1): deletion-after.txt:417-433 vs deletion-before.txt:1-419
F1.1 sev=blocking trigger=B1 ac=T3.AC1 at=.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/shadow-runs-fates.md:16 anchor="a named evidence commit or path list" chk=y,n,n,n family=fate-evidence fix=name the integration commit or blob that carries the row's content first=A1 origin=new: row 8 (80f8f73fa) evidence cell names no commit or path
F3.1 sev=blocking trigger=B1 ac=T3.AC3 at=.dev/tasks/to-do/TASK-WF-implementIssue99-20261202-040829/artifacts/deletion-after.txt:417-433 anchor="match" chk=y,n,n,n family=deletion-check fix=verify the cause of the three differences and compare the refs this task could touch first=A1 origin=new: git worktree list and git branch -a no longer equal deletion-before.txt (three differences from other sessions, cause unverified)
