b7b6728c00cfe563925b1236e8a3341f5473f9fd db5010b01d2b64f4f820f0e9e935b2a217dd459a
T11.AC1 met T11.AC1@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1385
T11.AC2 met T11.AC2@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1407
T11.AC3 met T11.AC3@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1419
T11.AC4 met T11.AC4@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1529
T11.AC5 met T11.AC5@src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1
F1.1 resolved
F1.2 resolved
F2.1 sev=minor trigger=none ac=T11.AC2 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1439 anchor=none chk=amiss=n,false=n,harm=n,constraint=n family=render-replace fix=Drop only the exact four lines render wrote first=A2 origin=new: render deletes any Fix approach line that starts with one of the four Precedent labels, including one the body worker wrote.
F2.2 sev=minor trigger=none ac=T11.AC3 at=tests/skills/test_issue_precedent.py:2130 anchor=none chk=amiss=n,false=n,harm=n,constraint=n family=block-order-test fix=Assert the whole estimate block text is unchanged first=A2 origin=new: the order test checks the estimate markers and the text before them, not the text inside the estimate block.
F2.3 sev=minor trigger=none ac=T11.AC4 at=src/superclaude/skills/sc-issue-protocol/scripts/precedent_lookup.py:1554 anchor=none chk=amiss=n,false=n,harm=n,constraint=n family=spawns-real-shape fix=Add one real api-request-blob record to the fixture and name it in the O10 note first=A2 origin=new: the fixture holds only assistant records, so removing the type filter would still pass.
F2.4 sev=note trigger=none ac=scope at=tests/skills/test_issue_precedent.py:1810 anchor=none chk=amiss=n,false=n,harm=n,constraint=n family=pin-names fix=Rename the two tests to the source names first=A2 origin=new: two test names differ from the names source section 5 lists.
F2.5 sev=note trigger=none ac=scope at=tests/skills/test_issue_precedent.py:2029 anchor=none chk=amiss=n,false=n,harm=n,constraint=n family=unsafe-path-test fix=Add a dropped unsafe-path case for render and append first=A2 origin=new: the hostile-text tests feed kept-files only.
