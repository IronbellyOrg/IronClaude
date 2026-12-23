65a51465bacd5dca29a6aff0f2b2017e57ac58ad

## staging-raw-left

defect form: a capture ends without publishing and the unredacted staged file is not deleted.

command: grep -n -E -e '_published|unlink|_raw\b' -- src/superclaude/cli/evidence/spool.py

before:
137:        self._raw: Path | None = None
141:        self._published = False
175:            if not self._published:
177:                    self._clean.unlink(missing_ok=True)
181:                    os.chmod(self._raw, mode)
182:                    os.link(self._raw, source)
183:                    self._raw.unlink()
189:        self._raw = self.staging / f"{uuid.uuid4().hex}.raw"
190:        return _create(self._raw)
208:        self._raw, self._source = staged, (source, stat.S_IMODE(mode))
214:            self._clean = self._raw.with_suffix(".clean")
215:            with open(self._raw, "rb") as source, _create(self._clean) as target:
270:                saved.unlink(missing_ok=True)
273:        self._published = True
274:        clean.unlink()
275:        self._raw.unlink()

after:
137:        self._raw: Path | None = None
141:        self._published = False
175:            if not self._published:  # nothing unredacted may stay behind
177:                    self._clean.unlink(missing_ok=True)
181:                    os.chmod(self._raw, mode)
182:                    os.link(self._raw, source)
183:                    self._raw.unlink()
184:                elif self._raw:
185:                    self._raw.unlink(missing_ok=True)
191:        self._raw = self.staging / f"{uuid.uuid4().hex}.raw"
192:        return _create(self._raw)
210:        self._raw, self._source = staged, (source, stat.S_IMODE(mode))
216:            self._clean = self._raw.with_suffix(".clean")
217:            with open(self._raw, "rb") as source, _create(self._clean) as target:
272:                saved.unlink(missing_ok=True)
275:        self._published = True
276:        clean.unlink()
277:        self._raw.unlink()

coupled sites: Capture.__exit__, open_staging, import_file (imported files must be moved back), publish; module docstring of spool.py; tests/evidence/test_spool.py.

## chunk-split-leak

defect form: a long line with no byte outside the token set is written out whole at the read-chunk boundary, so a token across the boundary is never matched.

command: grep -n -E -e '_TOKEN_BYTES|_CHUNK|cut|carry' -- src/superclaude/cli/evidence/secrets.py

before:
35:# shortcut: a key whose every line carries a log prefix is redacted at its header only;
53:_CHUNK = 1 << 20
54:# Every byte a token or a key header can hold: a long line is never cut inside a run.
55:_TOKEN_BYTES = b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_.- "
70:    carry = b""
71:    while chunk := source.readline(_CHUNK):
72:        data, carry = carry + chunk, b""
73:        if len(chunk) == _CHUNK and not data.endswith(b"\n"):
74:            cut = len(data.rstrip(_TOKEN_BYTES))
75:            if cut:
76:                data, carry = data[:cut], data[cut:]
78:    if carry:
79:        yield carry

after:
47:_CHUNK = 1 << 20
50:_TOKEN_BYTES = _RUN_BYTES + b". "
52:# shortcut: a JWT with one part longer than this can be cut in two; raise it if one does.
66:def _cut_run(data: bytes) -> tuple[int, bool]:
67:    """Where to cut a run too long to hold, and whether a token may go on past it.
69:    The cut leaves ``_WINDOW`` bytes, moved past any token or key end marker it would
72:    cut, unfinished = len(data) - _WINDOW, False
79:        if start < cut < end:
80:            cut, unfinished = end, is_token and end == len(data)
81:    return cut, unfinished
86:    carry, in_token = b"", False
87:    while chunk := source.readline(_CHUNK):
88:        full = len(chunk) == _CHUNK and not chunk.endswith(b"\n")
92:        data, carry = carry + chunk, b""
94:            cut = len(data.rstrip(_TOKEN_BYTES))
95:            if len(data) - cut > _WINDOW:
96:                cut, in_token = _cut_run(data)
97:            data, carry = data[:cut], data[cut:]
100:    if carry:
101:        yield carry

coupled sites: secrets._pieces, secrets.sanitize (consumes the pieces; redact() goes through it), the END-marker search (must not be split either); tests/evidence/test_redaction.py.

## key-body-prefix

defect form: lines after a private-key header are redacted only if they match a key-body shape, so a log prefix leaves the body in the clear.

command: grep -n -E -e '_KEY_BODY|_KEY_REST|in_key|mid_line' -- src/superclaude/cli/evidence/secrets.py

before:
30:_KEY_REST = (
37:_KEY_BODY = re.compile(
41:_KEY_REST_RE = re.compile(_KEY_REST)
46:        (name, re.compile(rx.pattern + _KEY_REST) if name == "private-key" else rx)
96:    prior = in_key = mid_line = False
102:        if in_key:
103:            body = (_KEY_REST_RE if mid_line else _KEY_BODY).match(piece)
104:            ended = _KEY_END.search(body[0]) is not None
105:            if ended or mid_line or body.end() == len(piece):
107:                in_key = not ended and piece in (b"", b"\n")
109:                in_key = False
114:                    in_key = at_end and _KEY_END.search(match[0]) is None
118:        mid_line = not ends_line

after:
31:_KEY_REST = (
40:        (name, re.compile(rx.pattern + _KEY_REST) if name == "private-key" else rx)
118:    prior = in_key = False
124:            in_key
129:            in_key = end is None
133:                    in_key = _KEY_END.search(piece, match.start()) is None

coupled sites: secrets.sanitize, _KEY_REST (same-line redaction in _REDACTORS), _marked; tests/evidence/test_redaction.py, whose "indented-unterminated" case expects text after an unterminated key to survive.
