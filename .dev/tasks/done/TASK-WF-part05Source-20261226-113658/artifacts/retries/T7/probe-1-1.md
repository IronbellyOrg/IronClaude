e55d1d639756ddef3500aaf60c351ea099cf2c57
family: unset-variable-overclaim
defect form: the guide states without exception what happens when a key variable is not set, although a registration that is already up to date is left alone with success and the other selected servers are still registered
command: grep -n -i -e 'not set' -e 'unset' -e 'nothing is registered' -e 'exit code' docs/user-guide/mcp-installation.md
before:
66:At the end of the run it performs one short cleanup step for old user-level MCP registrations: it removes only entries (and IronClaude's own leftover receipt files) that IronClaude can prove it wrote, keeps any entry it cannot prove and prints the reason (and, for a legacy launcher registration, the exact `claude mcp remove ... --scope user` command to remove it by hand). The step is bounded in time, never changes
148:- When the variable is not set, nothing is registered, an older registration of that server is kept, and the command ends with exit code 1. A dry run only reports this.
coupled sites: docs/user-guide/mcp-installation.md:148 (the sentence; edited). No other line of the guide states the unset-variable behaviour. The same statement is due in the changelog entry of Task 8, which is not written yet and will carry the corrected wording.
after:
after: 66:At the end of the run it performs one short cleanup step for old user-level MCP registrations: it removes only entries (and IronClaude's own leftover receipt files) that IronClaude can prove it wrote, keeps any entry it cannot prove and prints the reason (and, for a legacy launcher registration, the exact `claude mcp remove ... --scope user` command to remove it by hand). The step is bounded in time, never changes
after: 148:- When the variable is not set, a server that is not already registered and up to date is not registered, an older registration of it is kept, and the command ends with exit code 1. A dry run only reports this. The other servers you selected are still installed.
