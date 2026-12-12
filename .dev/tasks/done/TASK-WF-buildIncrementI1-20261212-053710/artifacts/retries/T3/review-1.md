c34b3605e0be484630cf86305ff58db39fd5e2f7 tree=f2ef3f15f7c9417243b2dcda5eef5eaf0158ffcf
AC marks (reviewer): T3.AC1 met (keys.py, test_keys.py); T3.AC2 met (branches.py:71-83,107-121, test_branches.py); T3.AC3 unmet (F1.1).
F1.1 sev=blocking trigger=B1 ac=T3.AC3 at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/render.py:55 anchor="render.py has a function that rejects an em dash and a bare issue number" chk=y,n,n,n family=render-bare-number-window first=start origin=new: problems() judges a number against a window, so a bare number beside a good reference passes
