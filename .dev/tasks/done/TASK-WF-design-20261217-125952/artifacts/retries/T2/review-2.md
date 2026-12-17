start=fcb85372c88717cda16389afc1fbb5350bf912a3 tree=4065190392fd3a980feb2b0fcfa1f7c309549c6d
F1.1 resolved
T2.AC1 met src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:325-381
T2.AC2 met src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:558-578
T2.AC3 met .dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t2-red.log:10
T2.AC4 met src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:49-55
T2.AC5 met src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:778-781
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:27 anchor=tests/skills/test_post_release_resolve.py:363 chk=n,y,n,n family=anchor-docstring-autofollow-tags fix=reword resolve.py:27 so it says the one fetch of anchor writes the remote-tracking ref of the default branch plus any origin tag that git's automatic tag-following brings in with it, as the first fetch of lineage does first=A1 origin=late: the new Writes line says anchor writes only the one remote-tracking ref, but a fetch with a refspec that has a destination also auto-follows tags into the history it fetched
F2.1 resolved
