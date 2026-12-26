ae62d9688cc8be8d12eabd4f565f3c6a740e4c94
family: opener-follow-set-too-wide
defect form: the check on the character after a heredoc tag accepts every `\s` character, though the stated rule names only a blank, a tab, a shell operator and the line end.
command: grep -n -F -e '(?![^' -e 'blank, a shell operator' .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py .dev/eval-workspaces/exp-cost-recording/README.md
before:
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:271: comment that states the rule (a blank, a shell operator or the line end)
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:273: the pattern, with the lookahead `(?![^\s;&|<>()])`
.dev/eval-workspaces/exp-cost-recording/README.md:61: the README sentence that states the rule
after: .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:271: comment unchanged (it already names a blank, a shell operator or the line end)
after: .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:273: the pattern, with the lookahead `(?![^ \t;&|<>()])`
after: .dev/eval-workspaces/exp-cost-recording/README.md:61: sentence unchanged
coupled sites: sessions.py:271 (comment) and README.md:61 (rule sentence) state the rule the pattern at sessions.py:273 must follow; the docstring of `_executed` names "more text glued to the tag". The new test cases go into tests/test_totals_calls.py.
