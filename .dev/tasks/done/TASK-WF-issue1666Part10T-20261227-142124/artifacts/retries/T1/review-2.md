fffb06672fdaf97541d59a167c7e4bd4d2c0e3c8 a672bf63c4516480ac09e36b58a600edfef0b1c1
T1.AC1 to AC6 met.

F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F1.5 open
F2.1 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/result.py:389 anchor=.dev/tasks/done/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md:46 chk=n,y,n,n family=false-limit fix=Say the cause was looked into on three sessions and stayed unexplained. first=A2 origin=new: The file said the cause was not examined, which is false.
F2.2 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/result.py:378 anchor=.dev/tasks/done/TASK-WF-recorderWalk-20261227-103651/artifacts/freeze.md:791 chk=n,y,n,n family=named-file-count fix=Count distinct file names. first=A2 origin=new: Files in both freeze records were counted twice.
F2.3 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/result.py:329 anchor=.dev/tasks/done/TASK-WF-recorderWalk-20261227-103651/artifacts/walk.md:32 chk=n,n,n,n family=recent-wording fix=Add helper files. first=A2 origin=new: The reason left out helper files.
F2.4 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/result.py:286 anchor="one row per case" chk=n,n,n,n family=case-layout fix=none first=A2 origin=new: A package has four token rows and a time row.
F2.5 sev=minor trigger=none ac=T1.AC2 at=.dev/eval-workspaces/exp-cost-recording/tests/test_result.py:31 anchor="With a round and a review present" chk=n,n,n,n family=seconds-wiring fix=optional first=A2 origin=new: The task-rows rule is tested on hand-made rows only.

Re-review of the in-place fix (reviewed tree 33ea5c4debef6af62aa66c6c2a17ca57ef1d2fed):
F2.1 resolved
F2.2 resolved
F1.5 open
F3.1 sev=blocking trigger=B2 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/result.py:390 anchor=.dev/tasks/done/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md:112 chk=n,y,n,n family=false-limit fix=Say every gap stayed unexplained; if compaction is mentioned, say that call is not saved in the file and that whether the client's total counts it is not shown. first=A2 origin=fix-induced: The file would say part of the cause is known.
F3.2 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/tests/test_result.py:111 anchor="test every content item of the result file" chk=n,n,n,y family=test-content fix=Assert the quoted 1% line under its heading and the sentence that cached reads dominate the summed figure. first=A1 origin=late: What remains of F1.5.
