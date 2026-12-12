ce357d716bf5c697fb126e47878bbac2af417325 tree=5436eeec2f2aa70e0257743eef1d11f005e388fa
T16.AC1 met @tests/skills/test_release_testing_protocol.py:1
T16.AC2 met @tests/skills/test_release_testing_protocol.py:45
T16.AC3 met @tests/skills/test_release_testing_protocol.py:363
F3.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:40 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:557 chk=n,y,n,n family=propose-output fix=in (a) add the second case: when the team file is missing or invalid propose prints the check output then TEAM missing or TEAM invalid then one COLLAB line per push collaborator and no ASSIGN line; in (b) say the question then names no proposals and lists the COLLAB logins; add a ledger pair pinned to the TEAM missing and COLLAB tests first=A3 origin=new: SKILL.md says propose prints the TEAM line and one ASSIGN line per row but when the team file is missing or invalid the script prints TEAM missing or invalid plus COLLAB lines and no ASSIGN lines, and design D4.6 says the default team file is absent on the owner machine so the first run takes this path
F3.2 sev=blocking trigger=B2 ac=scope at=tests/skills/test_release_testing_protocol.py:188 anchor=tests/skills/test_release_testing_promote.py:169 chk=n,y,n,n family=ledger-pin fix=pin the version_not_ready row to the file case and tag case tests as well and make the ledger check that the pinned test source contains a word of the claim first=A3 origin=new: the ledger pair for the phrase on X the three version files disagree points at test_version_not_ready_entries_case which pins the entries case not the disagree case; the check only matches the def line so a pair re-pointed at another existing test survives
F3.3 sev=minor ac=scope at=tests/skills/test_release_testing_protocol.py:217 chk=n,n,n,n family=gate-holes: the new gates miss several mutations (numeric caps 30 minutes 3 passes, negative claims outside the waves, a second identity file read, a false output line outside the list)
F3.4 sev=note ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:41 chk=n,n,n,n family=wording: line 41 says to ask the owner again on assignee_refused but line 60 says any REFUSE ends the wave
F1.1 resolved
F1.2 resolved
F1.3 resolved
F2.1 resolved
F2.2 resolved
