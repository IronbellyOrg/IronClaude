0c09e77ced9644c49666b0b3d54f75661249daf5 3903463a0a40d269b8995deba7c731943cc543f5
- T1.AC1: met. tests/engine/test_run_list.py:36, :44, :53, :59, :70, :78, :85, :95
- T1.AC2: met. tests/engine/test_run_list.py:49, :108, :121; src/superclaude/cli/engine/orca.py:20
- T1.AC3: met. tests/engine/test_callsite_inventory.py:54, :73; tests/engine/callsites.py:84
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/engine/orca.py:4 anchor=src/superclaude/cli/asks/relay.py:363 chk=n,y,n,n family=doc-ahead-of-code fix=Describe only what the function does now and reword the matching comment at src/superclaude/cli/engine/allowlist.py:112 first=A1 origin=new: The docstring says every lookup reads all pages here, but no lookup calls read_run_list yet; the comment at allowlist.py:112 is also not yet true.
