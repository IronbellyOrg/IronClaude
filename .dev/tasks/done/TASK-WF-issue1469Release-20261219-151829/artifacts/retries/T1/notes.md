63f2ffa4c726da4ee09d7a59783272ad5052846a
A1 r1-1 F1.1 note src/superclaude/skills/sc-release-protocol/scripts/release.sh:456 ac=T1.AC1 y,n,n,n the cmd_before header comment still named --go (fixed in the fix pass)
A2 r1-2 F2.1 minor tests/skills/test_release_protocol.py:2783 ac=scope n,n,n,n publication_lines() is dead code now; Task 6 deletes it with the skill prose tests that still use it
A2 r1-2 F2.2 note tests/skills/test_release_protocol.py:1584 ac=scope n,n,n,n the two closed-ledger tests were deleted in Task 1 (not Task 6) because renaming one test broke them; the pull request body says so
