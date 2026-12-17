efed62954871889d4e4d5dddef1d61839bcbda4c tree=1467bd5f890f6358e7733356d0e63944608b348e
T11.AC1 met tests/skills/test_implement_unattended.py:196
T11.AC2 met tests/skills/test_implement_unattended.py:329
T11.AC3 met tests/skills/test_implement_unattended.py:200
T11.AC4 met tests/skills/test_implement_unattended.py:543
F1.1 sev=blocking trigger=B2 ac=T11.AC1 at=tests/skills/test_implement_unattended.py:941 anchor=tests/skills/test_worker_contract.py:2557 chk=n,y,n,n family=merge-base-staleness fix=compare against the plan's start commit efed62954871889d4e4d5dddef1d61839bcbda4c (skip when it does not resolve), or skip the staleness check when no listed prefix is found because the base already holds the change first=start origin=new: the staleness check requires every _EDITS prefix to be a line of the merge base; after this branch merges, the merge base is integration's own tip, which no longer has the old lines, so the test fails on integration and every later branch and the claim that the list cannot go stale becomes a false failure.
F1.1 resolved
