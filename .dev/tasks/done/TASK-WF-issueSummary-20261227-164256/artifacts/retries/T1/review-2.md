f581af499363b602a6962b4460012033327c13ab tree=see-repair-file
F1.1 resolved
F1.2 resolved
F1.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/pm_agent/self_check.py:67 anchor="a zero count such as `0 failed, 0 errors` is not a failure" chk=n,n,n,y family=zero-count-misread fix=spaces only between number and word, skip a zero value after the word first=A2 origin=fix-induced: a clean run that lists zero failures is rejected
F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/pm_agent/self_check.py:67 anchor="Return False when the output reports failures (a non-zero count of failures or errors" chk=n,n,n,y family=failure-detection-gaps fix=allow up to two words between number and failure word first=A1 origin=late: other nouns before the failure word are accepted as passing
