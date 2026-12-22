f2f72b7cabb2a02a3c6cba6f91514acc46c6a77e
family: stale-removal-step
defect form: a sentence that says retire clears only the saved files while the changed text says dropped files are deleted too
search: grep -n -F -e "saved files" -- docs/user-guide/commands.md src/superclaude/commands/worktrees.md
before:
docs/user-guide/commands.md:962:4. Clears exactly the saved files, and nothing else.
coupled sites: docs/user-guide/commands.md lines 950 and 955 (the new text saying left-out files are deleted at retire)
after:
docs/user-guide/commands.md:962:4. Clears exactly the saved files and the files left out of the save (paths named with `--skip`, files over the limit and the not-saved gate logs), and nothing else.
