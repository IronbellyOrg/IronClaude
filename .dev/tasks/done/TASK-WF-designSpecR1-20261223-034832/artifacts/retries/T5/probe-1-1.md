eccea89c6712372eb59cd470007133d84538ce93

## Family: false-pass

defect form: a kind can return `pass` without a recognized success signal for that kind, or while a failing signal is in the output (a later match clears an earlier failure, an unknown value counts as success, a failing line form or a bare-CR segment is not matched).

command:

```
grep -n -E -e 'pick\.failing|recognized|_FAILING_LINE|_LINT_FAILED|_PY_FAILED|_TRANSCRIPT_FAILED|_VERDICT|"pass"' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
112:    recognized: bool = True  # False: the output does not say how the run ended
139:_PY_FAILED = re.compile(rb"\b[1-9]\d* (?:failed|errors?)\b")
153:            pick.failing |= section == "trace"
158:                keep.add(FAILING if _PY_FAILED.search(outcome[1]) else END, *outcome)
160:            pick.failing |= bool(_PY_FAILED.search(text))
169:            pick.failing |= failed
181:        pick.recognized = False
197:_LINT_FAILED = re.compile(
212:            pick.failing = True
213:        pick.failing |= bool(_LINT_FAILED.match(text))
217:        pick.recognized = False
226:_FAILING_LINE = re.compile(
251:        pick.failing |= bool(_FAILING_LINE.match(text))
279:    pick.recognized = marked or not number
361:        return Pick(recognized=False, text=[note])
370:_VERDICT = re.compile(
383:        if found := _VERDICT.search(text):
385:    pick.recognized = verdict is not None
387:        pick.failing = not value.startswith((b"pass", b"compliant", b"approve"))
396:_TRANSCRIPT_FAILED = re.compile(
414:    pick.recognized = result is not None
415:    pick.failing = bool(result and _TRANSCRIPT_FAILED.search(result[1]))
488:    recognized = pick.recognized and (row.allow_empty or not empty)
490:        return "not-run", recognized
493:    if pick.failing or exit_code:
494:        return "fail", recognized
495:    return ("pass" if recognized else "error"), recognized
```

coupled sites: `_pytest` (144-184), `_lint` (202-220), `_command` (233-256), `_diff` (264-280), `_prompt` (326-365, `recognized` defaults to True), `_review` (377-389), `_transcript` (402-420), `_lines` (59-60, drops continuation chunks of over-long lines), `_result` (480-495), `KINDS` (433-441); tests under `tests/evidence/test_summarize_*.py`.

## Family: secret-leak

defect form: text that can hold a multi-line secret is redacted one line at a time, so only the line with the key header is replaced and the key body reaches the summary.

command:

```
grep -n -F -e 'redact(' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
595:            redact(line.decode("utf-8", "surrogateescape")).encode(
601:    command = " ".join(shlex.quote(redact(arg)) for arg in argv) or "(none)"
```

coupled sites: `summarize` first-lines block (593-600); the argv line (601) redacts each whole argument, so a multi-line value in one argument is already redacted as one block; `render` and the error-summary `clip` path reuse the redacted `first`.

## After the fix

### false-pass

after:

```
77:_FAILING_LINE = re.compile(
136:    recognized: bool = True  # False: the output does not say how the run ended
165:_PY_FAILED = re.compile(rb"\b[1-9]\d* (?:failed|errors?)\b")
179:        if not pick.failing:
180:            pick.failing = any(
181:                _FAILING_LINE.match(part) or _PY_FAILING.match(part)
189:            pick.failing |= section == "trace"
198:                keep.add(FAILING if _PY_FAILED.search(outcome[1]) else END, *outcome)
200:            pick.failing |= bool(_PY_FAILED.search(text))
209:            pick.failing |= failed
220:        pick.recognized = not unfinished
223:        pick.recognized = False
239:_LINT_FAILED = re.compile(
265:            pick.failing = True
268:        elif not pick.failing:
269:            pick.failing = any(
271:                or _LINT_FAILED.match(part)
272:                or _FAILING_LINE.match(part)
278:        pick.recognized = False
313:        if not pick.failing:
314:            pick.failing = any(
315:                _FAILING_LINE.match(part) or _FAILING_WORD.match(part)
338:        pick.failing |= bool(_DIFF_FAILED.match(text))
348:    pick.recognized = marked or not number
430:        return Pick(recognized=False, passed=False, text=[note])
439:_VERDICT_WORD = re.compile(rb"(?i)(?<![a-z])verdict(?![a-z])")
440:_VERDICT_LEAD = rb"(?i)[\s#>*_{\"'`-]*(?:(?:overall|final)\W+)?verdict(?![a-z])"
442:_VERDICT_PASS = re.compile(
443:    _VERDICT_LEAD + rb"[\s:=*_\"'`-]*(?:is\b[\s*_\"'`]*)?"
446:_VERDICT_FAIL = re.compile(
450:_VERDICT_STATED = re.compile(_VERDICT_LEAD + rb"[\s*_\"'`]*(?::|=|is\b)")
451:_VERDICT_HEADING = re.compile(_VERDICT_LEAD + rb"(?:\s*\([^)]*\))?[\s*_:]*")
467:                if not _VERDICT_WORD.search(part):
469:            elif _VERDICT_HEADING.fullmatch(part):
472:            if _BLOCKING.match(part) or _VERDICT_FAIL.search(part):
474:            elif _VERDICT_PASS.fullmatch(part):
476:            elif _VERDICT_STATED.match(part):
478:    pick.failing = failed is not None
479:    pick.recognized = pick.failing or (passed and not unclear)
513:        return "pass" if good else "unknown"
517:            return "pass"
542:            if said == "pass":
550:    pick.failing = failed is not None
551:    pick.recognized = pick.failing or (final is not None and not unknown)
625:    recognized = pick.recognized and (row.allow_empty or not empty)
627:        return "not-run", recognized
630:    if pick.failing or exit_code:
631:        return "fail", recognized
632:    proven = recognized and pick.passed and not pick.unread
633:    return ("pass" if proven else "error"), recognized
```

### secret-leak

after:

```
733:    redacted = redact(above_header.decode("utf-8", "surrogateescape"))
738:    command = " ".join(shlex.quote(redact(arg)) for arg in argv) or "(none)"
```
