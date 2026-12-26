6c9236c7f48b6b64cc6478e0d7ec8d51834ee4c9 332fe978ded12c05ab5b030807d47ade42ea5bf2
T2.AC1 is unmet (one new test has no saved failing run). T2.AC2, T2.AC3 and T2.AC4 are met. There are no earlier blocking findings, because this is the first review.

| AC | Mark | Citation |
|---|---|---|
| T2.AC1 | unmet (F1.1) | T2.AC1@tests/swarm/test_inv007_empty_pool.py:269. The saved failing run (`./artifacts/t2-fail.log:142`) covers only `tests/swarm/test_swarm_run_inputs.py`. The passing run is at `./artifacts/t2-pass.log:10`. |
| T2.AC2 | met | T2.AC2@.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/pr-notes.md:7, and `.dev/tasks/to-do/TASK-WF-subIssue1813OfIs-20261225-211119/artifacts/t2-swarm.log:57` |
| T2.AC3 | met | T2.AC3@src/superclaude/cli/swarm/commands.py:1797 (the resume path still requires `--output`, and the diff does not touch it) |
| T2.AC4 | met | T2.AC4@src/superclaude/cli/swarm/commands.py:1698 (`run_cmd` starts here, also at the start sha; the brief's line 1675 is out of date) |

F1.1 ac=T2.AC1 at=tests/swarm/test_inv007_empty_pool.py:269 anchor="The failing output and the passing output are saved under `./artifacts/`." chk=n,n,n,y family=fail-first-evidence fix=run this one test against `preflight.py` from the start sha and append the command and its failing output to `artifacts/t2-fail.log` covers="each new test is run before its code change and must fail for the reason the source gives": the new test `test_emit_env_missing_contract_keeps_spaces_of_the_folder_name` has no saved failing run. From reading the old code it would fail, because trimming removed the space at the end of the folder name, so only the required record is missing.

F1.2 ac=scope at=src/superclaude/cli/swarm/commands.py:2012 anchor=src/superclaude/cli/swarm/commands.py:1936 chk=n,y,n,n family=stale-comment fix=say the folder comes from `--output` or `output.dir`, and drop the "spec-only smoke path" clause: the unchanged comment at lines 2010 to 2013 still says only `--output` sets the folder and that a run without a folder is possible. The new check at line 1936 refuses every such run.

F1.3 ac=T2.AC1 at=tests/swarm/test_swarm_run_inputs.py:672 anchor=none chk=n,n,n,n family=test-coverage fix=also pass `None`, not only `""`: the background test named "no folder at all" sets `output.dir` to an empty string, so no background test covers a job with the key missing. From reading the code, that case is refused the same way.

The launch-level guard blocked my attempt to also send this with `SendMessage`, so this final message is the only copy. I ran no tests (read-only review).

F1.1 sev=blocking trigger=B4 ac=T2.AC1 at=tests/swarm/test_inv007_empty_pool.py:269 anchor="The failing output and the passing output are saved under `./artifacts/`." chk=n,n,n,y family=fail-first-evidence fix=run this one test against `preflight.py` from the start sha and append the command and its failing output to `artifacts/t2-fail.log` covers="each new test is run before its code change and must fail for the reason the source gives" first=A1 origin=new: the new test `test_emit_env_missing_contract_keeps_spaces_of_the_folder_name` has no saved failing run. From reading the old code it would fail, because trimming removed the space at the end of the folder name, so only the required record is missing.
F1.2 sev=note trigger=none ac=scope at=src/superclaude/cli/swarm/commands.py:2012 anchor=src/superclaude/cli/swarm/commands.py:1936 chk=n,y,n,n family=stale-comment fix=say the folder comes from `--output` or `output.dir`, and drop the "spec-only smoke path" clause first=start origin=inherited: the unchanged comment at lines 2010 to 2013 still says only `--output` sets the folder and that a run without a folder is possible. The new check at line 1936 refuses every such run.
F1.3 sev=minor trigger=none ac=T2.AC1 at=tests/swarm/test_swarm_run_inputs.py:672 anchor=none chk=n,n,n,n family=test-coverage fix=also pass `None`, not only `""` first=A1 origin=new: the background test named "no folder at all" sets `output.dir` to an empty string, so no background test covers a job with the key missing. From reading the code, that case is refused the same way.
