start=fcc80bf31bd95b134be612cd82a92e2b7f6c6019 tree=5a04bb6d155e6f8ea50807829e67733d4a44a02b
T4.AC1 met tests/skills/test_post_release_anchor.py:464-485
T4.AC2 met tests/skills/test_post_release_anchor.py:488-492
T4.AC3 met tests/skills/test_post_release_anchor.py:623-632
T4.AC4 met .dev/tasks/to-do/TASK-WF-design-20261217-125952/artifacts/t4-red.log:161
T4.AC5 met src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:914-934
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:35 anchor=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:433 chk=n,y,n,n family=docstring-git-verbs fix=add rev-parse to the list of git commands drift reads with in the Writes paragraph first=A1 origin=new: the module docstring says drift only reads with git show, log, diff and merge-base but cmd_drift also runs git rev-parse
F1.2 sev=note trigger=none ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:857 anchor=.dev/tasks/to-do/TASK-WF-design-20261217-125952/source.md:152 chk=n,n,n,n family=drift-install-globs fix=add config/ and schema/ to _INSTALL_FOLDERS first=A1 origin=new: two playbook install folders are left out of the install group
F1.3 sev=minor trigger=none ac=scope at=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:951 anchor=src/superclaude/skills/sc-post-release-protocol/scripts/resolve.py:938 chk=n,n,n,n family=drift-cwd-pathspec fix=run the git reads from the repository root first=A1 origin=new: git log reads the manifest path relative to the caller's folder while git show reads it from the root
F1.1 resolved
