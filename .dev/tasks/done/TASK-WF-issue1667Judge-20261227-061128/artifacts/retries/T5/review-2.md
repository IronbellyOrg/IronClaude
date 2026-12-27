415c3f0d7db3838d9d3f99e3b8385ce165c4ab47 d62bbd9204c47e94f7331a1a63be4c379e120a6b
F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F2.1 resolved
F2.2 resolved
- T5.AC1 met: `judge.py:372-383`, `judge.py:512-513`; `tests/test_judge_broken.py:15-19`
- T5.AC2 met: `judge.py:512`, `judge.py:516-517`; `tests/test_judge_broken.py:28-31`
- T5.AC3 met: `judge.py:382-383`; `tests/test_judge_broken.py:34-39`
- T5.AC4 met: `judge.py:440-446`, `judge.py:551-553`; `tests/test_judge_broken.py:42-51`; `tests/judge_runs/runner-crash-no-run/_remove.txt:1`
- T5.AC5 met: `judge.py:493`, `judge.py:514-515`; `tests/test_judge_broken.py:54-56`
- T5.AC6 met: `judge.py:403-410`; `tests/test_judge_broken.py:59-62`
- T5.AC7 met: `judge.py:390-392`, `judge.py:411-412`; `tests/judge_runs/outage-near/streams/3-build.jsonl:2`
- T5.AC8 met: `judge.py:395-400`, `judge.py:413-414`; `tests/judge_runs/no-result-near/run.json:42-46`
- T5.AC9 met: `judge.py:541`; `tests/test_judge_broken.py:65-70`
- T5.AC10 met: `judge.py:429-433`; `tests/test_judge_broken.py:73-86`
- T5.AC11 met: `judge.py:418-437`; `tests/test_judge_broken.py:82-122`
- T5.AC12 met: `.dev/tasks/to-do/TASK-WF-issue1667Judge-20261227-052647/artifacts/t5-test.md:1-8` (the failing-first records are `t5-red.md` and `t5-red-a2.md` in the same folder)
F2.4 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/judge.py:516-519 anchor=.dev/eval-workspaces/exp-autonomy-suite/sandbox.py:298-304 chk=n,y,n,n family=false-null-reason fix=keep "no model was contacted" only when run["live"] is false; for a live run with no served id write "proxy.log holds no served model id"; word the grader reason as "no served id in proxy.log is claude-haiku-5-5"; assert the live-run reason text in test_served_models covers="A missing figure is `null` with its reason in `nulls`" first=A1 origin=late: A live run with no `proxy.log` records `served` as null because "no model was contacted", and `grader_model` because "the grader model was not served". Neither is known. The runner copies `proxy.log` after the sessions and streams and just before `links.json`, so an unfinished copy can leave saved sessions that show model use while the record says no model was contacted. The brief gives that reason only for a run that is not live.
F2.4 resolved
