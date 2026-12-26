start=0e9be9c8464e14224af8001b77531a42e1af130f tree=3bd753dadfaebd68e2916a7613bc6d4593cd81ac review=r1-1
T1.AC1 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:112-116, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:75-92
T1.AC2 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:110-111, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:95-103
T1.AC3 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:117-122, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:106-128
T1.AC4 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:229-235, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:157-177
T1.AC5 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:240-247, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:180-225
T1.AC6 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:213-216, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:259-272
T1.AC7 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:222-228, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:298-316
T1.AC8 met: ./artifacts/t1-red.log:441, ./artifacts/t1-green.log:2
T1.AC9 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:11-17, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:338-349
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:184 anchor="each field name is read in one place" chk=n,n,n,y family=field-read-twice fix=add one small helper that raises when the GraphQL reply has `errors` and otherwise returns `data`, and call it from both `_page_items` and `_single_value` covers="each field name is read in one place" first=A1 origin=new: The GitHub reply fields `errors` and `data` are each read in two places (lines 165 and 167, then 184 and 186). If the first real run shows a different field name, it has to be changed twice.
F1.2 sev=minor trigger=none ac=T1.AC6 at=.dev/eval-workspaces/exp-claim-preflight/collect.py:279 anchor=none chk=n,n,n,n family=readback-partial-complete fix=set `state="failed"` and a fixed reason before the `break` first=A1 origin=new: If a saved page's reply can no longer be parsed, the read-back helper returns a shorter list still marked `complete`. The normal read path cannot produce this, so it takes a damaged or hand-edited file.
