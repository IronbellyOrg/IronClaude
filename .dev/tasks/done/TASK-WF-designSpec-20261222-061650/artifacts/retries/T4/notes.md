380acddbe58926236396a015fa272c20a3d90091
A1 r1-1 F4.1 minor tests/skills/test_launch_prompt_handoff.py:417 ac=T4.AC3 n,n,n,n the plain-words tests check only the word orca and the four pull request tokens, not the rule that no word ends in .claude; the shipped text holds no such word, so no behaviour is wrong today
A1 r1-1 F4.2 note tests/skills/test_issue_protocol.py:2624 ac=scope n,n,n,n the digest comment keeps the task's line numbers 32 and 68; after the edit the second stage.md clause sits at line 70; no check reads the comment
