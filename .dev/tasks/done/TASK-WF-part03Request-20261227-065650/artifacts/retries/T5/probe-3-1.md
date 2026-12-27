f8797dbfa94c1298e3fdd759ee4ef6e427b02691
families=marked-path
defect form: a closing `__` after the line number of a path is kept as part of the path
search: grep -n -E '_PATH|\(\?<=|_CLOSE|_OPEN' .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py
22:_KEY_FORM = r"(?<=\s)([*`]*)(\[?)({})[*`]*=\**"
33:_NO_PATH = re.compile(r"""[\s,;()\[\]{}@"'`]+""")
184:    for token in _NO_PATH.split(rest):
301:_OPEN, _CLOSE = rf'{_RUN}"', rf'"{_RUN}'
303:_PATH = r'[*`]*(?P<u>__)?(?P<path>[^\s"*`,;=]*?)(?(u)__)[*`]*(?=\s|$)'
306:    _key("trigger") + _OPEN + "(?P<trigger>.*?)" + _CLOSE + _key("path") + _PATH + _key("wrong") + _OPEN + "(?P<wrong>.*)" + _CLOSE
310:    f'(?:{_key("trigger")}{_OPEN}(?P<trigger>[^"]*){_CLOSE})?'
311:    f'(?:{_key("path")}{_PATH})?'
312:    f'(?:{_key("wrong")}{_OPEN}(?P<wrong>[^"]*){_CLOSE})?'
314:_DISPROVED = re.compile(f'(?:{_key("quote")}{_OPEN}(?P<quote>.*){_CLOSE})?')
coupled: .dev/eval-workspaces/exp-find-then-disprove/tests/test_disprove.py (the path underscore test)
after: 22:_KEY_FORM = r"(?<=\s)([*`]*)(\[?)({})[*`]*=\**"
after: 33:_NO_PATH = re.compile(r"""[\s,;()\[\]{}@"'`]+""")
after: 184:    for token in _NO_PATH.split(rest):
after: 301:_OPEN, _CLOSE = rf'{_RUN}"', rf'"{_RUN}'
after: 303:_PATH = r'[*`]*(?P<u>__)?(?P<path>[^\s"*`,;=]*?)(?(u)__)(?:[*`]|(?<=\d)__)*(?=\s|$)'
after: 306:    _key("trigger") + _OPEN + "(?P<trigger>.*?)" + _CLOSE + _key("path") + _PATH + _key("wrong") + _OPEN + "(?P<wrong>.*)" + _CLOSE
after: 310:    f'(?:{_key("trigger")}{_OPEN}(?P<trigger>[^"]*){_CLOSE})?'
after: 311:    f'(?:{_key("path")}{_PATH})?'
after: 312:    f'(?:{_key("wrong")}{_OPEN}(?P<wrong>[^"]*){_CLOSE})?'
after: 314:_DISPROVED = re.compile(f'(?:{_key("quote")}{_OPEN}(?P<quote>.*){_CLOSE})?')
