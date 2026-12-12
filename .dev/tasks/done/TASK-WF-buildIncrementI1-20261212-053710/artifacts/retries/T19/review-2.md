5565f1e82f1f1e9e48a3fd59ab42eb1b6834483e tree=0e9709700849bf76e0fe9f53684434160078fcae
AC marks (reviewer): T19.AC1 met (test_map.py); T19.AC2 met (test_map.py).
F1.1 resolved
F1.2 resolved
F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:320-346 anchor="each merged task named in its host's `merged_from` and no other" chk=n,n,n,y family=map25-merged-from first=A2 origin=new: map_25 does not tie task_merges to the hosts' merged_from in both directions, nor each story to its task's person and feature
F2.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:172 anchor="every other assignee of a story stays unless an approved `assignee-remove` ruling names it" chk=n,n,n,y family=map12-dv13-unruled-remove first=A2 origin=new: map_12 reads removals from the map's own writes, so a planned removal with no approved ruling passes
F2.1 resolved
F2.2 resolved
