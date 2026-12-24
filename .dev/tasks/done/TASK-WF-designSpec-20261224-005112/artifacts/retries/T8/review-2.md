09ed43e794633866aab6aa667e4bf81b7712edc1 944da7450db0e1a339844dd4e9a6d9481a0ab38b
F2.1 resolved
T8.AC1 met `docs/designs/issue-watcher-setup.md:13-19`
T8.AC2 met `docs/designs/issue-watcher-setup.md:153-155`
T8.AC3 met `docs/designs/issue-watcher-setup.md:178-188`
T8.AC4 met `docs/designs/issue-watcher-setup.md:212-216`
T8.AC5 met `docs/designs/issue-watcher-setup.md:286-302`
T8.AC6 met `docs/designs/issue-watcher-setup.md:277`

F2.3 sev=blocking trigger=B2 ac=T8.AC5 at=docs/designs/issue-watcher-setup.md:302 anchor=docs/testing/v6.4.0/sysop/E03-issue-watch.md:458 chk=nynn family=rollback-group-project-owner fix=add that the old version serves only IronbellyOrg unless the computer's allowed_owners in issue-watch-defaults.json also names IronbellyGroup, so an IronbellyGroup project needs that entry as well as the local list first=A2 origin=fix-induced: The way back says to give a new IronbellyGroup project a local approvers_file on the old version, but the old version's built-in owner list is IronbellyOrg only, so its sweep still skips the project as foreign_owner.
F2.3 resolved
