dee51d8148d43f3a9f87f318489dad4dae6fa76b tree=2cf618ceba70e23281f998f931f4b3074a3aff46
AC marks (reviewer): T20.AC1 met (test_ongoing_live.py); T20.AC2 met (test_ongoing_live.py).
F1.1 resolved
F1.2 open
F1.3 resolved
F1.4 resolved
F1.5 resolved
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:85-91 anchor="src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:271" chk=n,y,n,n family=hard-edge-sources first=start origin=new: live.hard_edges builds the cards without the owner's card rulings that select applies first, so a ruled hard-depends-on is missed or kept
