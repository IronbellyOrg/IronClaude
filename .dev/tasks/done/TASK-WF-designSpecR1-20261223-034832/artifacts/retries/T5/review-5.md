eccea89c6712372eb59cd470007133d84538ce93 tree=3d0521a2de3b4a8a0f7c61196acfa409278ee731

F1.1 resolved
F1.2 resolved
F1.3 resolved
F1.4 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
F2.4 resolved
F2.7 resolved
F2.8 resolved
F3.1 resolved
F3.3 resolved
F3.4 resolved
F4.1 resolved
F4.2 resolved
F4.3 resolved

T5.AC1 met: tests/evidence/conftest.py:99, tests/evidence/conftest.py:141, tests/evidence/test_summarize_pytest.py:51
T5.AC2 met: src/superclaude/cli/evidence/summarize.py:55, tests/evidence/test_summarize_command.py:35, tests/evidence/conftest.py:101
T5.AC3 met: src/superclaude/cli/evidence/summarize.py:483, tests/evidence/test_summarize_prompt.py:71
T5.AC4 met: src/superclaude/cli/evidence/summarize.py:734, tests/evidence/test_summarize_never_pass.py:86, tests/evidence/test_summarize_pytest.py:89
T5.AC5 met: tests/evidence/test_summarize_review.py:16, tests/evidence/test_summarize_transcript.py:6
T5.AC6 met: tests/evidence/test_summarize_pytest.py:207, .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-034832/artifacts/t5-memory.md:33 (I read the recorded peaks and did not re-measure them)
T5.AC7 met: src/superclaude/cli/evidence/summarize.py:668, tests/evidence/test_summarize_command.py:91

F5.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/evidence/summarize.py:287 anchor="lint keeps diagnostics, the count line and the result line" chk=n,n,n,y family=lint-diagnostic-lost fix=also match the indented `path:line:col - error:` form (Pyright, a Python type checker) and the `path(line,col): error` form (`tsc`, the TypeScript compiler), and add one test for each covers="lint keeps diagnostics, the count line and the result line" first=A5 origin=new: Diagnostics from these two tools are dropped even from a very short output. Neither form matches the diagnostic pattern or the shared failure pattern at line 93. The summary of a failing run keeps only the count line and names no file or line. The module does recognize the Pyright-style passing count line (line 304), so this tool's output is expected here. The result is still `fail`, so there is no false pass. I traced this by hand and did not run it.

F5.1 resolved
