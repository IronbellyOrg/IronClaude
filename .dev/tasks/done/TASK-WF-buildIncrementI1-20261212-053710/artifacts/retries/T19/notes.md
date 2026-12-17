5565f1e82f1f1e9e48a3fd59ab42eb1b6834483e
A1 r1-1 F1.3 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:140 ac=scope n,n,n,n MAP-9 never compares the gate rows of PLAN.md section 11 with the stories (only the map and the cards)
A1 r1-1 F1.4 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:309 ac=scope n,n,n,n MAP-25 does not tie each task_merges entry to its host's merged_from or each task's stories to its person and feature
A1 r1-1 F1.5 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:349 ac=scope n,n,n,n MAP-26 lets any feature ruling excuse a theme entirely
A1 r1-1 F1.6 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:103 ac=scope n,n,n,n MAP-7 flags every line that holds the moved story's reference, so the old owner's own dependent row can fail it
A1 r1-1 F1.7 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:879 ac=T19.AC2 n,n,n,n a truncated plan/map.json raises an uncaught JSONDecodeError in check map and build map
A1 r1-1 F1.8 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:280 ac=scope n,n,n,n MAP-22 is a substring test
A1 r1-1 F1.9 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:226 ac=scope n,n,n,n MAP-16 skips a table row by the prefix | Feature
A1 r1-1 F1.10 note tests/skills/iteration_plan/test_map.py:417 ac=T19.AC1 n,n,n,n ids() cannot tell a detection from a check that could not read the map; text_lines and lane_of are unused
A2 r2-1 F2.3 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:280 ac=scope n,n,n,n MAP-22 is a plain substring test and would match a short branch role name inside ordinary words
A2 r2-1 F2.4 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:365 ac=scope n,n,n,n MAP-26 skips a theme moved by a feature ruling without comparing the ruling's value
A2 r2-1 F2.5 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py:140 ac=scope n,n,n,n MAP-9 does not flag a gate row in PLAN.md section 11 for a story outside the plan
A3 r2-2 note: the clean replay of the AC2 test feeds clean_map() through a patched loader; the real loader is covered by the Task 18 loader test, not by a recorded replay
