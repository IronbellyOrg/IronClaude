305a5d77bed5ab0af066137c02f3b1f5fa606466
A1 r1-1 F1.1 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:149 ac=scope n,n,n,n the write guard misses glued short flags such as -XPATCH and a query read from a file with -F query=@file; no I-1 caller builds them
A1 r1-1 F1.2 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:132 ac=scope n,n,n,n the Project number check counts every all-digit argument, so --limit 200 is refused; Task 9 (pull) must fix before reading the board
A1 r1-1 F1.3 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:86 ac=scope n,n,n,n an orca substring test refuses any argument holding those letters, such as a repository named IronOrca; refuse only an orca command word
A1 r1-1 F1.4 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:52 ac=scope n,n,n,n the real transport copies GH_HOST and GH_REPO from the environment
A1 r1-1 F1.5 minor src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:154 ac=scope n,n,n,n a graphql call is not tied to a configured owner or repository
A1 r1-1 N1 note tests/skills/iteration_plan/conftest.py:75 ac=scope n,n,n,n the real-gh guard raises AssertionError that Gh.read catches as a failed try
A1 r1-1 N2 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:207 ac=scope n,n,n,n a Python True is sent as True, gh types only lowercase true
A1 r1-1 N3 note src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py:196 ac=scope n,n,n,n json decode errors escape as JSONDecodeError instead of GhError
