eccea89c6712372eb59cd470007133d84538ce93

## Family: lint-location-lost

defect form: the line that names where a failure is gets a lower keep rank than the line that names it, so it can be dropped.

command:

```
grep -n -E -e 'REST if more|_LINT_DIAGNOSTIC|FAILING' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
43:OUTCOME, FAILING, END, START, REST, WHOLE = range(6)  # WHOLE: only if all fits
87:_FAILING = re.compile(
122:            seen.failing = any(map(_FAILING.match, line.split(b"\r")))
221:_PY_FAILING = re.compile(rb".*(?:::\S+ (?:FAILED|ERROR)\b|\] (?:FAILED|ERROR) )|!{3,} ")
234:            pick.failing = any(map(_PY_FAILING.match, parts))
262:            keep.add(FAILING if failed else REST, number)
268:        keep.ranks[FAILING] = names
282:_LINT_DIAGNOSTIC = re.compile(
321:        elif _LINT_DIAGNOSTIC.match(text):
324:            pick.keep.add(REST if more else FAILING, number)
329:                _LINT_DIAGNOSTIC.match(part) or _LINT_FAILED.match(part)
359:            pick.keep.add(FAILING, number)
520:            pick.keep.add(FAILING, number)
592:        if _TRANSCRIPT_MATCH.search(text) or any(map(_FAILING.match, parts)):
593:            pick.keep.add(FAILING, number)
717:    (FAILING, _LONG), (END, _LONG), (START, _LONG),
718:    (FAILING, BYTE_LIMIT), (END, BYTE_LIMIT), (START, BYTE_LIMIT), (REST, BYTE_LIMIT),
783:        printed, failing = set(numbers), keep.ranks[FAILING]
```

coupled sites: `_lint`, `_take`, `_blocks` (the elided count); tests/evidence/test_summarize_lint.py.

## Family: docstring-order

defect form: the module description states an order the priority list does not follow.

command:

```
grep -n -E -e 'after both ends|_ORDER' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
19:- A failure line over 1,000 bytes goes in after both ends, and is counted if it does
715:_ORDER = (
763:        for rank, longest in _ORDER:
```

coupled sites: the module docstring, `_ORDER`.
after:

```
43:OUTCOME, FAILING, END, START, REST, WHOLE = range(6)  # WHOLE: only if all fits
87:_FAILING = re.compile(
122:            seen.failing = any(map(_FAILING.match, line.split(b"\r")))
163:        self.tails = _Numbers()  # location lines: kept only with the line above
222:_PY_FAILING = re.compile(rb".*(?:::\S+ (?:FAILED|ERROR)\b|\] (?:FAILED|ERROR) )|!{3,} ")
235:            pick.failing = any(map(_PY_FAILING.match, parts))
263:            keep.add(FAILING if failed else REST, number)
269:        keep.ranks[FAILING] = names
283:_LINT_DIAGNOSTIC = re.compile(
322:        elif _LINT_DIAGNOSTIC.match(text):
325:            if location and number - 1 in pick.keep.ranks[FAILING]:
326:                pick.keep.add(FAILING, number)
327:                pick.keep.tails.add(number)
330:                pick.keep.add(REST if more else FAILING, number)
335:                _LINT_DIAGNOSTIC.match(part) or _LINT_FAILED.match(part)
365:            pick.keep.add(FAILING, number)
526:            pick.keep.add(FAILING, number)
598:        if _TRANSCRIPT_MATCH.search(text) or any(map(_FAILING.match, parts)):
599:            pick.keep.add(FAILING, number)
721:_ORDER = (
723:    (FAILING, _LONG), (END, _LONG), (START, _LONG),
724:    (FAILING, BYTE_LIMIT), (END, BYTE_LIMIT), (START, BYTE_LIMIT), (REST, BYTE_LIMIT),
734:    tails: _Numbers,
739:    A line in ``tails`` goes in together with the line above it, or not at all.
750:        if head and head[0] == number - 1 and number in tails:
752:        elif number + 1 in tails and any(number + 1 in n for n in wanted):
778:    whole = _take(raw, chosen, keep.ranks, BYTE_LIMIT, room, keep.tails)
781:        for rank, longest in _ORDER:
782:            _take(raw, chosen, [keep.ranks[rank]], longest, room, keep.tails)
801:        printed, failing = set(numbers), keep.ranks[FAILING]
802:        heads = sum(n in failing and n not in keep.tails for n in numbers)
803:        elided = failing.size - keep.tails.size - heads
```
