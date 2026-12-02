47b602cacb74eb7c95eb63dc1e5bed7f87d8b781 85c27c2e77d8027f5fda9327b3ce8b887ecf6943
T4.AC1 unmet: .dev/issues/761/gap-coverage-761.draft.md:560 and .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/evidence-891.md:25; finding F2.1
T4.AC2 unmet: .dev/issues/761/gap-coverage-761.draft.md:597, :598, :608, :1226, :1236, :1241, :1245; finding F2.1
T4.AC3 unmet: .dev/issues/761/gap-coverage-761.draft.md:474, :575, :1119, :1210; finding F2.1
T4.AC4 unmet: .dev/issues/761/gap-coverage-761.draft.md:2035-2037; finding F2.1
T4.AC5 unmet: .dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts/draft-hashes.txt:19; finding F2.1
F1.1 resolved
F1.2 resolved
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/issues/761/gap-coverage-761.draft.md:294 anchor="escape any pipe character inside a table cell as `\|`" chk=n,n,n,y family=register-pipe-escape fix=in row S-265 write the fix-pass grep pattern as 'A5\|not-authorized\|amendment' so the row has 10 cell pipes like the register header (:28) covers="every edited or added register row keeps the register header's cell count" first=A2 origin=fix-induced: the fix pass added git grep -n -i -E 'A5|not-authorized|amendment' to the S-265 note with two unescaped pipes; the row has 16 pipes against the header's 10
