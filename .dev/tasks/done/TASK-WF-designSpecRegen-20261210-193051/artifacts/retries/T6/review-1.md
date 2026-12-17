start=18cea67617b1ad9b325529d34b9999a9d1567bf8 tree=82a99c487d562713669c8923da09b8644010f6e3
T6.AC1 met .dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md:118-124
T6.AC2 met .dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md:128
T6.AC3 met .dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md:130
T6.AC4 met .dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/artifacts/evidence/real-traffic-record-20261210.md:120,122,124
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/observe/parse.py:557-558 anchor="raw.get(\"type\") != QUESTION_TYPE" chk=n,y,n,n family=crit-b-filter-claim fix=Narrow the :34 row: the run showed the 100-row cap on a questions-only Run, not a server-side type filter or cap-after-filter; or take a direct check --all --types question read in the steady Run. first=A1 origin=new: The :34 row claims "confirmed by this run" from the R3 observe read, but the observer itself drops non-question rows, so the server filter is not shown.
