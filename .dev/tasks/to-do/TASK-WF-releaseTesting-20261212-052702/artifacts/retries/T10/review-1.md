b0675133d108e1e97aa3c6c40415f5cea9f64469 tree=e248b4931f38f5b43a8854718c7306703e3ce75e
T10.AC1 met @tests/skills/test_release_testing_file_tests.py:184 (weak spots F7.1 F7.2)
T10.AC2 met @tests/skills/test_release_testing_file_tests.py:914
T10.AC3 met @tests/skills/test_release_testing_file_tests.py:1032
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:322 anchor="one `ASSIGN <row> <login|none> <reason>` line per catalogue row" chk=n,n,n,y family=inject-team-text fix=print only fixed reason words or an id/tag that matches ^[A-Za-z0-9._-]+$, and keep only lines starting ASSIGN first=A1 origin=new: area ids and capability tags from the team file are printed verbatim, so a newline in them forges ASSIGN or ASSIGNEES confirmed lines
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:303 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:303 chk=n,y,n,n family=inject-team-text fix=also require no newline in the login first=A1 origin=new: the jq login test accepts a login with a trailing newline
F2.1 sev=blocking trigger=B1 ac=T10.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:248 anchor="`TEAM invalid <reason>`" chk=y,n,n,n family=invalid-file-detect fix=validate field types in validate_team (areas objects with title_words arrays of strings, capabilities array of strings, repository entry with string key) first=A1 origin=new: a team file with wrong field types prints TEAM ok then fails
F3.1 sev=blocking trigger=B2 ac=T10.AC1 at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:237 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:237 chk=n,y,n,n family=pointer-path fix=accept any absolute or ~/ path with no newline, quoted everywhere first=A1 origin=new: a valid absolute path with a space is reported as not an absolute path
F4.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:42 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:42 chk=n,y,n,n family=block-form fix=refuse parent -, duplicate parent or row lines, and make render refuse a table that does not read back the same first=A1 origin=new: the block doc says the parent line names a login but parent - passes, and render then read is not the identity for a table holding a closing line
F7.1 sev=blocking trigger=B2 ac=T10.AC1 at=tests/skills/test_release_testing_file_tests.py:233 anchor=tests/skills/test_release_testing_file_tests.py:233 chk=n,y,n,n family=weak-test fix=use a tag matching only through its hyphen part first=A1 origin=new: the test comment claims the hyphen-part rule is tested but the test passes with it removed
F5.1 sev=note ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:40 chk=n,n,n,n family=block-form: a block inside a code fence reads as confirmed
F7.2 sev=minor ac=T10.AC1 at=tests/skills/test_release_testing_file_tests.py:184 chk=n,n,n,n family=weak-test: three mutants survive (leading word boundary, closed block, 64 KB cap)
F8.1 sev=note ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:280 chk=n,n,n,n family=judgement: a human GnnC row would take its group person
F8.2 sev=note ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:361 chk=n,n,n,n family=judgement: design contradiction, check runs for an open parent with no confirmed block
F1.1 resolved
F1.2 resolved
F2.1 resolved
F3.1 resolved
F4.1 resolved
F7.1 resolved
