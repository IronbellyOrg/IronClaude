start=9fcc200e25f0aa4201a8e563c282f59f752aa94b tree=3958097f014c1d6ae707094f21113e3786fe4443 review=r1-1
T7.AC1 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2191, .dev/eval-workspaces/exp-claim-preflight/collect.py:1691
T7.AC2 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2230, .dev/eval-workspaces/exp-claim-preflight/collect.py:1518
T7.AC3 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2250, .dev/eval-workspaces/exp-claim-preflight/collect.py:1573
T7.AC4 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2265, .dev/eval-workspaces/exp-claim-preflight/collect.py:1594
T7.AC5 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2290, .dev/eval-workspaces/exp-claim-preflight/collect.py:1614
T7.AC6 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2312, .dev/eval-workspaces/exp-claim-preflight/collect.py:1624
T7.AC7 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2343, .dev/eval-workspaces/exp-claim-preflight/collect.py:1627
T7.AC8 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2371, .dev/eval-workspaces/exp-claim-preflight/collect.py:1702
T7.AC9 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2398, .dev/eval-workspaces/exp-claim-preflight/collect.py:1655
T7.AC10 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:2483, .dev/eval-workspaces/exp-claim-preflight/collect.py:1705
T7.AC11 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:1
T7.AC12 met: T7.AC12@./artifacts/t7-red.log:91, T7.AC12@./artifacts/t7-green.log:5
F1.1 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:1610 anchor=.dev/eval-workspaces/exp-claim-preflight/collect.py:1610 chk=n,n,n,n family=blocker-reads fix=read the blocking issues named by whichever of the two sources was read successfully first=A1 origin=new: When the issue's timeline or today's blocker list fails to read, round1 reads none of the blocking issues named by the other one. No output changes, because derive already marks that case's blockers as unreadable.
F1.2 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:1571 anchor=.dev/eval-workspaces/exp-claim-preflight/collect.py:37 chk=n,n,n,n family=comment-page-limit fix=before part 03 (the first real collection), count the pages of the real comment list and raise the limit or read in date ranges if needed first=A1 origin=new: round1 stops on every run if the comments since 2026-11-04 exceed 50 pages of 100. I did not check the real count, because the session's guard blocked the read.
