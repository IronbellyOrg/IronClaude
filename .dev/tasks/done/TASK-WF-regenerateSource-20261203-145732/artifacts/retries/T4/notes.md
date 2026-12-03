528530011b7415ec94cb83b00794f3a6f2e5240c
A1 r1-1 F1.1 note scripts/worktree_cleanup.py:2976 ac=scope n,n,n,n The interim read of the bundle file in _bundle_local_commits is not capped by SAVE_MAX_BYTES; Task 7 reads it within the cap and removes the temporary folder in its own finally block.
