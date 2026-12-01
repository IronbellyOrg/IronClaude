2536a878faa60f27a014b4f3778dd8b4a3f6df02 9baac84a0190df651e294cd464a131bb544226fb
T10.AC1 met tests/skills/test_issue_estimate_apply.py:297
T10.AC2 met tests/skills/test_issue_estimate_apply.py:703
T10.AC3 met tests/skills/test_issue_estimate_apply.py:779
T10.AC4 met tests/skills/test_issue_estimate_apply.py:850
T10.AC5 met tests/skills/test_issue_estimate_apply.py:967
T10.AC6 met tests/skills/test_issue_estimate_apply.py:1433
F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py:922 anchor="computes the class key (issue type plus the structural word, FR-33) and looks it up at each coarser level until n reaches the floor" chk=amiss:n,false:n,harm:n,constraint:y family=class-lookup-coarser-fallback fix=add the coarser level (same word, issue type null, pooled rows of the shipped table) to the class lookup and to the phase 3 else-coarser-key step first=start origin=new: evaluate_class matches only the exact class; the task text requires a lookup at each coarser level until n reaches the floor.
