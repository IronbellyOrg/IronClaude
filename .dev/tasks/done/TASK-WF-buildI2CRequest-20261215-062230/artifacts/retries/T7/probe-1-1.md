5a561bcf596ae217c70f084db03bc877996dd21d
family: dir-value-in-some-rows-only
defect form: the dir= value named in SKILL.md and intake.md but not in the command and user guide rows
search: grep -n -F "dir=" src/superclaude/commands/iteration-plan.md docs/user-guide/commands.md src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md
coupled sites: tests check_options (command test) and check_terms_defined (protocol test)
