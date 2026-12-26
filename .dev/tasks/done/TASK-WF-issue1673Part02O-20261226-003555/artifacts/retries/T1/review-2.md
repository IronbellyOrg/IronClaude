start=0e9be9c8464e14224af8001b77531a42e1af130f tree=faa9c6774577f0c452e16aa4f2e5c4d60dd35ab3 review=r2-1
F1.1 resolved
T1.AC1 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:75-92, .dev/eval-workspaces/exp-claim-preflight/collect.py:112-116
T1.AC2 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:95-103, .dev/eval-workspaces/exp-claim-preflight/collect.py:110-111
T1.AC3 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:106-128, .dev/eval-workspaces/exp-claim-preflight/collect.py:117-122
T1.AC4 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:157-177, .dev/eval-workspaces/exp-claim-preflight/collect.py:233-238
T1.AC5 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:180-225, .dev/eval-workspaces/exp-claim-preflight/collect.py:246-250
T1.AC6 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:259-272, .dev/eval-workspaces/exp-claim-preflight/collect.py:217-219
T1.AC7 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:298-316, .dev/eval-workspaces/exp-claim-preflight/collect.py:225-237
T1.AC8 met: ./artifacts/t1-red.log:441, ./artifacts/t1-green.log:2
T1.AC9 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:11-17, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:338-349
F2.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:282 anchor="a reply that lacks a field the parser needs counts as a failed read" chk=n,n,n,y family=readback-shown-complete fix=in the `except` branch of `load_read`, when the stored state is `complete`, set the result's state to `failed` with a fixed reason word before the `break`, and add one test that damages a saved page covers="a reply that lacks a field the parser needs counts as a failed read" first=A1 origin=late: When the function that reads a saved folder back (`load_read`) cannot parse a saved page, or the page lacks a needed field, it stops silently and keeps the stored state `complete`, so it returns a shorter or empty list marked complete. I reproduced this: after damaging the one saved page, the result was `complete`, reason `ok`, items `[]`. This can happen if the parser's field names change after the first real run and older saved replies are read again. The task text also says such a list is returned "never as a shorter or empty complete list".
F1.1 resolved (r2-2)
F2.1 resolved (r2-2)
