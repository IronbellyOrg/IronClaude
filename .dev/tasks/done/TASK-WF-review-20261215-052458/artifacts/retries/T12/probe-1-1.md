70944aa28d9548463a180a79f514482ee6387a7f
family: wave0-private-folder
defect form: a later step relies on a shell variable that an earlier command set
command: grep -n -F -e '$WORK' -e 'mktemp' -- src/superclaude/skills/sc-release-testing-protocol/SKILL.md src/superclaude/skills/sc-release-testing-protocol/refs/run.md src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md
before: SKILL.md:64 sets WORK once with no instruction to print it; run.md:14 and run.md:46 and the stubs use $WORK
coupled sites: refs/run.md lines 14 and 46, templates/assignees.md, evidence.md, waiver.md (all use the placeholder $WORK, resolved by the Wave 0 rule); refs/helpers.md:8 names mktemp -d for the helper result file with no variable
after:
64:- **Wave 0, intake.** Run the commands of its row in that order. No `origin`, or a URL that is not a GitHub owner/rep
