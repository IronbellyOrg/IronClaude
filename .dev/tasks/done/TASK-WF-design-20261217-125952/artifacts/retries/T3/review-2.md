start=d6077307bb7b30248a0c9d6d4712c79f6bdf97ac tree=b25cc9c3a5433f90317e0ba19e44018e6764cd1f
F2.1 resolved
T3.AC1 met src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:740
T3.AC2 met src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:798
T3.AC3 met src/superclaude/skills/sc-post-release-protocol/templates/post-release-manifest.json:9
T3.AC4 unmet [F3.1] tests/skills/test_post_release_anchor.py:365
T3.AC5 met src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:649
F3.1 sev=blocking trigger=B2 ac=T3.AC4 at=tests/skills/test_post_release_anchor.py:365 anchor=.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t3-red.log:23 chk=n,y,n,y family=mislabelled-regression-guard fix=remove the Regression guard label from test_an_anchored_rerun_may_replace_the_stored_anchor_with_its_own because it tests new behaviour, then run it on the start code and save the failing output under ./artifacts/ covers=The new cases fail on the unchanged code and pass after the change. first=A2 origin=late: the new anchored-rerun test is labelled a regression guard but fails on the start code (stub --anchor is a usage error there) and its failing run is in no red log
F3.2 sev=note trigger=none ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:747 anchor=.dev/tasks/to-do/TASK-WF-design-20261217-125952/source.md:311 chk=n,n,n,n family=report-anchor-line-tag-route fix=decide in the skill task whether a tag-route run overwrites the anchor commit shown first=A2 origin=new: the tag-route report shows the carried anchor, not the commit scanned
F1.1 resolved
F2.1 resolved
F3.1 resolved
