13a3f11c4042721bc8f61bfb5aa885be73ca1070 tree=21ed2477cafc1795c87166a4ea4d21cbb9c7785f
T9.AC1 unmet .dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log:77 the saved pytest run ends with 1 failed and rc=1; the clean result exists only in a separate rerun of one file.
T9.AC2 met .dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/diff-stat.txt:1-6
T9.AC3 met .dev/issues/1379/progress.md:15-17; pr-body.md has the required sections
F1.1 sev=blocking trigger=B1 ac=T9.AC1 at=.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log:77 anchor="shows the pytest run with no failure" chk=y,n,n,n family=gate-run-has-failure fix=re-run the whole gate with XDG_CONFIG_HOME pointing at an empty directory and save that run in final-gate.log first=start origin=new: the saved gate pytest run ends with 1 failed (rc=1); the no-failure result exists only in a separate rerun of one test file.
