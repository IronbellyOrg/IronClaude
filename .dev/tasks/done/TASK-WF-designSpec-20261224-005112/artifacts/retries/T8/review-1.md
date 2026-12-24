09ed43e794633866aab6aa667e4bf81b7712edc1 e07b4c31efadafb0496cf8234a2123181cecd4d9
T8.AC1 met: `docs/designs/issue-watcher-setup.md:15`
T8.AC2 met: `docs/designs/issue-watcher-setup.md:153`
T8.AC3 met: `docs/designs/issue-watcher-setup.md:180` (one other row is wrong, F1.2)
T8.AC4 met: `docs/designs/issue-watcher-setup.md:212`
T8.AC5 met: `docs/designs/issue-watcher-setup.md:290`
T8.AC6 met: `docs/designs/issue-watcher-setup.md:277`

F1.1 sev=blocking trigger=B2 ac=scope at=docs/designs/issue-watcher-setup.md:283 anchor=src/superclaude/cli/issue_watch/predicates.py:309 chk=nynn family=source-mode-launch-role fix=say that source mode runs only with roles off, so the dropped account cannot approve by role either covers="It states that everyone GitHub reports as maintain or admin can approve" first=start origin=inherited: Section 3.7 says the account the watcher runs as, dropped from the retired list, can still approve through its role; the list is now read only with roles off, where nobody approves by role. The task-added sentence "approver_roles off" makes the older sentence false.
F1.2 sev=blocking trigger=B2 ac=T8.AC3 at=docs/designs/issue-watcher-setup.md:186 anchor=src/superclaude/cli/issue_watch/predicates.py:305 chk=nynn family=local-edit-table-exclusions fix=say it adds nobody new, only removes an approver or restores one who holds the role or is on a list the config reads first=A1 origin=new: With a local list, removing an excluded id restores a listed account that holds no role, and the same change can remove an approver.
