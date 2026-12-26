start=fee0b4f3f155ab2823ac8fcf32e3583dae5374aa tree=08df3504d096a83ae490f22098bd8a0eed4579eb review=r1-1
T1.AC1 met tests/cli/test_mcp_honest_results.py:510
T1.AC2 met tests/cli/test_mcp_honest_results.py:526
T1.AC3 met tests/cli/test_mcp_honest_results.py:591
T1.AC4 met tests/cli/test_mcp_honest_results.py:569
T1.AC5 met .dev/tasks/to-do/TASK-WF-part12Source-20261226-180703/artifacts/t1-passing.md:8
T1.AC6 unmet .dev/tasks/to-do/TASK-WF-part12Source-20261226-180703/artifacts/t1-failing.md:14 (F1.1)
T1.AC7 met src/superclaude/cli/main.py:331
F1.1 sev=blocking trigger=B1 ac=T1.AC6 at=.dev/tasks/to-do/TASK-WF-part12Source-20261226-180703/artifacts/t1-failing.md:14 anchor="the made-up values appear in no file outside the test file" chk=y,n,n,n family=test-values-in-records fix=replace both made-up values with placeholders in artifacts/t1-failing.md and in the saved raw logs under .dev/evidence/TASK-WF-part12Source-20261226-180703/ (or capture the record again with them masked, so its checksums still match) covers="the made-up values appear in no file outside the test file" first=A1 origin=new: The saved failing-test record, a file under .dev/tasks that gets staged, repeats both made-up 40-character values many times; the git-ignored raw test log under .dev/evidence holds them too.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/install_mcp.py:764 anchor="a word stays when its package name equals the package name of a word of the new registration" chk=n,n,n,y family=package-name-set fix=build the set from every word of the new registration (`for word in expected`), or have the plan narrow the rule to package words only first=A1 origin=new: The code leaves the program word and words starting with "-" out of the set, so an older non-first word such as `auggie@0.36.0` (new program `auggie`) or `npx@10.2.0` is printed as `***` although the rule says it stays; this only hides more and exposes nothing.
