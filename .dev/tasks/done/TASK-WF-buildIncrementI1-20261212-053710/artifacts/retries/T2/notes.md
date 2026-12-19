7a947332af3cf15f36dc73b927443043929647cc
A1 r1-1 F-n1 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py:41 ac=T2.AC1 n,n,n,n patterns use re.match with $, so a value with a trailing newline passes; fullmatch would close it
A1 r1-1 F-n2 note tests/skills/iteration_plan/test_config.py:172 ac=T2.AC3 n,n,n,n the banned-name check strips superclaude before testing superclaude-org, so that one name is inert
A1 r1-1 F-n3 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py:22 ac=scope n,n,n,n two default constants where the task says one constant each default lives once
A2 r2-1 F2.1 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py:308 ac=scope n,n,n,n an areas owner that is a list or object raises TypeError instead of E-ITER-CONFIG-INVALID
A2 r2-1 F2.2 note tests/skills/iteration_plan/test_config.py:361 ac=scope n,n,n,n test passes an invented branch pattern; not a breach
A2 r2-1 F2.3 note src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json:316 ac=scope n,n,n,n person_profile changed to normal and light, matches the design
