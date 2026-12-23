eccea89c6712372eb59cd470007133d84538ce93

## Family: lint-diagnostic-lost

defect form: a lint line is kept only when a pattern recognizes its format, so a diagnostic in another format is dropped even from a short output.

command:

```
grep -n -E -e '_LINT_DIAGNOSTIC|pick\.keep\.add' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
287:_LINT_DIAGNOSTIC = re.compile(
328:                pick.keep.add(END, last)
335:                pick.keep.add(FAILING, number - 1)
336:                pick.keep.add(FAILING, number)
339:                pick.keep.add(REST, number)
341:        elif _LINT_DIAGNOSTIC.match(text):
343:            pick.keep.add(REST if b": note: " in text else FAILING, number)
349:                _LINT_DIAGNOSTIC.match(part) or _LINT_FAILED.match(part)
355:                pick.keep.add(OUTCOME, line)
359:            pick.keep.add(END, number)
377:            pick.keep.add(START, number)
379:            pick.keep.add(FAILING, number)
381:                pick.keep.add(REST, line)
384:            pick.keep.add(REST, number)
388:        pick.keep.add(OUTCOME, last)
390:        pick.keep.add(END, number)
403:        pick.keep.add(WHOLE, number)
407:            pick.keep.add(END, number)
409:            pick.keep.add(REST, number)
540:        pick.keep.add(REST, number)
542:            pick.keep.add(FAILING, number)
547:                pick.keep.add(FAILING, number)
566:            pick.keep.add(OUTCOME, line)
617:            pick.keep.add(START, number)
619:            pick.keep.add(FAILING, number)
639:            pick.keep.add(OUTCOME, line)
641:        pick.keep.add(END, number)
```

coupled sites: `_lint`; tests/evidence/test_summarize_lint.py and test_summarize_inputs.py.
after:

```
287:_LINT_DIAGNOSTIC = re.compile(
329:        pick.keep.add(REST, number)
332:                pick.keep.add(END, last)
339:                pick.keep.add(FAILING, number - 1)
340:                pick.keep.add(FAILING, number)
343:                pick.keep.add(REST, number)
345:        elif _LINT_DIAGNOSTIC.match(text):
347:            pick.keep.add(REST if b": note: " in text else FAILING, number)
353:                _LINT_DIAGNOSTIC.match(part) or _LINT_FAILED.match(part)
359:                pick.keep.add(OUTCOME, line)
363:            pick.keep.add(END, number)
381:            pick.keep.add(START, number)
383:            pick.keep.add(FAILING, number)
385:                pick.keep.add(REST, line)
388:            pick.keep.add(REST, number)
392:        pick.keep.add(OUTCOME, last)
394:        pick.keep.add(END, number)
407:        pick.keep.add(WHOLE, number)
411:            pick.keep.add(END, number)
413:            pick.keep.add(REST, number)
544:        pick.keep.add(REST, number)
546:            pick.keep.add(FAILING, number)
551:                pick.keep.add(FAILING, number)
570:            pick.keep.add(OUTCOME, line)
621:            pick.keep.add(START, number)
623:            pick.keep.add(FAILING, number)
643:            pick.keep.add(OUTCOME, line)
645:        pick.keep.add(END, number)
```
