922dd018ded43906acbf214521170df8dc911050 tree=b8d4ab818b84bc42dc89ead6634dcffa4dec94e4
T3.AC1 met T3.AC1@scripts/worktree_cleanup.py:5223
T3.AC2 met T3.AC2@tests/worktree_cleanup/test_safety.py:447
T3.AC3 met T3.AC3@tests/worktree_cleanup/test_safety.py:356
T3.AC4 met T3.AC4@tests/worktree_cleanup/test_safety.py:473
T3.AC5 met T3.AC5@tests/worktree_cleanup/test_safety.py:488
T3.AC6 met T3.AC6@tests/worktree_cleanup/test_safety.py:435
T3.AC7 met T3.AC7@scripts/worktree_cleanup.py:5216
F1.1 sev=blocking trigger=B2 ac=scope at=scripts/worktree_cleanup.py:2853 anchor=scripts/worktree_cleanup.py:6323 chk=n,y,n,n family=comment-ahead-of-code fix=word the comment on ArchiveResult.dropped as "the removal reads them" now and let Task 4 add the archive action, or leave it and accept that Task 4 makes it true first=A1 origin=new: The new comment says "the removal and the archive action read them once" (check_left_out_records), but in this tree the save-only archive action (_one_worktree, :6323-6326) goes from the save straight to print(saved.verified) with no check; the only two calls are in remove_worktree (:5223, :5308). The removal can also read a rewritten file a second time (:5308), so "once" is loose. Wording in a comment only: no behaviour, acceptance check or number rests on it, and Task 4 of the same plan adds the archive call.
