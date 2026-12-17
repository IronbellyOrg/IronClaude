428deddc0a056a6af36de1321d3c9b7f3532879a
family: installed-commit
defect form: a recipe tells how to read the installed commit and works on only one of the two install paths
command: grep -n -F -e "rev-parse HEAD" -e "installed commit" -e "local-archive" -- src/superclaude/skills/sc-release-testing-protocol/SKILL.md src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md src/superclaude/skills/sc-release-testing-protocol/refs/run.md src/superclaude/commands/release-testing.md
before: helpers.md:37 only
coupled sites: none else (grep shows one site)
after:
src/superclaude/skills/sc-release-testing-protocol/refs/helpers.md:37:- The installed commit: read it in the clone the candidate was installed from, with `git rev-parse H
