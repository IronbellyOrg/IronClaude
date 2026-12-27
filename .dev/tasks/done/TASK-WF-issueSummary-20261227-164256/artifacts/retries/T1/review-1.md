f581af499363b602a6962b4460012033327c13ab 2bc4b52a22c7a896fc86355c36d8d3662fac3a35
T1.AC1 met src/superclaude/pm_agent/self_check.py:131-136
T1.AC2 met src/superclaude/pm_agent/self_check.py:136
T1.AC3 met tests/unit/test_self_check.py:65-80
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/pm_agent/self_check.py:67 anchor="Return False when the output reports failures (a non-zero count of failures or errors" chk=n,n,n,y family=failure-detection-gaps fix=match "2 tests failed", "failures=1", "1 failing" first=A1 origin=new: counts written other ways are accepted as passing
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/pm_agent/self_check.py:67 anchor="or a cross mark), before looking for a passing indicator" chk=n,n,n,y family=failure-detection-gaps fix=add U+2715 and U+2716 first=A1 origin=new: two common cross marks are missed
