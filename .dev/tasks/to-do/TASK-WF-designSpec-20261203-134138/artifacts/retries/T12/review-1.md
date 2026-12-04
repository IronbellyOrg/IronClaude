2ba8d5b764535a5610f87b0cff07c113276aa47e tree=25d981eb97c1778064d29fd3a3be81f49d98ff9d
T12.AC1 met T12.AC1@tests/observe/test_sweep_labels.py:98
T12.AC2 met T12.AC2@tests/observe/test_sweep_labels.py:160
T12.AC3 met T12.AC3@tests/observe/test_sweep_labels.py:193
T12.AC4 unmet (F1.1) T12.AC4@src/superclaude/cli/observe/view.py:530
T12.AC5 met T12.AC5@tests/observe/test_sweep_labels.py:223
T12.AC6 met T12.AC6@tests/observe/test_sweep_labels.py:251
F1.1 sev=blocking trigger=B1 ac=T12.AC4 at=src/superclaude/cli/observe/view.py:530 anchor=the Run set the observer shows equals the scope.runs recorded in that last good read chk=y,n,n,n family=runset-equality fix=compare the shown Run set for equality with set(last.scope_runs) and change the test first=A1 origin=new: the code keeps the last good whenever every shown Run is in scope_runs (subset); the plan says the sets must be equal.
