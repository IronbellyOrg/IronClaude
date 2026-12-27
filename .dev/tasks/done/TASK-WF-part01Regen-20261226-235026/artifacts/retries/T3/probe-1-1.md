08952a593787640f06f2ea6a614578f806b96193

## family new-command-inventory
defect form: a new top-level command is registered on main but a list that must name every top-level command does not name it, so the test that compares the list with the registered commands fails
command: grep -n -c -E "dev-archive|dev_archive" tests/cli/test_cli_registration.py src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md docs/testing/release/G06-pr-git-closeout.md
before:
  tests/cli/test_cli_registration.py:0
  src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:0
  docs/testing/release/G06-pr-git-closeout.md:0
coupled sites: the roster set of tests/cli/test_cli_registration.py; the covers and paths cells of row G06 in the release-testing catalogue; the step headings of docs/testing/release/G06-pr-git-closeout.md
after:
  tests/cli/test_cli_registration.py:1
  src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md:1
  docs/testing/release/G06-pr-git-closeout.md:5
