3068169e52b137516b523266a2f234155f0e45bb 54fb6383dd682b2e250150edb4e82172f7d67e5b
T9.AC1 unmet (F1.1, F1.2, F1.3): `docs/user-guide/cli-groups.md:74`, `docs/designs/issue-watcher.md:1027`
T9.AC2 met: `docs/designs/issue-watcher.md:1035`
T9.AC3 met: `docs/designs/issue-watcher-zero-setup-coder-handoff.md:41`
T9.AC4 met: `.dev/tasks/to-do/TASK-WF-designSpec-20261224-005112/artifacts/t9-rerun.log:20`

F1.1 sev=blocking trigger=B1 ac=T9.AC1 at=docs/user-guide/cli-groups.md:74 anchor="Both documents describe roles-only configs as the generated shape" chk=ynnn family=guide-coverage fix=add short statements of the missing items to the command guide's issue-watch section first=A1 origin=new: The command guide does not describe the generated shape, the refused sources, the two organizations, the stop on an unreadable role list, the approvers first-run step, the launch-account warning or the unhealthy sweep.
F1.2 sev=blocking trigger=B2 ac=T9.AC1 at=docs/designs/issue-watcher.md:1027 anchor=src/superclaude/cli/issue_watch/cycle.py:794 chk=nynn family=roles-only-output fix=say that a config with no list prints no approvers_file_ids_without_role line first=A1 origin=late: The warning table says that line follows a readable role read; a config with no list never prints it.
F1.3 sev=blocking trigger=B2 ac=T9.AC1 at=docs/user-guide/cli-groups.md:74 anchor=src/superclaude/cli/issue_watch/cycle.py:724 chk=nynn family=roles-only-output fix=say that a config with no list prints the role-holders-only line first=A1 origin=new: A config with roles on that still has a local file prints approvers_file static_ids instead.
F1.1 resolved
F1.2 resolved
F1.3 resolved
