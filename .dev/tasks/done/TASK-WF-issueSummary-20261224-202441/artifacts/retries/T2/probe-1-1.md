7c2d8de09744d710429b63d69d1d453b8adecf61
family quoted-key-own-quote: the quote that opens a quoted key is counted as open unless it touches the listed word
family value-reach: the reach limit cuts a quoted value before its closing mark
search: grep -n -E "own|_read_marks|stop" src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py
before:
9:not a proof that a text holds no secret: they cover well-known token shapes, a
42:# A quoted or underscore-joined name takes only a colon or equals sign, on its own line.
69:def _read_marks(is_open: dict[str, bool], text: str, start: int, end: int) -> None:
116:        own = named[1]  # the quote that closes a quoted name, as in JSON
117:        new_shape = bool(own) or before == "_"
118:        end = named.start() - 1 if own and before == own else named.start()
119:        _read_marks(is_open, text, read, end)
128:        stop = start + _VALUE_REACH
129:        quoted = _QUOTED.match(text, start, stop)
133:            token = _UNQUOTED.match(text, start, stop)[0]
coupled: the newline reset in _read_marks, which the end position feeds
after:
9:not a proof that a text holds no secret: they cover well-known token shapes, a
42:# A quoted or underscore-joined name takes only a colon or equals sign, on its own line.
46:_UNQUOTED_REACH = 500
70:def _read_marks(is_open: dict[str, bool], text: str, start: int, end: int) -> None:
121:        # Read to the end of the name, so a quoted key's own two quotes cancel out.
122:        _read_marks(is_open, text, read, named.end())
132:            token = _UNQUOTED.match(text, start, start + _UNQUOTED_REACH)[0]
