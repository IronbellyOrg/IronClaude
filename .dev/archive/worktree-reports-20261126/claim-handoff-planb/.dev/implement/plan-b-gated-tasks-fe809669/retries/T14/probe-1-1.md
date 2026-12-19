fbaf488bd19966f5cecd45ddca1e34d45455242c
family address-rule-word-forms (from F1.1, review r1-1)
defect form: the orchestration send and ask branch of the guard reads only the normalised words, so a shell expansion (brace, variable, command substitution) can put a --to onto the real command line that the guard never sees.
command: git grep -n -F -e "'orchestration send' | 'orchestration ask')" -- src/superclaude/hooks/scripts/launch-level-guard.sh plugins/superclaude/hooks/scripts/launch-level-guard.sh
before:
plugins/superclaude/hooks/scripts/launch-level-guard.sh:474:                        'orche
src/superclaude/hooks/scripts/launch-level-guard.sh:474:                        'orchestra
coupled sites: the shared send and ask branch (one site for both verbs); the plugin mirror copy; tests/hooks/test_launch_level_guard_worker.py negative cases.
after review 2: the guard branch now requires the raw command to match one line of plain words and quoted strings (LL_RE_SIMPLE), replacing the dollar-brace-backtick check.
