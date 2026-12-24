09ed43e794633866aab6aa667e4bf81b7712edc1
reviewed=5bdcd408264662b02458cb2fccb9ad4c0c985209 ref=r2-1
F2.1 sev=blocking trigger=B2 ac=T8.AC5 at=docs/designs/issue-watcher-setup.md:302 anchor=src/superclaude/cli/issue_watch/cycle.py:666 chk=nynn family=rollback-project-without-list fix=say that adding approvers_source works only for a project that has one of the three list files; a project set up without one needs a local approvers_file on the old version, or is switched off first=A1 origin=late: The way back tells a person to add approvers_source to any config generated without a list; a project set up by the new version has no list file, so its list read fails and the old version approves nobody.
applied tree=ce0dd3b04268b6923774149fa97244d8bef9973d
