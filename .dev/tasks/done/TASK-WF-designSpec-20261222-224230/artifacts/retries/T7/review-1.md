321b96347c6448b2d972ef55e135756c62eb61e7 4fecfcaaa33d4fc1c0ec41227c8c0211aefc2385
T7.AC1 met T7.AC1@tests/skills/test_issue_precedent.py:627
T7.AC2 unmet T7.AC2@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:512 findings=F1.2
T7.AC3 unmet T7.AC3@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:512 findings=F1.2
T7.AC4 unmet T7.AC4@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:606 findings=F1.1
T7.AC5 met T7.AC5@tests/skills/test_issue_precedent.py:830
T7.AC6 met T7.AC6@tests/skills/test_issue_precedent.py:839
T7.AC7 met T7.AC7@./artifacts/t7-open-items.md:5
T7.AC8 met T7.AC8@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1
F1.1 sev=blocking trigger=B1 ac=T7.AC4 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:606-640 anchor="and an `unavailable` match" chk=amiss=y,false=n,harm=n,constraint=n family=conflict-match-unavailable fix=Record the issues that have a conflicting key, keep their entries out of the result and report them as unavailable first=A1 origin=new: A skipped key still leaves other entries of the same issue in the result and nothing marks the match unavailable.
F1.2 sev=blocking trigger=B1 ac=T7.AC2 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:512 anchor="A failed permission lookup gives `unavailable` for the whole scan and adds nothing to `invalid`" chk=amiss=y,false=n,harm=n,constraint=n family=permission-404 fix=Make every non-zero permission lookup Unavailable first=A1 origin=new: A 404 from the permission endpoint is cached as untrusted instead of unavailable.
