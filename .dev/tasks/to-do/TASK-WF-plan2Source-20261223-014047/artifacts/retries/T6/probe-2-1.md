e303ac1f48ac2dc09a99b2c080f7d718a111b442
family packaged-path (F2.1)
defect form: a path to the packaged superclaude folder counted with the wrong number of parents
search command: git grep -n -F -e "parents[3]" -- src/superclaude/cli/review/decide/pipeline
before-output: (untracked new files are not searched by git grep; grep -n -F -e "parents[3]" src/superclaude/cli/review/decide/pipeline/resolve.py gives line 59)
coupled sites: tests/review/decide/test_preflight.py (the two tests that use the real panel files)
family symlink-write (F2.2)
defect form: a run file written with write_text, which follows a symbolic link
search command: grep -n -F -e "write_text" src/superclaude/cli/review/decide/pipeline/preflight.py src/superclaude/cli/review/decide/pipeline/resolve.py
before-output: src/superclaude/cli/review/decide/pipeline/preflight.py:469, src/superclaude/cli/review/decide/pipeline/resolve.py:139
coupled sites: the --output-dir flag of the preflight command, the guard list in commands.py (not editable by this task)
family duplicate-smoke-row (F2.3)
defect form: two different lookups of one smoke result per picker id
search command: grep -n -E -e "by_picker|for r in smoke_results" src/superclaude/cli/review/decide/pipeline/preflight.py
before-output: src/superclaude/cli/review/decide/pipeline/preflight.py:266, src/superclaude/cli/review/decide/pipeline/preflight.py:269, src/superclaude/cli/review/decide/pipeline/preflight.py:458
coupled sites: the record builder in run_preflight
