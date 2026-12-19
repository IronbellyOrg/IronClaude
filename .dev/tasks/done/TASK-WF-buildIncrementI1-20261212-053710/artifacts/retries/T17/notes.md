869f697f81c64f11e0af5163757ff4c659c81ab7
A1 r1-1 F2.1 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:80 ac=scope n,n,n,n assign indexes the card of every selected story, so a story without a card stops with a KeyError instead of a message
A1 r1-1 F3.1 minor tests/skills/iteration_plan/test_assign.py:205 ac=T17.AC1 n,n,n,n the needs=security light case passes because sam lacks the capability, not because of the exclude tag
A1 r1-1 F4.1 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py:191 ac=scope n,n,n,n when rule 7 moves a whole theme to the light person, themes.tsv still names the earlier proposed owner
A2 r2-1 F1.2 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py:211 ac=scope n,n,n,n a theme-owner ruling naming a light person is not held to the ceiling (the approver's own act)
A2 r2-1 F1.3 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py:182 ac=scope n,n,n,n rule 5 moves a pair member only when its partner was placed by rules 1 to 4; an unplaced pair can end with two owners (REQ 6.2 row 5 as written)
A2 r2-1 F1.4 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:301 ac=scope n,n,n,n the diff also changed the wave 5 and wave 6 input lists and moved people to first wave 5; consistent with the reads, slightly past the task text
