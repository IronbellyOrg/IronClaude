start=aa4b874ab99fc077471cc1a04ec9b88bcc264d32 tree=868b358d8f7507c3b371085b05a8c61bffda053a review=r3-1
F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 resolved
F2.2 resolved
T3.AC1 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:702-711, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:753-777
T3.AC2 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:641, .dev/eval-workspaces/exp-claim-preflight/collect.py:724, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:841-854
T3.AC3 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:728-751, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:873-908
T3.AC4 met: T3.AC4@./artifacts/t3-red.log:588, T3.AC4@./artifacts/t3-green.log:4
F3.1 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:627 anchor="a trailing line number is stripped first" chk=n,n,n,n family=path-cleaning fix=Also split words on curly quotes, the long dash and the single ellipsis character, and add a test first=A3 origin=new: Curly quotes, a long dash or an ellipsis character stay stuck to a path, so such a path cannot match a changed file. The task does not say how to handle this punctuation.
F3.2 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:630 anchor="web addresses are ignored" chk=n,n,n,n family=path-cleaning fix=If wanted, also treat localhost and a number-only host with a port as a web address first=A3 origin=new: localhost:8080/api/v1, 127.0.0.1:8000/health and example.co.uk/a/b are returned as file paths. These strings cannot match a changed file.
F3.3 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:671 anchor="a path counts only when it contains a slash" chk=n,n,n,n family=path-cleaning fix=None needed unless real issues use this form first=A3 origin=new: In **Files in src/cli/** the closing bold marks are read as a wildcard, so no path is returned. The comment on line 671 states this choice.
