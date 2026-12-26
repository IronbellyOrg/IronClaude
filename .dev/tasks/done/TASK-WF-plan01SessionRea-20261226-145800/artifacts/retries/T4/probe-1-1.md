59fe237dcfac9fe04896733ab99b8137f0917570
family: docstring-return-order (F1.1)
defect form: a docstring states the returned tuple in an order other than the one the code returns.
command: grep -n -E -e '"""[^"]*\(' -- .dev/eval-workspaces/exp-cost-recording/expcost/sessions.py .dev/eval-workspaces/exp-cost-recording/tests/test_totals_calls.py
before:
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:37:    """Yield (line number, record) for every line of a session file or helper file."""
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:163:    """Every task record line in a text, in order, as (task id, kind); the task id of a FINAL line is empty."""
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:170:_WORD = r"""(?:"[^"]*"|'[^']*'|[^\s;&|<>()"'])+"""
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:215:    """(target, position) of the first write to a task record in a shell command, or None."""
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:272:    """(call mapping, tool input) for every tool call of a file, in file order."""
coupled sites: sessions.py:215 is the one false docstring; the code at lines 220, 225 and 226 returns (position, target) and the caller at line 244 unpacks it in that order, so only the sentence changes. Lines 37, 163 and 272 state the order their code returns (checked against lines 52, 165 and 285-288); line 170 is a pattern, not a docstring.
after:
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:37:    """Yield (line number, record) for every line of a session file or helper file."""
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:163:    """Every task record line in a text, in order, as (task id, kind); the task id of a FINAL line is empty."""
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:170:_WORD = r"""(?:"[^"]*"|'[^']*'|[^\s;&|<>()"'])+"""
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:215:    """(position, target) of the first write to a task record in a shell command, or None."""
.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:272:    """(call mapping, tool input) for every tool call of a file, in file order."""
