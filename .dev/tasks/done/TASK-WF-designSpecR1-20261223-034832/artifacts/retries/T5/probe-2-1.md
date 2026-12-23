eccea89c6712372eb59cd470007133d84538ce93

## Family: false-pass

defect form: a failing signal in the output does not stop `pass` (a success match skips the failure check, or a later plain failure line is ignored).

command:

```
grep -n -E -e 'pick\.failing|_LINT_PASSED|_FAILING_LINE\.match|_DIFF_FAILED\.match|final|failed = ' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
179:        if not pick.failing:
180:            pick.failing = any(
181:                _FAILING_LINE.match(part) or _PY_FAILING.match(part)
189:            pick.failing |= section == "trace"
200:            pick.failing |= bool(_PY_FAILED.search(text))
207:            failed = text.startswith((b"FAILED ", b"ERROR "))
209:            pick.failing |= failed
245:_LINT_PASSED = re.compile(
265:            pick.failing = True
266:        if _LINT_PASSED.fullmatch(text):
268:        elif not pick.failing:
269:            pick.failing = any(
272:                or _FAILING_LINE.match(part)
313:        if not pick.failing:
314:            pick.failing = any(
315:                _FAILING_LINE.match(part) or _FAILING_WORD.match(part)
338:        pick.failing |= bool(_DIFF_FAILED.match(text))
440:_VERDICT_LEAD = rb"(?i)[\s#>*_{\"'`-]*(?:(?:overall|final)\W+)?verdict(?![a-z])"
473:                failed = failed or (number, text)
478:    pick.failing = failed is not None
479:    pick.recognized = pick.failing or (passed and not unclear)
488:    rb"(?i)[\s#>*_-]*(?:(?:final|overall)\s+)?result\b[\s*_]*[:=]"
528:    failed, unknown, final = None, False, None  # final: was the pass a JSON line?
543:                final = is_json
546:                failed = failed or (number, text)
548:            if part.strip() and (final is False or (final and is_json)):
549:                final = None  # the run went on after the pass
550:    pick.failing = failed is not None
551:    pick.recognized = pick.failing or (final is not None and not unknown)
630:    if pick.failing or exit_code:
```

coupled sites: `_pytest`, `_lint`, `_command`, `_diff`, `_review`, `_transcript`, `_result`; tests/evidence/test_summarize_never_pass.py.

## Family: unbounded-buffer

defect form: a list in the summarizer grows with the input and has no limit.

command:

```
grep -n -E -e 'append\(|deque\(|list\[|blanks|body \+=' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
71:def _segments(text: bytes) -> list[bytes]:
87:def _count(tally: list[int], number: int) -> None:
98:        self.buckets: list[dict[int, bytes]] = [{} for _ in range(4)]
142:    lead: list[bytes] = field(default_factory=list)
143:    text: list[bytes | _Elided] | None = None
174:    keep, tail = pick.keep, deque(maxlen=40)
178:        tail.append((number, text))
256:    pick, tail, last = Pick(passed=False), deque(maxlen=40), None
258:        tail.append((number, text))
296:    pick, tail, before = Pick(), deque(maxlen=40), deque(maxlen=2)
299:        tail.append((number, text))
312:        before.append((number, text))
375:        self.blanks: list[bytes] = []  # part of the body only if more text follows
379:            self.blanks.append(chunk)
381:        for part in (*self.blanks, chunk):
385:        self.blanks.clear()
387:    def close(self) -> list[bytes | _Elided]:
390:            return [self.head, *map(_clean, self.blanks[1:])]
392:        return [elided, *map(_clean, self.blanks)]
406:            body.append(item)
527:    pick, tail, result, last = Pick(), deque(maxlen=30), None, None
530:        tail.append((number, text))
638:) -> tuple[dict[int, bytes], list[list[int]]]:
674:) -> tuple[list[bytes], int, bool] | None:
689:    body: list[bytes] = []
696:        body.append(f"@@ raw {numbers[start]}-{number} sha256={digest}".encode())
697:        body += excerpt
706:        body.append(f"@@ cut {cut} lines; see raw".encode())
708:        body.append(f"failures-elided: {failures} raw: {first}-{last}".encode())
```

coupled sites: `_Slot.feed`/`close` (the only unlimited list), `_prompt.emit` (limited), `Keep` (limited), the `tail`/`before` deques (limited); tests/evidence/test_summarize_pytest.py memory test, test_summarize_prompt.py.

## Family: cr-split

defect form: a CR is rewritten as the two characters backslash-r before lines are split, so a literal backslash-r in output counts as a line break.

command:

```
grep -n -F -e '\r' -e '_segments(' -e '_clean(' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
42:def _clean(line: bytes) -> bytes:
43:    """The line as a summary holds it: no line end, any other CR spelled ``\\r``."""
44:    if line.endswith(b"\r\n"):
48:    return line.replace(b"\r", b"\\r")
63:            yield number, _clean(chunk)
71:def _segments(text: bytes) -> list[bytes]:
73:    return _ANSI.sub(b"", text).split(b"\\r")
182:                for part in _segments(text)
273:                for part in _segments(text)
316:                for part in _segments(text)
410:            lead = _clean(chunk)
417:                slot = _Slot(name, label, _clean(chunk))
421:                emit([_clean(chunk)])
426:            emit([_clean(chunk)])
464:        for part in _segments(text):
537:        for part in _segments(text):
735:        _clean(line + b"\n")
739:    command = command.replace("\r", "\\r").replace("\n", "\\n")
```

coupled sites: `_clean`, `_lines`, `_segments` and its callers `_pytest`, `_lint`, `_command`, `_review`, `_transcript`; `_diff` (checks the cleaned line); `_Slot` and `_prompt` (`_clean` only, no failure check); the argv line in `summarize` (display only).

## After the fix

### false-pass

after:

```
182:        if not pick.failing:
183:            pick.failing = any(
184:                _FAILING_LINE.match(_PY_PASSED_ID.sub(b"", part))
193:            pick.failing |= section == "trace"
204:            pick.failing |= bool(_PY_FAILED.search(text))
211:            failed = text.startswith((b"FAILED ", b"ERROR "))
213:            pick.failing |= failed
249:_LINT_PASSED = re.compile(
273:            pick.failing = True
274:        pick.passed |= bool(_LINT_PASSED.fullmatch(text))
275:        if not pick.failing:
276:            pick.failing = any(
279:                or _FAILING_LINE.match(part)
321:        if not pick.failing:
322:            pick.failing = any(
323:                _FAILING_LINE.match(part) or _FAILING_WORD.match(part) for part in parts
346:            pick.failing |= any(map(_DIFF_FAILED.match, parts))
458:_VERDICT_LEAD = rb"(?i)[\s#>*_{\"'`-]*(?:(?:overall|final)\W+)?verdict(?![a-z])"
493:                failed = failed or (number, text)
498:    pick.failing = failed is not None
499:    pick.recognized = pick.failing or (passed and not unclear)
508:    rb"(?i)[\s#>*_-]*(?:(?:final|overall)\s+)?result\b[\s*_]*[:=]"
549:    failed, unknown, final = None, False, None  # final: was the pass a JSON line?
563:            if final and not is_json:  # plain output after a passing JSON result
564:                if _FAILING_LINE.match(part) or _FAILING_WORD.match(part):
565:                    failed = failed or (number, text)
567:                final = is_json
570:                failed = failed or (number, text)
572:            if part.strip() and (final is False or (final and is_json)):
573:                final = None  # the run went on after the pass
574:    pick.failing = failed is not None
575:    pick.recognized = pick.failing or (final is not None and not unknown)
654:    if pick.failing or exit_code:
```

### unbounded-buffer

after:

```
72:def _segments(line: bytes) -> list[bytes]:
88:def _count(tally: list[int], number: int) -> None:
99:        self.buckets: list[dict[int, bytes]] = [{} for _ in range(4)]
143:    lead: list[bytes] = field(default_factory=list)
144:    text: list[bytes | _Elided] | None = None
177:    keep, tail = pick.keep, deque(maxlen=40)
181:        tail.append((number, text))
264:    pick, tail, last = Pick(passed=False), deque(maxlen=40), None
266:        tail.append((number, text))
304:    pick, tail, before = Pick(), deque(maxlen=40), deque(maxlen=2)
307:        tail.append((number, text))
320:        before.append((number, text))
385:        self.blanks: list[bytes] = []
390:            if len(self.blanks) < LINE_LIMIT + 3 and self.held <= BYTE_LIMIT:
391:                self.held += len(_clean(chunk)) if self.blanks else 0
392:                self.blanks.append(chunk)
400:            self.blanks.clear()
405:    def close(self) -> list[bytes | _Elided]:
408:            return [self.head, *map(_clean, self.blanks[1:])]
410:        return [elided, *map(_clean, self.blanks)]
424:            body.append(item)
548:    pick, tail, result, last = Pick(), deque(maxlen=30), None, None
551:        tail.append((number, text))
662:) -> tuple[dict[int, bytes], list[list[int]]]:
698:) -> tuple[list[bytes], int, bool] | None:
713:    body: list[bytes] = []
720:        body.append(f"@@ raw {numbers[start]}-{number} sha256={digest}".encode())
721:        body += excerpt
730:        body.append(f"@@ cut {cut} lines; see raw".encode())
732:        body.append(f"failures-elided: {failures} raw: {first}-{last}".encode())
```

### cr-split

after:

```
42:def _clean(line: bytes) -> bytes:
43:    """The line as a summary holds it: no line end, any other CR spelled ``\\r``."""
44:    if line.endswith(b"\r\n"):
48:    return line.replace(b"\r", b"\\r")
64:            yield number, _clean(chunk), _segments(chunk)
72:def _segments(line: bytes) -> list[bytes]:
74:    return _ANSI.sub(b"", line).removesuffix(b"\n").split(b"\r")
391:                self.held += len(_clean(chunk)) if self.blanks else 0
428:            lead = _clean(chunk)
435:                slot = _Slot(name, label, _clean(chunk))
439:                emit([_clean(chunk)])
444:            emit([_clean(chunk)])
759:        _clean(line + b"\n")
763:    command = command.replace("\r", "\\r").replace("\n", "\\n")
```
