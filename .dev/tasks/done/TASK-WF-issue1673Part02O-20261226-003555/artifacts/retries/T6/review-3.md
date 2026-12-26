start=35c6a4f3531bce11b864c61da3b07f266c4220e8 tree=6e349c976cbac4714368108356debba8f8094f66 review=r3-1
F1.1 resolved
F2.1 resolved
F2.2 resolved
F3.1 resolved
T6.AC1 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:1155, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1802
T6.AC2 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:960, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1865
T6.AC3 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:1080, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1895
T6.AC4 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:1237, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1937
T6.AC5 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:1236, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1957
T6.AC6 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:1
T6.AC7 met: T6.AC7@./artifacts/t6-red.log:126, T6.AC7@./artifacts/t6-green.log:5
F4.1 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:1062 anchor=.dev/eval-workspaces/exp-claim-preflight/collect.py:1063 chk=n,n,n,n family=reader-missing-repo-text fix=When a mention has no repository name, print "an unnamed repository" instead of the empty value. covers="a reply that lacks a field the parser needs counts as a failed read" first=A3 origin=late: When a timeline mention has no repository name, Block 3 (the timeline part of the reader file) prints "by pull request None#77". The read is correctly counted as failed and the block says so, so only the wording is wrong.
