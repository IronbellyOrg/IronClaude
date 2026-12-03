d0321659a2c9eda8876791a3ada31124df642d37
A1 r1-1 F1.1 minor scripts/worktree_cleanup.py:2874 ac=scope n,n,n,n The staged blob id comes from the index line of the staged patch, not from git diff --raw, so the allowed raw shape is unused; a path whose header git quotes (non-ASCII) is refused safely as could not be matched.
A1 r1-1 F1.2 minor scripts/worktree_cleanup.py:3021 ac=T7.AC19 n,n,n,n No test fails if the sorted object list comparison after the bundle is removed; only the HEAD half of the second read is tested.
A1 r1-1 F1.3 minor scripts/worktree_cleanup.py:3041 ac=T7.AC19 n,n,n,n The final HEAD comparison at the end of the read step is untested.
A1 r1-1 F1.4 minor scripts/worktree_cleanup.py:3080 ac=scope n,n,n,n write_unshared_work writes tracked-paths.txt only when the union is non-empty; a save with only local commits has no paths file (Task 8 must not require it).
