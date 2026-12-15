fddf0e1b6bacc4fcbcbdcffd307d1b2ad9b76367
F1.1 medium (carry to task 15): journal.py:1227 import_receipt returns early when every id is already imported and skips rebuild, so a stop between the last imported event and rebuild leaves mapping.json missing or stale and a repeat does not repair it. Task 15 (the import verb) must call rebuild itself after import_receipt.
F1.2 medium (carry to task 15): journal.py:1303 the recorded flag in the import summary is always True; the rule that an import counts as recorded only when every listed id has an imported event is implicit (a crash raises). No test asserts the flag. Task 15 may add a read-only check.
F1.3 medium (follow-up): inputs.py:773 a stories.json row that names a repository and has no file key is joined to the unprefixed file of the same number by number alone. Spec silent; fixtures do not hit it.
F1.4 note: journal.py:1230 a resumed half-done import re-reads every id live, including those already imported; the read writes nothing.
