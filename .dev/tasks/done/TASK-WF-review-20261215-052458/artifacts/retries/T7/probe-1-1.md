aa6f12822f8fa72f1b15b6ac75307a7c8ebeb757
family: result-block-vs-marker
defect form: a rule says a waiting message ends with the DECISION NEEDED line while another says the result block is printed last
command: grep -n -F -e "very last line" -e "comes after it" -e "after the result block" -- src/superclaude/skills/sc-release-testing-protocol/SKILL.md src/superclaude/commands/release-testing.md
before: (no line orders the marker against the result block)
coupled sites: SKILL.md general rule above the reactions table, SKILL.md Return contract, commands/release-testing.md Outputs
after:
src/superclaude/skills/sc-release-testing-protocol/SKILL.md:55:Each time this session waits on the owner (the assignee table, a pull request approval, `ESCALATE
src/superclaude/skills/sc-release-testing-protocol/SKILL.md:77:Print the block of `templates/result.md` last, also after a stop (on a wait, only the `DECISION N
src/superclaude/commands/release-testing.md:54:One fixed result block, printed last and also after a stop (a stop of the skill, from its first wave on; a usage 
