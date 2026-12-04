9cd92cc4380971695a9b5c5a5465dc051ee00f9b tree=19e6b9f9f51b0c745f3963672c3d3670cb208b94
T6.AC1 met T6.AC1@src/superclaude/cli/sweep/commands.py:332
T6.AC2 met T6.AC2@tests/sweep/test_readonly.py:447
T6.AC3 met T6.AC3@tests/sweep/test_cli_contract.py:1639
T6.AC4 met T6.AC4@tests/sweep/test_cli_contract.py:1664
T6.AC5 met T6.AC5@tests/asks
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/sweep/commands.py:341 anchor=src/superclaude/cli/sweep/commands.py:219-224 chk=n,y,n,n family=json-pair-message fix=do not raise when the json is already linked and only the temp-file removal fails; give the taken-name case its own reason first=A1 origin=new: if the JSON is linked but the temp unlink fails, run prints "json file not written" although the file exists; a taken JSON name prints the report-specific reason "report name space exhausted".
