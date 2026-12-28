c5d32e8f6da0371dd611dd91936a5036c8bf02be
A1 r1-1 F1.1 minor src/superclaude/pr_submit/contract_setup/writer.py:39 ac=scope n,n,n,n the folder is created from the path as given, so a crafted destination with a parent step could leave an empty extra folder; the report still lands under probes, no caller can reach it, and the behaviour predates this change
