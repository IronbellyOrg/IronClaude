c714cb86021e827cf400fc24161466abb8d7aa76
A1 r1-1 F1.1 minor tests/skills/test_workflow_launch_context.py:119 ac=scope n,n,n,n The brittle-reference detector matches only the words "template line"; a reworded pointer such as "defined at line 18 of the task template" would pass. Narrower than the criterion, not an AC failure.
A1 r1-1 F1.2 note tests/skills/test_workflow_launch_context.py:185 ac=scope n,n,n,n The old-sentence probe appends the old wording to the end of the gate instead of restoring it in place; it still exercises the detector.
