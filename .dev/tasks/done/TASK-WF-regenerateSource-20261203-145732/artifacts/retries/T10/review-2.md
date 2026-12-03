1984d4a5fd7c8fd8a13b922759b416f16685966d tree=896cca730ebae3c83f720864c00613388305d116
T10.AC1 met, T10.AC2 met, T10.AC3 met, T10.AC4 met (reviewer marks and citations as returned by review r2-1; a confirmed B2 finding with ac=scope attaches to every AC, so by the verdict owner rule all four count as unmet and the verdict is missing).
F1.2 resolved
F2.1 sev=blocking trigger=B2 ac=scope at=docs/user-guide/commands.md:657 anchor=scripts/worktree_cleanup.py:2014 chk=n,y,n,n family=overstated-rules fix=in the eight-rules paragraph say that under --as detached the not detached part of rule 1 no longer keeps the worktree (a branchless worktree is otherwise still kept); one clause is enough first=A2 origin=fix-induced: the guide lists rule 1 as not detached and states the --as changes to rules 2, 3 and 5 only, so a reader concludes a detached worktree is always kept; _rule1 skips the detached HEAD keep when the reason is detached, so the paragraph is false for that label.
F2.1 resolved
