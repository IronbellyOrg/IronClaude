65a51465bacd5dca29a6aff0f2b2017e57ac58ad

## key-body-same-line

defect form: a key header and its body on one line are redacted only while the body matches a fixed character shape, so quotes, commas, brackets or log prefixes between them leave the body in the clear.

command: grep -n -E -e '_KEY_REST|_KEY_END|in_key|_REDACTORS' -- src/superclaude/cli/evidence/secrets.py

before:
30:_KEY_END = re.compile(rb"-----END [A-Z ]*PRIVATE KEY-----")
31:_KEY_REST = (
38:_REDACTORS = sorted(
40:        (name, re.compile(rx.pattern + _KEY_REST) if name == "private-key" else rx)
75:        for name, rx in (*TOKEN_PATTERNS, ("private-key", _KEY_END))
118:    prior = in_key = False
124:            in_key
126:            end = _KEY_END.search(piece)
129:            in_key = end is None
130:        for name, rx in _REDACTORS:
133:                    in_key = _KEY_END.search(piece, match.start()) is None

after:
30:_KEY_END = re.compile(rb"-----END [A-Z ]*PRIVATE KEY-----")
32:_REDACTORS = tuple(item for item in TOKEN_PATTERNS if item[0] != "private-key")
63:        for name, rx in (*TOKEN_PATTERNS, ("private-key", _KEY_END))
98:def _drop_keys(piece: bytes, in_key: bool) -> tuple[bytes, bool, int]:
102:        if in_key:
103:            end = _KEY_END.search(piece, pos)
106:            in_key = end is None
111:            in_key = begin is not None
112:            began += in_key
114:    return b"".join(parts), in_key, began
125:    prior = in_key = False
131:        piece, in_key, hits = _drop_keys(piece, in_key)
133:        for name, rx in _REDACTORS:

coupled sites: secrets.sanitize, secrets._cut_run (uses the end-marker pattern), redact() and spool.py (callers of sanitize); tests/evidence/test_redaction.py; the pattern table stays equal to scripts/worktree_cleanup.py.

## marker-split

defect form: the prior-redaction marker is searched one piece at a time, so a piece edge inside the marker hides it and the count is a number instead of unknown.

command: grep -n -E -e '_MARKER|prior|rstrip|_TOKEN_BYTES' -- src/superclaude/cli/evidence/secrets.py

before:
36:_KEY_MARKER = b"[redacted:private-key]"
46:_MARKER = b"[redacted:"
50:_TOKEN_BYTES = _RUN_BYTES + b". "
94:            cut = len(data.rstrip(_TOKEN_BYTES))
106:    body = part.rstrip(b"\r\n")
107:    return (_KEY_MARKER if body.strip() else body) + part[len(body) :]
118:    prior = in_key = False
121:        prior = prior or _MARKER in piece
143:    return Sanitized(digest.hexdigest(), size, lines, None if prior else count)

after:
31:_KEY_MARKER = b"[redacted:private-key]"
34:_MARKER = b"[redacted:"
38:_TOKEN_BYTES = _RUN_BYTES + b". "
82:            cut = len(data.rstrip(_TOKEN_BYTES))
94:    body = part.rstrip(b"\r\n")
95:    return (_KEY_MARKER if body.strip() else body) + part[len(body) :]
125:    prior = in_key = False
129:        prior = prior or _MARKER in seen
130:        tail = seen[1 - len(_MARKER) :]
142:    return Sanitized(digest.hexdigest(), size, lines, None if prior else count)

coupled sites: secrets._pieces (makes the edges), secrets.sanitize (reads the marker); tests/evidence/test_redaction.py.
