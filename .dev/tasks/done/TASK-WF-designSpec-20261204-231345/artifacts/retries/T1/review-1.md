f630407135116da8f9720b2fde15a3aeffd1700e header tree=5686c62760775a1abaa9d4749135a92bea8be1f7
T1.AC1 met tests/paid/timing.py:254-357 tests/paid/test_harness.py:93-106
T1.AC2 met tests/paid/test_harness.py:121-161
T1.AC3 met tests/paid/timing.py:316-318
T1.AC4 met tests/paid/test_harness.py
F1.1 sev=blocking trigger=B2 ac=scope at=tests/paid/timing.py:289 anchor=tests/paid/timing.py:255 ("never raises") chk=amiss:n,false:y,harm:n,constraint:n family=never-raises-malformed-shape fix=guard both lookups first=A1 origin=new: docstring and brief say never raises, but a list tool_use_id (TypeError) or a non-dict input (AttributeError) raises
F1.2 sev=note trigger=none ac=scope at=tests/paid/timing.py:258 anchor=.dev/tasks/to-do/TASK-WF-designSpec-20261204-231345/source.md:396 chk=amiss:n,false:n,harm:n,constraint:n family=missing-file-scan fix=return CheckScan() or align the source row first=A1 origin=new: a missing transcript returns unparsed_results=1, the source row says an empty scan
