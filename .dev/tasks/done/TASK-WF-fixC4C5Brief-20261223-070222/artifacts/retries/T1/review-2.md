ab05727ba1868cb063a23b8b712e8b10597a321e tree=1cb7205fbc6e4997ae6a4e09c05877947f6ff42c

F1.1 resolved
F1.2 resolved
F2.2 resolved

T1.AC1: met (src/superclaude/cli/sweep/asks.py:443-448; tests/sweep/test_asks.py:510; artifacts/t1-before.log:217)
T1.AC2: unmet F2.3 (src/superclaude/cli/sweep/asks.py:450-455)
T1.AC3: met, as changed by the coordinator instruction (src/superclaude/cli/sweep/asks.py:445-448; tests/sweep/test_asks.py:503,448)
T1.AC4: met (src/superclaude/cli/sweep/asks.py:398-402; tests/sweep/test_asks.py:524)
T1.AC5: met (src/superclaude/cli/asks/decision_ingest.py:928-929; tests/asks/test_decision_cursor.py:1260)
T1.AC6: met (artifacts/t1-after.log:111; src/superclaude/cli/sweep/asks.py:826-828)

F2.3 sev=blocking trigger=B1 ac=T1.AC2 at=src/superclaude/cli/sweep/asks.py:452 anchor="a reply that comes before the ask do not settle it" chk=y,n,n,n family=replayed-reply fix=Skip an id already in used, add every new reply id to used before testing whether any ask is open, and add a test with check(reply), sent ask, check(same reply) that stays listed covers="a reply that comes before the ask do not settle it" first=A1 origin=late: A reply first read while no question is open is not remembered, so a later check that shows it again closes a newer question that nobody answered.
