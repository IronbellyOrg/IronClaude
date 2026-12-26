48885f3668ab0b7ca249b72120a82507d29c24da tree=254fc8144cc96ebb5ec47c754c5bbb01681fc865
T5.AC1 met T5.AC1@scripts/worktree_cleanup.py:88
T5.AC2 met T5.AC2@scripts/worktree_cleanup.py:5113-5120
T5.AC3 met T5.AC3@scripts/worktree_cleanup.py:5725
T5.AC4 met T5.AC4@tests/worktree_cleanup/test_safety.py:505
T5.AC5 met T5.AC5@scripts/worktree_cleanup.py:5266-5268
F1.1 sev=blocking trigger=B2 ac=T5.AC2 at=scripts/worktree_cleanup.py:5117 anchor=scripts/worktree_cleanup.py:5130 chk=n,y,n,n family=premature-deleted-log fix=Reword the log line so it does not say "deleted" (for example "left out by --skip; a committed record names it and --skip lifts the protection"), or emit it only once the keep list is known to be empty first=A1 origin=new: With the setting flipped to True, the log line says the skipped file is "deleted although a committed record names it" before anything is deleted. When another named file was not skipped, the same call goes on to return "kept" (lines 5130-5136) and nothing is deleted, so the line is false for that run. The same holds on the re-check path (line 5351) and whenever the removal stops later for another reason. Not reachable with the shipped value False (guard at line 5113).
