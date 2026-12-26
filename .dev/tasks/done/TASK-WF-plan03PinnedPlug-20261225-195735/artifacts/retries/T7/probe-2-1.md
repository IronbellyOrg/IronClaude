b497197735c723616128f5854fab256b590f66b6

## family: both-on-line-every-run

defect form: the guide says the installer prints the "both copies are on" line on every run, while the plugin step returns before that line is built when the `claude` program is not found.

command: grep -n -E -e "every run|on every run" -- docs/getting-started/installation.md src/superclaude/cli/install_user_setup.py

before:
docs/getting-started/installation.md:354:| IronClaude plugin catalog (pinned third-party plugins such as Ponytail; rewritten on every run) | `~/.claude/ironclaude-marketplace/` |
docs/getting-started/installation.md:474:whether it or you added it, and prints a line on every run while both are on. To
docs/getting-started/installation.md:637:every run, the installer may not reach the Ponytail install. Such a workspace
src/superclaude/cli/install_user_setup.py:19:  ~/.claude/ironclaude-marketplace/ on every run, and each entry pins a commit,
src/superclaude/cli/install_user_setup.py:461:    # The unpinned Understand-Anything copy is the user's to remove: every run

after:
docs/getting-started/installation.md:354:| IronClaude plugin catalog (pinned third-party plugins such as Ponytail; rewritten on every run) | `~/.claude/ironclaude-marketplace/` |
docs/getting-started/installation.md:474:whether it or you added it, and, while both are on, prints a line on every run
docs/getting-started/installation.md:637:every run, the installer may not reach the Ponytail install. Such a workspace
src/superclaude/cli/install_user_setup.py:19:  ~/.claude/ironclaude-marketplace/ on every run, and each entry pins a commit,
src/superclaude/cli/install_user_setup.py:461:    # The unpinned Understand-Anything copy is the user's to remove: every run

coupled sites:
- docs/getting-started/installation.md:474 (the sentence being fixed).
- docs/getting-started/installation.md:354 and :637, and src/superclaude/cli/install_user_setup.py:19: other subjects (the catalogue, Ponytail), present before this task; not edited.
- src/superclaude/cli/install_user_setup.py:461: a code comment of Task 4 that sits after the early return for a missing `claude` program, so it describes the runs that reach it; outside this task's file, not edited.
- CHANGELOG.md: Task 8 has not run; its entry will state the same limit.
