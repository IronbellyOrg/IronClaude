cfb6621d3deb3b5f7fe5944fb8f38942153d5272
family missing-paired-command
  defect form: a protocol skill folder with no command file of the same name
  command: grep -n -E -e "^## Activation" -- src/superclaude/commands/release-prep.md
  before: no such file
  coupled sites: Makefile lint-architecture checks 1, 2 and 6
  after: 67:## Activation|
