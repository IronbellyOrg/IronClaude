f6ae4baba94b29b41638989b41d1aa44835f94fb
family=precondition-overstated
defect form: a delivered text asks for more setup than the program requires
search: git grep --untracked -n -E 'route-proof|route proof' -- src/superclaude/cli/eval docs/guides tests/cli/eval
before:
src/superclaude/cli/eval/suites/handoff_command_smoke.yaml:22
coupled sites: none found
after: handoff_command_smoke.yaml:22-23 (release minimum)
