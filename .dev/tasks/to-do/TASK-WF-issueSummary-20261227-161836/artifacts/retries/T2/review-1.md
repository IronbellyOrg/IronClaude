6090c986f81c068582cc39a35cd78bf988d493a3 cd2f4eddded907fd265f96b30c1351fc11ebf725
T2.AC1 met tests/skills/test_release_testing_file_tests.py:457
T2.AC2 met tests/skills/test_release_testing_file_tests.py:472
T2.AC3 met tests/skills/test_release_testing_file_tests.py:457
T2.AC4 met T2.AC4@src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:284
T2.AC5 met .dev/tasks/to-do/TASK-WF-issueSummary-20261227-161836/artifacts/outcomes-part1.md:8
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:289 anchor="use `$WORK/gh.err` as `read_subs` does" chk=n,n,n,y family=stderr-capture-file fix=redirect to the work folder first=A1 origin=new: a separate temporary file was made although every caller has a work folder.
