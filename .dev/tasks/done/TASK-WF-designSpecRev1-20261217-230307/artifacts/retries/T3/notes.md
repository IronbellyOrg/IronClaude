151fe95bf591e986c8498edb8e5d01d02e72b4df
A1 r1-1 F1.1 note src/superclaude/cli/asks/decision_store.py:582 ac=scope n,n,n,n registered_sources and coordinator_checkout take an extra root argument (needed for the -C template); later tasks must pass the checkout root
A1 r1-1 F1.2 minor src/superclaude/cli/asks/decision_store.py:628 ac=T3.AC2 n,n,n,n a dangling symlink at the source path passes lexists, read_source returns empty, so the mirror check is skipped (contrived, low risk)
A1 r1-1 F1.3 note src/superclaude/cli/asks/decision_store.py:628 ac=T3.AC2 n,n,n,n a reused worktree name whose new source has no first line yet is reported as missing_source because mirrors_of also matches the hash-suffixed name; the spec cannot tell the two cases apart
