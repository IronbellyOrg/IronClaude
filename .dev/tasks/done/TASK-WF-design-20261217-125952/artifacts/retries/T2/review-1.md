start=fcb85372c88717cda16389afc1fbb5350bf912a3 tree=ccb4fdfd2652f2103cabbf993289179df450ccb6
T2.AC1 met T2.AC1@src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:324
T2.AC2 met T2.AC2@src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:560
T2.AC3 met T2.AC3@.dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t2-red.log:10
T2.AC4 met T2.AC4@src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:340
T2.AC5 met T2.AC5@src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:770
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:12 anchor=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:340 chk=n,y,n,n family=anchor-docstring-readonly fix=reword the anchor docstring entry so it no longer says read-only, as resolve.py:26 already says first=A1 origin=new: the docstring calls anchor read-only but cmd_anchor fetches the default branch tracking ref
F1.2 sev=minor trigger=none ac=T2.AC1 at=tests/skills/test_post_release_anchor.py:77 anchor=offline fallback chk=n,n,n,n family=anchor-fallback-test-gap fix=add a dangling-origin-HEAD case first=A1 origin=new: no test isolates the offline fallback reason
F1.3 sev=minor trigger=none ac=T2.AC4 at=tests/skills/test_post_release_anchor.py:141 anchor=writes nothing except the one fetch chk=n,n,n,n family=anchor-write-guard-weak fix=compare snapshot(repos.work) before and after first=A1 origin=new: the write guard test checks tags, status and HEAD only
F1.4 sev=note trigger=none ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:330 anchor=resolve.py:374 chk=n,n,n,n family=anchor-extra-keys fix=document ref= and fetch_error= first=A1 origin=new: extra keys not in the spec output line
F1.5 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:295 anchor=resolve.py:296 chk=n,n,n,n family=toml-header-comment fix=cut a trailing # comment before strip first=A1 origin=new: a TOML table header with a trailing comment is not recognised
