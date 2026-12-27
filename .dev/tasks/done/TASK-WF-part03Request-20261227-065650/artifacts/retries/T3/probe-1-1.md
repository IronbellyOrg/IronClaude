7ea8a1b6a3f706b68b752208d76b3ef9a7d6a6ff
families=path-strip,phrase-space,prefix-camel
search: grep -n -E '_LEADING|_PREFIX|_listed' .dev/eval-workspaces/exp-find-then-disprove/ftd/protect.py
before:
21:_LEADING = re.compile(rf"""(?<![A-Za-z0-9_])(at[*`]*=\**[\s"'`]*)(?:{_PATH}|[\w+-]+:\d+(?:-\d+)?)""")
23:_PREFIX = re.compile(r"(?:^|[\W_])(?:un|in|de|non|mis|over|re)$", re.I)
52:    return bool(_PREFIX.search(text[:start]))
55:def _listed(text, words):
64:    scanned = _PATH_LINE.sub(" ", _LEADING.sub(r"\1", raw))  # words only: never the file path
67:    if _listed(scanned, words):
after:
21:_LEADING = re.compile(rf"""[\s"'`]*(?:{_PATH}|[\w+-]+:\d+(?:-\d+)?)""")
24:_PREFIX = re.compile(r"(?:(?:^|[\W_])(?i:un|in|de|non|mis|over|re)|[a-z](?:Un|In|De|Non|Mis|Over|Re))$")
52:    path = key and _LEADING.match(raw, key.end())
60:    return bool(_PREFIX.search(text[:start]))
63:def _listed(text, words):
76:    if _listed(scanned, words):
coupled: .dev/eval-workspaces/exp-find-then-disprove/tests/test_protect.py
