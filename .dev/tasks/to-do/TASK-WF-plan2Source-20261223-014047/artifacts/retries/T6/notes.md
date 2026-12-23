e303ac1f48ac2dc09a99b2c080f7d718a111b442
A3 r3-1 F3.3 minor src/superclaude/cli/review/decide/pipeline/preflight.py:242 ac=scope n,n,n,n A needed seat file with no model: line passes the exists check and gets no smoke call, so a run can report ready without proving that seat's model.
A3 r3-1 F3.4 minor src/superclaude/cli/review/decide/pipeline/preflight.py:295 ac=scope n,n,n,n The collector, reader and grader use an alias or tier id, so any served model other than unknown passes their smoke check.
A3 r3-1 F3.5 minor tests/review/decide/test_preflight.py:95 ac=scope n,n,n,n The test writes picker ids into fake agent files; the plan's picker-id rule is read as covering shipped files.
A3 r3-2 F4.1 note src/superclaude/cli/review/decide/pipeline/preflight.py:243 ac=scope n,n,n,n Same as F3.3: for a direct run the smoke list is then empty and an empty results file writes a record with no model call.
A3 r3-2 F4.2 note src/superclaude/cli/review/decide/pipeline/preflight.py:192 ac=scope n,n,n,n A hook command written with a quoted project-folder variable is never opened by the spawn-hook scan.
superseded A1 r1-1 F1.2 note src/superclaude/cli/review/decide/pipeline/preflight.py:421 ac=scope n,n,n,n With a valid preflight_ref the zero smoke-call count is printed on stdout and written to no file.
superseded A2 r2-1 F2.4 note src/superclaude/cli/review/decide/pipeline/preflight.py:243 ac=scope n,n,n,n A seat file with no model: line gets no smoke call and no error.
superseded A2 r2-1 F2.5 note src/superclaude/cli/review/decide/pipeline/preflight.py:195 ac=scope n,n,n,n The spawn-hook scan cannot open a quoted project-folder path.
