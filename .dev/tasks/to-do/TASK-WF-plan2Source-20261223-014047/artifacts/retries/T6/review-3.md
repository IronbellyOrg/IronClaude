e303ac1f48ac2dc09a99b2c080f7d718a111b442 tree=7b9f29e7ef9d81bb1abedb446cb98a3ed0fbbc12
F1.1 resolved
F2.1 resolved
F2.2 resolved
F2.3 resolved
AC marks (reviewer, verbatim):
T6.AC1 met: each required failure has a test with its exit code at tests/review/decide/test_preflight.py:157, :163, :174, :194, :216, :254 and :301.
T6.AC2 met: the checks are at src/superclaude/cli/review/decide/pipeline/preflight.py:262 and :322, with tests at tests/review/decide/test_preflight.py:337, :373, :483 and :585.
T6.AC3 met: a direct run skips the resolve (src/superclaude/cli/review/decide/pipeline/preflight.py:388), with tests at tests/review/decide/test_preflight.py:415 and :436.
T6.AC4 met: the stub is replaced (src/superclaude/cli/review/decide/pipeline/preflight.py:500), the help text is set at src/superclaude/cli/review/decide_cmd.py:11, and the test is at tests/review/decide/test_preflight.py:649.
F3.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/preflight.py:44 anchor=src/superclaude/cli/review/decide/pipeline/resolve.py:25 chk=n,y,n,n family=help-config-list fix=list the panel configurations by name (quick-t3, quick-t4, quick-duo, quick-trio, standard, deep, deep-opus) instead of quick-* first=A3 origin=new: The help says every "quick-*" configuration resolves a panel. quick-worker-tier2 has no panel, and the command exits 2 with "has no preflight" (src/superclaude/cli/review/decide/pipeline/preflight.py:374-376).
F3.2 sev=blocking trigger=B4 ac=scope at=tests/review/decide/test_preflight.py:540 anchor="no task hard-codes a model version as an expected value" chk=n,n,n,y family=model-version-literal fix=build the expected seat names from the resolved reviewers with rs.seat_agent and keep decide-grader first=A3 origin=new: This test runs the real resolver on the live model-list file and then expects the GLM 5.4 seat. It will fail when that file changes which model comes first.
F3.3 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/preflight.py:242 anchor=src/superclaude/cli/review/decide/pipeline/preflight.py:242 chk=n,n,n,n family=seat-without-model fix=exit 1 when a needed seat file has no model line first=A3 origin=new: Such a file passes the "seat file exists" check but gets no smoke call, so the run can report ready without proving that seat's model. For a direct run the record holds an empty call list. This needs a broken installed file.
F3.4 sev=minor trigger=none ac=scope at=src/superclaude/cli/review/decide/pipeline/preflight.py:295 anchor=src/superclaude/cli/review/decide/pipeline/preflight.py:295 chk=n,n,n,n family=alias-served-model fix=if wanted, check the served model's class for haiku and the tier's model list for tier ids first=A3 origin=new: The three fixed helper agents (collector, reader, grader) use a general name such as haiku or a tier name, so any served model other than unknown passes. The task text does not say which exact model those names should return.
F3.5 sev=minor trigger=none ac=scope at=tests/review/decide/test_preflight.py:95 anchor=tests/review/test_decide_seat_files.py:45 chk=n,n,n,n family=picker-id-in-tests fix=none needed first=A3 origin=new: The new test file writes model-picker ids into fake agent files. The reviewer reads the "only in agent files" rule as covering shipped files, and the earlier seat-file test does the same. The new source files contain no such id. A strictly literal reading of the rule would count this as a breach.

Passing re-review r3-2:
F3.1 resolved
F3.2 resolved
