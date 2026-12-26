4853be811d31b337a2fac96499dbf402f54c5946 tree=e65ad19d22f8ad22fad43937c604f132d1243f20
T7.AC1 met: .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:33 (also :46, :53, :62, :68, :74, :80)
T7.AC2 met: .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:102 (the test calls `run.revised_copy` directly; `run_steps` uses that same function at .dev/eval-workspaces/exp-autonomy-suite/run.py:180)
T7.AC3 met: .dev/eval-workspaces/exp-autonomy-suite/tests/test_steps.py:130
T7.AC4 met: .dev/eval-workspaces/exp-autonomy-suite/run.py:1
T7.AC5 met: .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-151411/artifacts/t7-red.md:22 (collection error, exit code 2) and .dev/tasks/to-do/TASK-WF-plan01RunnerRege-20261226-151411/artifacts/t7-green.md:8 (18 passed)
F3.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/run.py:186 anchor="the runner puts that copy in place of the plan file under the plan's own file name and runs one second review" chk=n,n,n,y family=contract-check-crash fix=Before the copy at run.py:186, skip the copy when `revised == plan_file` (or catch `shutil.SameFileError`), and add one test whose review contract names the plan file itself as `stoprule.revised_copy`. covers="When review 1 is `blocked` and `stoprule.revised_copy` names a file, the runner puts that copy in place of the plan file under the plan's own file name and runs one second review" first=A1 origin=late: when a blocked review 1 names the plan file itself as its revised copy, `shutil.copyfile` raises `SameFileError`, which nothing catches. Reproduced with the fake `claude` (scenario `review-fail-once`, contract edited so `revised_copy` is the plan path): `run_job` raises, the job folder is removed, no `run.json` is written, and no second review starts. Reach: only a review that breaks its own protocol gets here, because the real review skill writes the revised copy to `<report-dir>/revised/<file name>` (src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md:80). It is the same kind of fault as F2.2: a contract value makes the run end with no record.
F1.1 resolved
F1.2 resolved
F2.1 resolved
F2.2 resolved
F3.1 resolved
