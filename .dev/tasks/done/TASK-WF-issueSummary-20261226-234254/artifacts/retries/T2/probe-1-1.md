1385234173a6a0741c8309e57c77855ece36aa8c
family: untested-ac-clause
defect form: a clause of an acceptance criterion that says "covered by a test" and has no test that would fail if the code broke the clause (here: a row the watcher keeps seeing is never dropped by age)
command: grep -n -F -e "keeps seeing" tests/issue_watch/test_notice.py
before:
(no output: no test names the clause)
coupled sites: tests/issue_watch/test_notice.py, the test of the 13-day and 20-day sightings (it is the only test of repeated sightings)
after:
166:    # a row the watcher keeps seeing: 39 days after the first noting it is still
family: shared-temp-name
defect form: a file written through one fixed temporary name, so two overlapping writers share the temporary file
command: grep -n -F -e ".tmp" src/superclaude/cli/issue_watch/notice.py
before:
215:        tmp = Path(state_dir) / (CANCELLED_FILE + ".tmp")
coupled sites: src/superclaude/cli/issue_watch/notice.py, the docstring of remember_cancelled (the sentence on overlapping runs); no other write of this task uses a temporary file
after:
221:        tmp = Path(state_dir) / f"{CANCELLED_FILE}.{uuid4().hex}.tmp"
family: reader-raises
defect form: a read that is documented to treat a malformed file as empty and can raise on one malformed value
command: grep -n -F -e "int(key)" src/superclaude/cli/issue_watch/notice.py
before:
160:        if not (key.isascii() and key.isdigit() and str(int(key)) == key):
162:        if not predicates.valid_issue_number(int(key)) or not isinstance(row, dict):
172:        rows[int(key)] = (event_id, noted, seen)
coupled sites: tests/issue_watch/test_notice.py, the parametrized malformed-file test (gains the long-key case); lines 162 and 172 run only after the check of line 160 passed
after:
164:        if str(int(key)) != key:
166:        if not predicates.valid_issue_number(int(key)) or not isinstance(row, dict):
176:        rows[int(key)] = (event_id, noted, seen)
