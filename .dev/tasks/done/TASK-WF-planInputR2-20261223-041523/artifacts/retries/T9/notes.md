ebbf1164f136365d40930e6fcc672f9cbcf77612
A1 r1-1 F1.2 minor .dev/issues/1104/research/score.py:112 ac=scope n,n,n,n the word-ranking row on the 10,000-issue set shows 0 tokens and 0.0 seconds although no model was called (the report states it)
A2 r2-1 F2.1 minor .dev/issues/1104/research/score.py:101 ac=scope n,n,n,n times of stages that never ran show as 0.0 seconds, same family as F1.2
A2 r2-1 F2.2 minor tests/skills/test_issue_research_runner.py:1293 ac=T9.AC2 n,n,n,n the ranking test's two passers have equal tokens, so it cannot tell token order from time order
