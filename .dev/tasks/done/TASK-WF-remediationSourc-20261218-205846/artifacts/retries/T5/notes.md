6511d92e0f7a8aaf2e0ae5fd8801f1301a56d5c1
A1 r1-1 F1.2 note src/superclaude/cli/asks/decision_ingest.py:843 ac=scope amiss=n,false=n,harm=n,constraint=n the two shortcut notes sit in the docstring of _repeats_pending, not as # comments at the guard call in ForwardReader._one; form only
A1 r1-1 F1.3 note .dev/issues/1452/ ac=scope amiss=n,false=n,harm=n,constraint=n the untracked .dev/issues/1452/ folder holds worker notes and is outside .dev/tasks; whether the plan names it is unclear; note only
A2 r2-2 F2.1 note .dev/tasks/to-do/TASK-WF-remediationSourc-20261218-205846/artifacts/t5c-make-test.log:43170 ac=T5.AC3 amiss=n,false=n,harm=n,constraint=n make test exits 2 on the six environment failures named in gate-notes.md; not caused by this diff; accepted by the coordinator
A2 r2-2 F2.2 note src/superclaude/cli/asks/decision_ingest.py:843 ac=scope amiss=n,false=n,harm=n,constraint=n the two shortcut comments sit in the docstring of _repeats_pending (same as F1.2); form only
A2 r2-2 F2.3 note tests/asks/test_decision_cursor.py:1 ac=scope amiss=n,false=n,harm=n,constraint=n the tests add two test-local helpers (wake, pending_ids) the plan did not list; harmless
