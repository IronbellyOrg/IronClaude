b06213c2a02c145b155fbc268ec0bc53321c6216 tree=f7503269e62198a7b0c5425fd1f1e9f283daf411
T8.AC1: met T8.AC1@docs/designs/sc-release-testing.md:290-325
T8.AC2: unmet T8.AC2@docs/designs/sc-release-testing.md:305-323 findings=F1.1,F1.2,F1.3
T8.AC3: met T8.AC3@tests/skills/test_release_testing_step_files.py
T8.AC4: met T8.AC4@docs/designs/sc-release-testing.md:290-325
F1.1 sev=blocking trigger=B2 ac=T8.AC2 at=docs/designs/sc-release-testing.md:305 anchor=".dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t4-session-method.md:63 'The cause was not proven'" chk=n,y,n,n family=overclaim first=A1 origin=new: the self-update cause is stated as fact
F1.2 sev=blocking trigger=B2 ac=T8.AC2 at=docs/designs/sc-release-testing.md:305 anchor=".dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t2-pairing.md:47 'whether theme was needed at all was not tested'" chk=n,y,n,n family=overclaim first=A1 origin=new: the first-run fix names two keys; the working proof also had theme set
F1.3 sev=blocking trigger=B2 ac=T8.AC2 at=docs/designs/sc-release-testing.md:323-325 anchor=".dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t7-load-update.md (the as-written per-file run with shim writes refused: 1)" chk=n,y,n,y family=a5-result-exactness first=A1 origin=new: the A5 Part 3 result is written loosely (which run, which setup)
F1.4 sev=blocking trigger=B4 ac=scope at=docs/designs/sc-release-testing.md:315 anchor="Operator instruction (c): 'show that the session is a live interactive Claude Code, not headless, started through ccsession-orca, otherwise use the terminal surface'" chk=n,n,n,y family=surface-proof first=A1 origin=new: the positive facts for the terminal surface are not in the text
F1.5 sev=minor trigger=none ac=T8.AC2 at=docs/designs/sc-release-testing.md:309 chk=n,n,n,n family=overclaim first=A1 origin=new: the machine-restart limit and the session outliving are not marked as inferred or untested
