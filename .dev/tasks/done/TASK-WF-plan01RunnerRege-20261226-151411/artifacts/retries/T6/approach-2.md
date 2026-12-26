5ca4f660b51470fef26a28191a8956223c638c71
Implementer claims, not facts (attempt 2 of task 6, with its one repair).
Built: `protected_hashes`, `collect`, `remove` and the helpers `_keep_link` and `_keep_file` in `sandbox.py`, with `tests/test_collect.py` and the fixture `no_workflow_copy` in `conftest.py`.
Approach: `collect` walks each of four source folders with `os.walk` and rebuilds the same tree under the run folder, entry by entry: a link is made again as a link, a file is read, redacted and written, a folder is made with `mkdir`.
Fix pass (after review 1): decode with `surrogateescape` so a file with a broken character is still redacted; skip a source folder that is reached through a link.
Repair (after review 2): pass every name and every link target through `redact`; because two names can then become one, `mkdir(exist_ok=True)` and "keep the first link" were added.
Why it failed (my reading): rebuilding the tree under names that a session chose, in a folder where links were already made, lets a later entry be written through an earlier link; each patch closed one path and opened another.
Believed met: T6.AC1 by tests/test_collect.py (hashes, kept stream file, credential in no kept file, job folder gone, refusal deletes nothing); T6.AC2 by t6-red.md and t6-green*.md.
