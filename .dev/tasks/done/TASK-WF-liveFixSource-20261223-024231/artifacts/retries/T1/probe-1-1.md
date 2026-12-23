67b2aa2925fad05ce99037dbbffac0dc785b1181
family: sources-md-claim
defect form: a statement in a SOURCES.md row about how a fixture differs from its capture that the file contradicts
command: grep -n -E "re-indented|jq" tests/sweep/fixtures/SOURCES.md tests/sweep/test_probes_allowlist.py .dev/tasks/to-do/TASK-WF-liveFixSource-20261223-024231/artifacts/t1-fails-without.md
before: tests/sweep/fixtures/SOURCES.md:28 (the row of live-worker-show-full.json, "the file is re-indented by `jq`")
coupled sites: SOURCES.md:27 ("A byte copy of the capture": true, cmp identical), SOURCES.md:29 ("Cut to 3 rows ...": true); the same sentence in no other file
after: (none; appended after the fix)
after: no match of re-indented or jq in the three files
