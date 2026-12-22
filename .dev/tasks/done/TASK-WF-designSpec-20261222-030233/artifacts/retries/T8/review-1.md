eddca6e5354766407b5e3b584e4a0261cdb49a78 3615448ac14e2c157c1462998c949a404d80e3c7
T8.AC1: met. T8.AC1@src/superclaude/skills/ccsession-tag/README.md:466, README.md:480-483, README.md:536-601 and tests/unit/test_ccsession_tag.py:7894.
T8.AC2: met. T8.AC2@src/superclaude/skills/ccsession-tag/README.md:596-601.
T8.AC3: unmet on evidence (F1.1). The whole-file run result was not yet on disk when the review read the saved file.
F1.1 sev=blocking trigger=B1 ac=T8.AC3 at=.dev/issues/925/regression-ccsession-tests.txt:1-2 anchor="`uv run pytest tests/unit/test_ccsession_tag.py -v` passes in full" chk=y,n,n,n family=ac3-whole-file-run-unverified fix=let the whole-file run finish, save its pass/fail footer to that file, then re-review first=A1 origin=new: the brief said the whole-file result was saved, but the file held only the command line and a start time because the run was still going.
N1 README.md:480-483 the change is a separate paragraph after the "The rows above..." paragraph, not an edit of that sentence; content matches the task.
N2 README.md:460 the first table row still says "Asked" for a plain relaunch; the Coordinator row at README.md:466 overrides it (ask=0 at ccsession-orca:218).
N3 README.md:546-549 the no-network-origin examples leave out a plain local-path origin, which origin_id also rejects (ccsession:240); a list of examples, not false.
