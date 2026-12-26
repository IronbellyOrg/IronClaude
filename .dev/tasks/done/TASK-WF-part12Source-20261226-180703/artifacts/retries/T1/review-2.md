start=fee0b4f3f155ab2823ac8fcf32e3583dae5374aa tree=29c3333cc73801dc61e152e32dd46e1f5040160d review=r2-1
F1.1 open
F1.2 resolved
T1.AC1 met tests/cli/test_mcp_honest_results.py:492
T1.AC2 met tests/cli/test_mcp_honest_results.py:515
T1.AC3 met tests/cli/test_mcp_honest_results.py:579
T1.AC4 met tests/cli/test_mcp_honest_results.py:553
T1.AC5 met .dev/tasks/to-do/TASK-WF-part12Source-20261226-180703/artifacts/t1-passing-2.md:8
T1.AC6 unmet .dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-1-2-20261226T182151Z-8bb44e49.log:391 (F1.1, F2.1)
T1.AC7 met src/superclaude/cli/main.py:331
F2.1 sev=blocking trigger=B1 ac=T1.AC6 at=.dev/evidence/TASK-WF-part12Source-20261226-180703/prompt-1-2-20261226T182151Z-8bb44e49.log:391 anchor="the made-up values appear in no file outside the test file" chk=y,n,n,n family=test-values-in-records fix=delete that saved log and its .log.json companion file, or mask both values in it and update the checksum; do the same for /tmp/sc-part12-prompt-T1-1-2.md; keep lines holding the values out of later review prompts covers="the made-up values appear in no file outside the test file" first=A2 origin=new: The staged failing-test record is now clean and the old raw logs are gone, but the saved copy of this review's own prompt still holds both full made-up values (40 matching lines, taken from the removed lines in the change-since-last-review section). The file is ignored by git (.gitignore:94), holds no real key, and was written by the review step, not by the task's code or tests.
F2.2 sev=minor trigger=none ac=scope at=src/superclaude/cli/install_mcp.py:764 anchor=src/superclaude/cli/install_mcp.py:764 chk=n,n,n,n family=package-name-set fix=add one test case where the older tavily entry holds a later word such as npx@10.2.0 and assert that it is printed unchanged first=A2 origin=fix-induced: No test tells the corrected package-name list from the old one, so putting the old list back would still pass every test.
review r3-1 (tree 001af872e972a414f5a122dc321e2a9cdb5b21ab), passing:
F1.1 resolved
F1.2 resolved
F2.1 resolved
