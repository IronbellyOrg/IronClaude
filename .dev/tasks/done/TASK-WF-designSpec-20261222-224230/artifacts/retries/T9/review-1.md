01f55c7ce82e57a12a4c130d3694f9a92228ba96 738c4a4f327cc35fc34832808f7a497ecedf42b5
T9.AC1 met T9.AC1@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1129
T9.AC2 met T9.AC2@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1110
T9.AC3 unmet T9.AC3@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1157 findings=F1.1
T9.AC4 met T9.AC4@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1164
T9.AC5 met T9.AC5@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1145
T9.AC6 met T9.AC6@tests/skills/test_issue_precedent.py:1
F1.1 sev=blocking trigger=B1 ac=T9.AC3 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1157-1161 anchor="a reverted precedent gives `unusable`" chk=amiss=y,false=n,harm=n,constraint=n family=revert-search-partial fix=Record each reverted PR as it is found so a later failed search cannot discard it first=A1 origin=new: result.reverted is assigned only after the whole search loop, so a revert found for the first PR is lost when the search for a later PR fails.
