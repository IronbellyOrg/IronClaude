5721e54a9b84c4d980bff27083e2272bd49ebe1b f7e0331bc0c4478029aabc365ba6f3e93e881c08
T1.AC1 met T1.AC1@src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:440-446
T1.AC2 met T1.AC2@src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:427-432
T1.AC3 unmet T1.AC3@tests/skills/test_closeout_protocol.py:2608-2648 findings=F1.1
T1.AC4 met T1.AC4@src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:418-446
F1.1 sev=blocking trigger=B1 ac=T1.AC3 at=tests/skills/test_closeout_protocol.py:2641-2648 anchor="compares the printed line, exit code and recorded `gh` argv with the pre-change golden values" chk=amiss=y,false=n,harm=n,constraint=n family=golden-argv-not-pinned fix=Add the full recorded gh argv list of each case to REOPEN_GOLDEN and assert scratch.gh_calls() equals it first=A1 origin=new: The new test counts timeline calls and compares only the write calls; it never compares the recorded gh argv or the call sequence with golden values.
