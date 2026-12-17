e9b1abec3b4b2f6434f43f8192b7caaeafe93645
A1 r1-1 F1.1 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:431-439 ac=T4.AC1 chk=n,n,n,n with_unanswered also carries earlier lines when the new read has drift for other stories; the plan text carried them only when the new read had none; the third new test pins it, no AC is broken
A1 r1-1 F1.2 note tests/skills/iteration_plan/test_ongoing_live.py:350 ac=T4.AC2 chk=n,n,n,n the test rewrites plan/map.json whole instead of changing one byte; the digest changes either way
A1 r1-1 F1.3 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:434-439 ac=T4.AC1 chk=n,n,n,n carried lines are matched by story key only; stale_reason still refuses, so only the listed lines of the next report differ
