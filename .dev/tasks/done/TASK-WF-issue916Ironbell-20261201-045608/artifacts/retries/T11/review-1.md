2fe4189b028f3f8dc5e88c68de4fd162db4d8d86 tree=0c756a05bb5fdb9f3337fb097352311872b76cb7
T11.AC1 unmet F1.1 .dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest.log:6
T11.AC2 met .dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-stage.log:2-3
T11.AC3 met .dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-stage.log:4-6
F1.1 sev=blocking trigger=B1 ac=T11.AC1 at=.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest.log:6 anchor="the pytest run reports zero failures" chk=amiss:y,false:n,harm:n,constraint:n family=ac1-pytest-failure fix=run the exact AC command in a clean environment (empty XDG_CONFIG_HOME) and record that run first=start origin=new: the recorded pytest run shows 1 failed; the cause is the machine-wide git ignore, not this diff
