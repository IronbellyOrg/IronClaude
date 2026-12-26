start=35c6a4f3531bce11b864c61da3b07f266c4220e8 tree=2e9ee1babd7d54beba76abdf877f2febe20aca42 review=r2-2
F1.1 resolved
F2.1 resolved
F2.2 resolved
T6.AC1 unmet (F3.1): .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1802
T6.AC2 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1865
T6.AC3 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1895
T6.AC4 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1937
T6.AC5 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:1957
T6.AC6 met: .dev/eval-workspaces/exp-claim-preflight/collect.py:1
T6.AC7 met: T6.AC7@./artifacts/t6-green.log:5
F3.1 sev=blocking trigger=B4 ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:1360 anchor="each related pull request with its text, times, state and branch" chk=n,n,n,y family=reader-failed-timeline-silent-loss fix=When "timeline" is in the case's `read_failed`, say in Block 4 that the timeline read counts as failed and a pull request it mentions may be absent, say in Block 1 that T is the comment time because of that failed read, and add a test for both. covers="each related pull request with its text, times, state and branch" first=A2 origin=late: Since this change, one comment without its body or creation time fails the whole timeline read, which drops every pull request found only through a timeline mention. A temporary-folder run of `derive` with one comment lacking `body` removed pull request #77 from Block 4 with no note there, and moved T in Block 1 from the assignment time 09:55 to the comment time 10:00, also with no note. Block 3 only says that an event below may be incomplete, so a reader would take it that #77 does not exist. The made-up replies can trigger this; whether real GitHub replies ever lack these fields is not checked.
