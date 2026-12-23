eccea89c6712372eb59cd470007133d84538ce93 tree=a29cf356ff9c846ce56deee65587c274bde828da
T5.AC1 met tests/evidence/conftest.py:64
T5.AC2 met tests/evidence/test_summarize_command.py:40
T5.AC3 met tests/evidence/test_summarize_prompt.py:42
T5.AC4 unmet src/superclaude/cli/evidence/summarize.py:384 F1.1 F1.2 F1.3
T5.AC5 met tests/evidence/test_summarize_review.py:14
T5.AC6 met .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/t5-memory.md:7
T5.AC7 met tests/evidence/test_summarize_command.py:63
F1.1 sev=blocking trigger=B1 ac=T5.AC4 at=src/superclaude/cli/evidence/summarize.py:384 anchor="an exit-zero run with failing output is not `pass`" chk=y,n,n,n family=false-pass fix=let any failing verdict line make the result fail, so a later match cannot clear it, and add a test first=A1 origin=new: The last verdict match wins, so a report with `Verdict: issues` followed by a finding quoting `verdict: pass` is summarized as pass at exit 0.
F1.2 sev=blocking trigger=B1 ac=T5.AC4 at=src/superclaude/cli/evidence/summarize.py:415 anchor="unrecognized output is not `pass`" chk=y,n,n,n family=false-pass fix=allow pass only for a known success value (or JSON is_error false or subtype success) first=A1 origin=new: A final line `result: refused`, `result: blocked` or `result: 3 failed` is summarized as pass at exit 0.
F1.3 sev=blocking trigger=B1 ac=T5.AC4 at=src/superclaude/cli/evidence/summarize.py:229 anchor="an exit-zero run with failing output is not `pass`" chk=y,n,n,n family=false-pass fix=count `[1-9]\d* errors?` as failing, apply the line-start patterns after each bare CR too, and add tests first=A1 origin=new: For the command kind, `Found 1 error.`, `1 passed, 1 error` and `50%\rerror: build failed` are summarized as pass at exit 0.
F1.4 sev=blocking trigger=B3 ac=scope at=src/superclaude/cli/evidence/summarize.py:595 anchor=src/superclaude/cli/evidence/summarize.py:471 chk=n,n,y,n family=secret-leak fix=join first_lines, redact them once, then split first=A1 origin=new: Each kept first line is redacted on its own, so for a multi-line private key only the BEGIN line is replaced and the key body is written into the summary.
