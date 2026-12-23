eccea89c6712372eb59cd470007133d84538ce93 tree=3df492422acc23e09669fb31aecefb83ed7fa3a2

The parent renumbered this review's two findings from F3.1 and F3.2 to F2.7 and F2.8, so that a later attempt 3 cannot reuse an id.

F2.1 resolved
F2.2 resolved
F2.3 resolved
F2.4 resolved

T5.AC1 met: tests/evidence/conftest.py:63, tests/evidence/conftest.py:81, tests/evidence/test_summarize_pytest.py:50
T5.AC2 met: src/superclaude/cli/evidence/summarize.py:42, src/superclaude/cli/evidence/summarize.py:637, tests/evidence/test_summarize_command.py:39
T5.AC3 met: src/superclaude/cli/evidence/summarize.py:413, tests/evidence/test_summarize_prompt.py:42
T5.AC4 unmet (F2.7): src/superclaude/cli/evidence/summarize.py:550
T5.AC5 met: tests/evidence/test_summarize_review.py:14, tests/evidence/test_summarize_transcript.py:6
T5.AC6 met: src/superclaude/cli/evidence/summarize.py:51, tests/evidence/test_summarize_pytest.py:175, .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/t5-memory.md:7 (I did not run the test; the record covers only the listed input shapes)
T5.AC7 met: src/superclaude/cli/evidence/summarize.py:593, tests/evidence/test_summarize_command.py:62

F2.7 sev=blocking trigger=B1 ac=T5.AC4 at=src/superclaude/cli/evidence/summarize.py:550 anchor="an exit-zero run with failing output is not `pass`" chk=y,n,n,n family=false-pass fix=pass `pick` to `_lines` in `_transcript` (create `pick` first, as it already is) so an over-long line blocks `pass`, and add this case to the never-pass tests first=A2 origin=fix-induced: A transcript with a passing JSON result, then `b"x"*300000 + b"\rerror: boom\n"`, is summarized as `pass` at exit 0. The text past the first 200,002 bytes of a line is skipped, and because `_transcript` does not pass `pick`, `unread` is never set. The `command` kind has a test for this same shape and the transcript kind does not. I traced this from the code and did not run it.
F2.8 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/evidence/summarize.py:576 anchor="every line matching `error|fail|refused` in any case, and the result line" chk=n,n,n,y family=result-line-lost fix=add the `result` line to the kept lines even when a different `failed` line is the outcome line, and add a test first=A2 origin=late: With 40 filler lines, then `{"type":"result","subtype":"success"}`, then `error: boom`, then 40 more filler lines, the summary keeps the error line but drops the result line. The result line is outside the first and last 30 lines and contains none of the matched words. This needs a result record with no `is_error` field.

Parent note: both findings were reproduced on the reviewed tree (the first is recorded `pass`: failing False, recognized True; the second drops line 41, the result line, and keeps line 42).
