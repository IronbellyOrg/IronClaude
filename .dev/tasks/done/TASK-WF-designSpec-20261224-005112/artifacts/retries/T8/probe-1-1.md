09ed43e794633866aab6aa667e4bf81b7712edc1

family: source-mode-launch-role
form: the guide says an account approves by role while roles are off
command: grep -n -e 'approves by role' docs/designs/issue-watcher-setup.md
before:
186:| Change `approval_excluded_ids` or `approval_launch_account_allowed` | Can only restore a real role holder |
283:- **The launch account is dropped from the list.** The list file is shared by every host, so it cannot leave out each host's own login. In source mode the watcher removes the launch accounts (the
coupled: docs/designs/issue-watcher-setup.md section 3.7

family: local-edit-table-exclusions
form: the local-edit table overstates what an exclusion edit cannot do
command: grep -n -e 'real role holder' docs/designs/issue-watcher-setup.md
after:
186:| Change `approval_excluded_ids` or `approval_launch_account_allowed` | Adds nobody new: it can only remove an approver, or restore one who holds the role or is on a list this config reads |
283:- **The launch account is dropped from the list.** The list file is shared by every host, so it cannot leave out each host's own login. In source mode the watcher removes the launch accounts (the 
