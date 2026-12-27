a4953a948db31cd28b5d04982f83eb11e5483f94 tree=none
T4.AC1 unmet common.py:52, common.py:56 (F1.1, F1.2); T4.AC2 to AC6 met common.py:34-83
F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=.dev/eval-workspaces/exp-proof-checks/common.py:56 anchor="makes `verify` raise and name the file" chk=y,n,n,n family=verify-names-file fix=compare recorded files before reading the rule file first=A1 origin=unknown: a broken or redirected rule file is not named
F1.2 sev=blocking trigger=B1 ac=T4.AC1 at=.dev/eval-workspaces/exp-proof-checks/common.py:52 anchor="deleting a listed file" chk=y,n,n,n family=verify-names-file fix=name the recorded files when the folder empties first=A1 origin=unknown: deleting the only check file names no file
F1.3 sev=minor trigger=none ac=T4.AC6 at=.dev/eval-workspaces/exp-proof-checks/common.py:43 anchor=none chk=n,n,n,n family=version-probe fix=none first=A1 origin=unknown: a failing version call records its error line
