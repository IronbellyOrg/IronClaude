ce357d716bf5c697fb126e47878bbac2af417325 tree=217d1948ecbb4ba1bd8eec45e41d366205cb6d40
T16.AC1 met @tests/skills/test_release_testing_protocol.py:1
T16.AC2 met @tests/skills/test_release_testing_protocol.py:106
T16.AC3 met @tests/skills/test_release_testing_protocol.py:160
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:9 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:824 chk=n,y,n,n family=resume fix=in Wave 1 step 0 say that when the owner gave a --commit and the printed X=<X> does not start with it, stop as candidate_open (status stopped, print the open P and X), because step 0 runs open without --commit and so the script never makes this refusal first=A2 origin=fix-induced: the text says a --commit for another sha is refused as candidate_open and design line 58 says the same, but file-tests.sh refuses only when COMMIT is passed to open, and step 0 tells the model to omit it and then skip to (d), so an owner --commit Y is silently replaced by the parent X
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/SKILL.md:39 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:530 chk=n,y,n,n family=wording fix=say that propose prints no X when the open parent already holds the confirmed table (only ASSIGNEES confirmed P=<n>) and prints X in its CHECK_OK commit=<40-hex> line otherwise, and change the test at tests/skills/test_release_testing_protocol.py:245 with it first=A2 origin=fix-induced: the unqualified claim that propose does not print X is false because cmd_propose prints the output of promote.sh check which ends in CHECK_OK commit=<X> whenever no confirmed block exists
F1.1 resolved
F1.2 resolved
F1.3 resolved
