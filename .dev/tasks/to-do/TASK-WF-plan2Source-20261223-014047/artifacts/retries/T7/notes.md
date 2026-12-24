f04cc53ed6235e0b8d0e984f4ecaa3d9578ad403
A3 r3-1 F3.1 minor src/superclaude/skills/sc-decide-protocol/SKILL.md:40 ac=scope n,n,n,n The seat reply write checks only the file for a link, not its folder; the run step built in Task 8 must refuse a linked reply folder.
A3 r3-1 F3.2 note src/superclaude/skills/sc-decide-protocol/SKILL.md:45 ac=T7.AC3 n,n,n,n The return contract lists all other run files; the worker rule for unattended runs leaves out ignored and outside paths.
superseded A1 r1-1 F1.3 minor src/superclaude/skills/sc-decide-protocol/SKILL.md:39 ac=scope n,n,n,n The preflight recipe does not say which status values pass and keys the test calls on preflight_calls instead of the smoke-needed state.
superseded A1 r1-1 F1.4 minor src/superclaude/skills/sc-decide-protocol/SKILL.md:45 ac=scope n,n,n,n report_path is given as the bare name result.json.
superseded A1 r1-1 F1.5 minor tests/skills/test_decide_dispatch.py:73 ac=T7.AC1 n,n,n,n The two v0 test cases run identical code.
superseded A2 r2-1 F2.2 minor src/superclaude/skills/sc-decide-protocol/SKILL.md:40 ac=scope n,n,n,n A seat can only read and search, so it cannot check a file's real location after links; a link inside an allowed folder that points outside would be read.
