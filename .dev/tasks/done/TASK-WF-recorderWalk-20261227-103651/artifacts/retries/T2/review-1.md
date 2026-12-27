484cb6c5a665896288a71e4fec6aaa939cb7ae7d e1674e891cccc8b2c39ac8886b9243346efb4239
T2.AC1 to T2.AC5 marked met; the confirmed blockers below have ac=scope.

F1.1 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py:150 anchor="It writes the verdict file" chk=y,n,n,n family=spent-without-verdict fix=Create the verdict file exclusively before the marker; remove it if the marker cannot be created; test a missing parent folder. first=A1 origin=new: An unwritable verdict path spends the one scoring with no verdict file.
F1.2 sev=blocking trigger=B1 ac=scope at=.dev/eval-workspaces/exp-cost-recording/expcost/verdict.py:67 anchor="if that check fails the verdict is FAIL (R3)" chk=y,n,n,n family=spent-without-verdict fix=Count a missing or unreadable file as a difference; test deleting walk.json while judging. first=A1 origin=new: A file removed during scoring raises instead of giving FAIL.
F1.1 resolved
F1.2 resolved
