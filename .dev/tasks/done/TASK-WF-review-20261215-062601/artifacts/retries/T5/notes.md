3d2826d46f4fcecac0f251c4833531824e676048
A2 r2-1 F2.1 medium src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:215 ac=scope n,n,n,n lineage can print reason=no-default-branch, a value outside the four reasons the task lists; it is still UNVERIFIED and never PASSED; Task 8 lists it in the skill text with the other reasons
A2 r2-1 F2.2 note src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:209 ac=scope n,n,n,n the line carries an extra fetch_error= field (first line of git's error); implied by the task and pinned at tests/skills/test_post_release_resolve.py:362; Task 8 must use the name fetch_error
A1 r1-1 F1.1 blocking resolved: a tag still not local after the fetch printed a new word TAG_NOT_LOCAL; now UNVERIFIED reason=tag-not-local (resolve.py, test at tests/skills/test_post_release_resolve.py)
A1 r1-1 note lineage also falls back to refs/remotes/origin/HEAD when origin answers but its HEAD is dangling; the result is UNVERIFIED reason=fallback-default-branch, never PASSED
A1 r1-1 note the mixed-kind TAG_DIFFERS test belongs to Task 4 scope (added from its minor); harmless here
