5901665934defed56b343be2430f318361cfaa84
family malformed-line-skip (F1.1)
defect form: a damaged line that reaches the table code
search command: grep -n -E -e "asked_at|pipeline|_git|def _line" src/superclaude/cli/review/decide/invoke/shadow.py
before-output: src/superclaude/cli/review/decide/invoke/shadow.py:52 src/superclaude/cli/review/decide/invoke/shadow.py:59 src/superclaude/cli/review/decide/invoke/shadow.py:89
coupled sites: tests/review/decide/test_shadow_tally.py
after: src/superclaude/cli/review/decide/invoke/shadow.py:53 src/superclaude/cli/review/decide/invoke/shadow.py:66 src/superclaude/cli/review/decide/invoke/shadow.py:78 src/superclaude/cli/review/decide/invoke/shadow.py:81 src/superclaude/cli/review/decide/invoke/shadow.py:95 src/superclaude/cli/review/decide/invoke/shadow.py:101 src/superclaude/cli/review/decide/invoke/shadow.py:107 src/superclaude/cli/review/decide/invoke/shadow.py:114 src/superclaude/cli/review/decide/invoke/shadow.py:155
family quoted-path-dropped (F1.2)
defect form: a path read from quoted git output
search command: grep -n -E -e "ls-tree" src/superclaude/cli/review/decide/invoke/shadow.py
before-output: src/superclaude/cli/review/decide/invoke/shadow.py:78
coupled sites: tests/review/decide/test_shadow_tally.py
after: src/superclaude/cli/review/decide/invoke/shadow.py:3 src/superclaude/cli/review/decide/invoke/shadow.py:95
