35387dc361fad938b967900b8500bf65c404da83
A1 r1-1 F1.1 minor src/superclaude/cli/asks/decision_record.py:159 ac=scope n,n,n,n _is_time uses strptime alone, which accepts unpadded fields such as 2026-1-1T1:1:1Z, so it is looser than the fixed-width UTC format of requirements section 5 (fix: also require a fixed-width regex before strptime); no AC depends on it
