start=4517009d33b1ae7aac5ecc1abfb9b8ff00330828 tree=a8168e2e6fba45c998ba8714087e7f7b7a78f160 review=r4-1
F1.1 resolved
F2.1 resolved
F2.2 resolved
F3.1 resolved
T2.AC1 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:404-437, .dev/eval-workspaces/exp-claim-preflight/collect.py:540-551
T2.AC2 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:440, .dev/eval-workspaces/exp-claim-preflight/collect.py:529-560
T2.AC3 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:453
T2.AC4 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:464, .dev/eval-workspaces/exp-claim-preflight/collect.py:516-518
T2.AC5 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:478-530, .dev/eval-workspaces/exp-claim-preflight/test_collect.py:605-618, .dev/eval-workspaces/exp-claim-preflight/collect.py:490-497
T2.AC6 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:621
T2.AC7 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:633, .dev/eval-workspaces/exp-claim-preflight/collect.py:567
T2.AC8 met: .dev/eval-workspaces/exp-claim-preflight/test_collect.py:676-737, .dev/eval-workspaces/exp-claim-preflight/collect.py:571-600
T2.AC9 met: T2.AC9@./artifacts/t2-red.log:552, T2.AC9@./artifacts/t2-green.log:3
F4.1 sev=minor trigger=none ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:405 anchor=.dev/eval-workspaces/exp-claim-preflight/collect.py:462 chk=n,y,n,n family=docstring-accuracy fix=Say "Yield every non-blank line that is neither in a fenced code block nor a fence", and at line 491 say "a fenced code block" instead of "a code block". first=A4 origin=fix-induced: the anchor is a path, not a quoted clause of the AC, the plan Constraints or the task text, so the one yes is not confirmed as blocking. The description of the function says it yields the lines that are neither in a fenced code block nor a fence, but a blank line outside any block is not yielded. The claim-comment result is not affected.
F4.2 sev=note trigger=none ac=scope at=.dev/eval-workspaces/exp-claim-preflight/collect.py:506 anchor="claim_comment_created" chk=n,n,n,n family=field-names fix=Return the value under claim_comment_created, or have the later task that writes the records rename it. first=A1 origin=late: The function that picks the first claim comment returns its creation time under created, while the task text and the frozen plan's case record call it claim_comment_created. The value itself is correct.
