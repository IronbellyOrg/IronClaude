eda2ee62c6c2fd15250ff62043271f03cd47c5c6 tree=a138c716eb9fc0a052aa61110968dacc54b3f8b6
F28.1 resolved
F28.2 resolved
F28.5 resolved
F28.6 resolved
T28.AC1 met src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:25 (also tests/skills/test_handoff_protocol_skill.py:343, src/superclaude/skills/sc-handoff-protocol/refs/assembler-brief.md:66)
T28.AC2 met .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t28-research-check.md:9
T28.AC3 met .dev/tasks/to-do/TASK-WF-designSpec-20261223-003354/artifacts/t28-research-check.md:15
F28.9 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-handoff-protocol/refs/reviewer-brief.md:32 anchor=src/superclaude/cli/review/findings.py:645 chk=n,y,n,n family=anchor-line-not-changed fix=delete ", or the full bullet directly above it" and say to anchor on a 12 to 200 character passage of the value's own line that does not contain the value; also change "copy the bullet" to "copy a passage of the bullet", and pin the removed wording in the test first=A3 origin=fix-induced: The brief says a credential finding may be anchored on the bullet above the value, but the code does not count that as fixed. When the reviser changes only the line below the anchored line, the overlap test `i1 < e and s < i2` is false. The finding is then recorded as named but not touched (`src/superclaude/cli/review/ledger.py:371-379`) and stays open and blocking. Round 2 ends in escalation even though the value was removed. The same brief sentence also contradicts its own rule that "the anchored line changes or the new item is put directly after it". "The full bullet" can also exceed the 200-character anchor limit, which makes the whole reviewer reply invalid.
