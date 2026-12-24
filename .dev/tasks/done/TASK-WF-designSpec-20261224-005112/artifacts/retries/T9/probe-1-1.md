3068169e52b137516b523266a2f234155f0e45bb

family: guide-coverage
form: the command guide leaves out items the criterion lists
command: grep -n -e IronbellyGroup -e approver_is_launch_account -e 'config was refused' docs/user-guide/cli-groups.md
before:
(no hits)
coupled: docs/designs/issue-watcher.md

family: roles-only-output
form: a line of check-config output is described without the no-list case
command: grep -n -e 'role holders only' -e approvers_file_ids_without_role docs/user-guide/cli-groups.md docs/designs/issue-watcher.md
before:
docs/user-guide/cli-groups.md:74
docs/designs/issue-watcher.md:1027
coupled: src/superclaude/cli/issue_watch/cycle.py (roster_report)
after:
docs/user-guide/cli-groups.md:82
docs/user-guide/cli-groups.md:74
docs/designs/issue-watcher.md:1027
