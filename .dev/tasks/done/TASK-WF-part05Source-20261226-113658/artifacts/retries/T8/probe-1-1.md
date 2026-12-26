136e882a9b155a49f38f3d3309ad4eb58ec165b1
family: changelog-install-all-exit
defect form: a sentence of the new changelog entry states an exit code 1 without the condition under which the code gives it (a keyed server that is already registered and up to date succeeds with its variable unset)
command: sed -n '7,15p' CHANGELOG.md | grep -n -i -e 'exit code' -e 'install all' (line numbers shown as file lines)
before:
9:- The gateway step of `superclaude mcp` now fails, with exit code 1, when the AIRIS gateway is not healthy or is not registered in the user's settings with the gateway's address and transport, and it says what is missing.
13:- When the variable is not set, a server that is not already registered and up to date is not registered, an older registration of it is kept, and the command ends with exit code 1; a dry run only reports this. "Install all" without the keys therefore ends with exit code 1, after installing the other servers.
coupled sites: CHANGELOG.md:13 (the install-all sentence; edited). CHANGELOG.md:9 states exit code 1 for the gateway step with its two conditions and is true as written; not edited. The first sentence of CHANGELOG.md:13 already carries the condition; not edited. The guide sentence at docs/user-guide/mcp-installation.md:148 was corrected in Task 7 and makes no install-all statement.
after:
after: 9:- The gateway step of `superclaude mcp` now fails, with exit code 1, when the AIRIS gateway is not healthy or is not registered in the user's settings with the gateway's address and transport, and it says what is missing.
after: 13:- When the variable is not set, a server that is not already registered and up to date is not registered, an older registration of it is kept, and the command ends with exit code 1; a dry run only reports this. So "Install all" without the keys ends with exit code 1 when a server that needs a key is not already registered and up to date; the other servers are still installed.
