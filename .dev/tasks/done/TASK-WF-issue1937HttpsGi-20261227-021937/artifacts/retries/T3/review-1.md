d56ec46f6191ae07b1eeb76860470252e42415c1 cf7d3b27c6b8cda007d86ed073e199c095f2af36
No earlier blocking findings to mark (first review).

T3.AC1 met: `tests/skills/test_workflow_remediation.py:2884` (count 3 with the item, then 1, one line, item once); code at `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1045` and `:1056`. Red run in `.dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-021937/artifacts/t3-red.md:91`.
T3.AC2 met: `tests/skills/test_workflow_remediation.py:2896` (before 0 at :2901, place with stated 3 at :2907, final bad line at :2909, `--reviews-only` prints 1 at :2913, mark at :2917); flag at `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1767` and `:2483`.
T3.AC3 met: `tests/skills/test_workflow_remediation.py:2922` (no id and unreadable 2 at :2927; both older items kept byte for byte and the new item added at :2930).
T3.AC4 met: `tests/skills/test_workflow_remediation.py:2933` (three shapes; the printed number is passed to mark at :2946 and read back at :2947).
T3.AC5 met: `tests/skills/test_workflow_remediation.py:2951` (no key, `unresolved: []`, block list; key once at :2958); edit path at `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:479`.
T3.AC6 met: `tests/skills/test_workflow_remediation.py:2963` (alone, no digest at :2967; combined call, each key once at :2990).
T3.AC7 met: `tests/skills/test_workflow_remediation.py:2995` (0 and no item at :2999; `-1` and `many` give exit 2 and unchanged bytes at :3002-3003); type at `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2469`.
T3.AC8 met: `tests/skills/test_workflow_remediation.py:3010`; minimal contract base at `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1050`.
T3.AC9 met in outcome: `tests/skills/test_workflow_remediation.py:3021` and `:3031`; see F1.1 for how the first pin was written.
T3.AC10 met: I ran `uv run pytest tests/skills/test_workflow_remediation.py -q -p no:cacheprovider` and saw 383 passed; the suite is at `tests/skills/test_workflow_remediation.py:2884`.
T3.AC11 met: `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:2436` (the `mark` parser reads only its arguments, no runtime id).

F1.1 sev=blocking trigger=B4 ac=T3.AC9 at=tests/skills/test_workflow_remediation.py:3025 anchor="A test this plan calls a \"pin\" already passes and is added to hold existing behaviour; it is not shown failing." chk=n,n,n,y family=pin-shown-failing fix=seed the fixture contract with the line `medium_unreadable: 2` (and the item if wanted) instead of calling `rm.mark(pkg, medium_unreadable=2)`, so the pin runs against the unchanged code covers="Pin: a `mark` call without the option writes no `medium_unreadable` line and leaves an existing one unchanged" first=A1 origin=new: the pin test sets up its existing line through the new argument, so it could not pass before the code change; `.dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-021937/artifacts/t3-red.md:103` lists it as FAILED. The behaviour it holds is correct today.
F1.2 sev=minor trigger=none ac=T3.AC1 at=.dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-021937/artifacts/t3-green.md:3 anchor="Evidence `./artifacts/t3-red.md` and `./artifacts/t3-green.md`" chk=n,n,n,n family=evidence-name fix=none needed; the passing run is in `t3-green-2.md` first=A1 origin=new: the file the criterion names records a failing run (1 failed, 382 passed), caused by a test helper that cannot read a key name with digits. The passing run is `.dev/tasks/to-do/TASK-WF-issue1937HttpsGi-20261227-021937/artifacts/t3-green-2.md:8` (383 passed), and my own run matches it.

Parent Read-back of F1.1: the anchor is byte-present in the plan Constraints (plan line 25), so the constraint answer stands and the finding blocks.

F1.1 resolved (re-review r1-2: pin test seeds its contract as text; ./artifacts/t3-pins-on-start.md:8, ./artifacts/t3-green-3.md:8)
