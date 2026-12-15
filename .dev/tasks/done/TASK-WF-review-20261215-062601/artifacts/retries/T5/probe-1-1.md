3d2826d46f4fcecac0f251c4833531824e676048
family lineage-output-contract
defect form: a lineage result line that uses a word or reason outside the set the task text lists
command: grep -n -F -e TAG_NOT_LOCAL -e tag-not-local src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py tests/skills/test_post_release_resolve.py
before: resolve.py:201 emit("lineage", "TAG_NOT_LOCAL", ...); test_post_release_resolve.py:359 assert line.startswith("RESOLVE lineage TAG_NOT_LOCAL ")
coupled sites: the module docstring of resolve.py (names the lineage words); the skill text of Task 8 (acts on the lineage words and reasons)
after: (the same command, after the fix)
after: src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:210:            reason="tag-not-local",
after: tests/skills/test_post_release_resolve.py:361:    assert "reason=tag-not-local" in line.split()
